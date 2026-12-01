"""Check, wire and audit one project-owned Northstar contract (Python 3.9+)."""
import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path


FENCE = re.compile(r"^```northstar-json[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)
TAG = re.compile(r"\[Lever:\s*([^\]\r\n]+)\]")
ID = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*")
BEGIN = "<!-- northstar:begin -->"
END = "<!-- northstar:end -->"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def filled(value):
    return isinstance(value, str) and bool(value.strip())


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def contract(path):
    blocks = FENCE.findall(path.read_text(encoding="utf-8-sig"))
    require(len(blocks) == 1, "Expected one northstar-json fence")
    data = json.loads(blocks[0], object_pairs_hook=unique_keys)
    require(isinstance(data, dict) and type(data.get("version")) is int and data["version"] == 1, "Expected contract version 1")
    require(data.get("status") in ("draft", "active"), "Expected draft or active")
    require(data.get("stage") in ("pre-pmf", "traction", "scale"), "Unknown stage")
    for key in ("job", "unit_cost", "funding"):
        require(filled(data.get(key)), f"Missing {key}")
    supports = data.get("supporting")
    require(isinstance(supports, list) and len(supports) in (2, 3), "Select two or three supporting metrics")
    primaries = [data.get("value"), data.get("economic")]
    metrics = primaries + supports
    for metric in metrics:
        require(isinstance(metric, dict) and filled(metric.get("rule")), "Each metric needs a rule")
        require(isinstance(metric.get("id"), str) and ID.fullmatch(metric["id"]), "Invalid metric ID")
    require(len({m["id"] for m in metrics}) == len(metrics), "Metric IDs must be unique")
    for primary in primaries:
        require(primary.get("counter") in [m["id"] for m in supports], "Primary counter must name a supporting metric")
    goals = data.get("non_goals")
    require(isinstance(goals, list) and goals, "List explicit non-goals")
    for item in goals:
        require(isinstance(item, dict) and filled(item.get("decision")), "Missing non-goal decision")
        signals = item.get("signals")
        require(isinstance(signals, list) and signals and all(filled(s) for s in signals), "Non-goal needs review phrases")
    for key in ("pivot", "economic_link", "anti_gaming"):
        test = data.get("tests", {}).get(key)
        require(isinstance(test, dict) and test.get("result") in ("pass", "fail", "unknown") and filled(test.get("reason")), f"Incomplete {key} test")
        require(data["status"] != "active" or test["result"] == "pass", f"Active contract has unresolved {key} test")
    for key in ("founder", "product", "engineering", "user"):
        require(filled(data.get("roles", {}).get(key)), f"Missing stakeholder translation: {key}")
    return data


def assess(data, title, detail=""):
    allowed = {m["id"] for m in [data["value"], data["economic"], *data["supporting"]]}
    tags = TAG.findall(title)
    flags = []
    if not tags:
        flags.append("missing-tag")
    flags.extend(f"unknown-lever: {tag}" for tag in tags if tag not in allowed)
    body = (title + "\n" + detail).casefold()
    for goal in data["non_goals"]:
        if any(s.casefold() in body for s in goal["signals"]):
            flags.append("review-non-goal: " + goal["decision"])
    if data["status"] != "active":
        flags.append("draft-contract")
    return flags


def managed_text(path, block):
    old = path.read_bytes() if path.exists() else b""
    newline = "\r\n" if b"\r\n" in old else "\n"
    new = (BEGIN + "\n" + block + "\n" + END).replace("\n", newline).encode("utf-8")
    start, end = BEGIN.encode(), END.encode()
    require(old.count(start) == old.count(end) <= 1, f"Ambiguous managed block in {path}")
    if start in old:
        left, rest = old.split(start)
        require(end in rest, f"Malformed managed block in {path}")
        return left + new + rest.split(end, 1)[1]
    separator = (newline if old.endswith(b"\n") else 2 * newline) if old else ""
    return old + separator.encode() + new + newline.encode()


def wire(path, weekly):
    root = Path.cwd().resolve()
    relative = path.resolve().relative_to(root).as_posix()
    require(not any(c in relative for c in '\r\n`"'), "Unsupported contract path")
    pointer = (f"Read `{relative}` before planning or implementing work. Check status, metric IDs, counters and non-goals. "
               "Tag each prompt, issue, spec, PR and commit with `[Lever: id]`. "
               f'Run `python .northstar/contract.py route "{relative}" "[Lever: id] task and rationale"` before implementation. '
               "Investigate ambiguous matches and record any authorized exception. Account for runtime and development tokens separately.")
    script = Path(__file__).resolve()
    pending = {}
    for filename in ("AGENTS.md", "CLAUDE.md"):
        dest = root / filename
        pending[dest] = managed_text(dest, pointer)
    copies = {root / ".northstar" / "contract.py": script.read_bytes()}
    if weekly:
        for asset_name, workflow in (("weekly.yml", "northstar-review.yml"), ("route.yml", "northstar-route.yml")):
            asset = script.parent.parent / "assets" / asset_name
            require(asset.is_file(), "Run wire --weekly from the installed writer skill")
            copies[root / ".github/workflows" / workflow] = asset.read_text(encoding="utf-8").replace("__CONTRACT__", json.dumps(relative)).encode()
    for dest, content in copies.items():
        require(not dest.exists() or dest.read_bytes() == content, f"Review the existing tool or workflow before replacing {dest}")
    pending.update(copies)
    for dest, content in pending.items():
        require(dest.resolve().is_relative_to(root), f"Destination outside project: {dest}")
    for dest, content in pending.items():
        if not dest.exists() or dest.read_bytes() != content:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(content)
            print(f"Wrote {dest.relative_to(root)}")


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, encoding="utf-8", errors="replace").stdout


def audit(args, data):
    rows = []

    def inspect(kind, name, declaration, details=""):
        flags = assess(data, declaration, details)
        rows.append({"kind": kind, "item": name, "flags": flags, "assessment": "review" if flags else "tagged; semantic review pending"})

    since = (datetime.now(timezone.utc) - timedelta(days=args.days)).isoformat()
    for sha in git("log", "--since=" + since, "--format=%H").splitlines():
        message = git("show", "-s", "--format=%B", sha)
        delta = git("show", "--format=", "--no-ext-diff", "--no-textconv", "--unified=0", sha)
        additions = "\n".join(line[1:] for line in delta.splitlines() if line.startswith("+") and not line.startswith("+++"))
        inspect("commit", sha, message, additions)
    for path in args.spec:
        inspect("spec", str(path), path.read_text(encoding="utf-8-sig"))
    for path in args.items:
        entries = json.loads(path.read_text(encoding="utf-8-sig"))
        require(isinstance(entries, list), "Expected an array of issue/PR records")
        for row in entries:
            require(isinstance(row, dict) and filled(row.get("title")), "Item needs a title")
            inspect("issue-or-pr", str(row.get("url") or row.get("number") or row["title"]), row["title"] + "\n" + (row.get("body") or ""))
    print(json.dumps({"since": since, "items": rows, "review_count": sum(bool(r["flags"]) for r in rows)}, indent=2, ensure_ascii=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    for name in ("check", "route", "wire", "audit"):
        sub = subs.add_parser(name)
        sub.add_argument("path", type=Path)
        if name == "route":
            sub.add_argument("task")
        if name == "wire":
            sub.add_argument("--weekly", action="store_true")
        if name == "audit":
            sub.add_argument("--days", type=int, default=7)
            sub.add_argument("--spec", type=Path, action="append", default=[])
            sub.add_argument("--items", type=Path, action="append", default=[])
    args = parser.parse_args()
    data = contract(args.path)
    if args.command == "check":
        print("Valid contract structure; status:", data["status"])
    elif args.command == "route":
        flags = assess(data, args.task)
        print(json.dumps({"flags": flags, "result": "review" if flags else "eligible for alignment review"}))
        return int(bool(flags))
    elif args.command == "wire":
        wire(args.path, args.weekly)
    else:
        require(args.days > 0, "days must be positive")
        audit(args, data)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, subprocess.CalledProcessError, AttributeError, TypeError) as error:
        sys.exit(f"Northstar: {error}")
