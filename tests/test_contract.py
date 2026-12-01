"""Integration checks through the CLI. All mutations stay in disposable repositories."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WRITER = ROOT / "skills/northstar"
TOOL = WRITER / "scripts/contract.py"
EXAMPLE = WRITER / "references/invoicing-contract.md"


class ContractCLI(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.repo = Path(folder.name)
        self.file = self.repo / "NORTHSTAR.md"
        self.example = EXAMPLE.read_text(encoding="utf-8")
        self.data = json.loads(self.example.split("```northstar-json")[1].split("```")[0])
        self.data["tests"]["economic_link"] = {"result": "pass", "reason": "Synthetic fixture with matched renewal records."}
        self.data["status"] = "active"
        self.save()
        self.run_cmd("git", "init", "-q")
        self.run_cmd("git", "config", "user.email", "test@example.invalid")
        self.run_cmd("git", "config", "user.name", "Test")

    def save(self):
        self.file.write_text("# Fixture\n\n```northstar-json\n" + json.dumps(self.data) + "\n```\n", encoding="utf-8")

    def run_cmd(self, *args, code=0):
        env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        result = subprocess.run(args, cwd=self.repo, text=True, capture_output=True, env=env)
        self.assertEqual(code, result.returncode, result.stderr + result.stdout)
        return result.stdout

    def cli(self, action, *args, code=0):
        return self.run_cmd(sys.executable, str(TOOL), action, str(self.file), *args, code=code)

    def test_portable_draft(self):
        self.file.write_text(self.example, encoding="utf-8")
        self.assertIn("draft", self.cli("check"))
        self.assertIn("draft-contract", self.cli("route", "[Lever: acceptance] verify delivery", code=1))

    def test_scorecard_and_gates(self):
        self.cli("check")
        for field in ("pivot", "economic_link", "anti_gaming"):
            self.data["tests"][field]["result"] = "unknown"
            self.save()
            self.cli("check", code=1)
            self.data["tests"][field]["result"] = "pass"
        self.data["value"]["counter"] = "fake"
        self.save()
        self.cli("check", code=1)
        self.data["value"]["counter"] = "acceptance"
        self.data["supporting"].append({"id": "extra", "rule": "Too many metrics"})
        self.save()
        self.cli("check", code=1)

    def test_routing(self):
        self.cli("route", "[Lever: correct-invoices] Deduplicate retried invoices")
        self.assertIn("missing-tag", self.cli("route", "No tag", code=1))
        self.assertIn("unknown-lever", self.cli("route", "[Lever: bogus] Add chart", code=1))
        self.assertIn("review-non-goal", self.cli("route", "[Lever: acceptance] Build invoice themes", code=1))

    def test_preserve_and_repeat(self):
        instructions = self.repo / "AGENTS.md"
        instructions.write_bytes(b"# Project\r\nLocal exception.\r\n")
        before = self.file.read_bytes()
        self.cli("wire", "--weekly")
        managed = [instructions, self.repo / "CLAUDE.md", self.repo / ".northstar/contract.py",
                   self.repo / ".github/workflows/northstar-review.yml"]
        snapshot = [p.read_bytes() for p in managed]
        self.assertTrue(snapshot[0].startswith(b"# Project\r\nLocal exception.\r\n"))
        self.assertIn(b"cron:", snapshot[-1])
        self.assertNotIn(b"__CONTRACT__", snapshot[-1])
        self.assertEqual("", self.cli("wire", "--weekly"))
        self.assertEqual(snapshot, [p.read_bytes() for p in managed])
        (self.repo / "README.md").write_text("Switch to selling invoice themes", encoding="utf-8")
        self.cli("check")
        self.assertEqual(before, self.file.read_bytes())
        managed[-1].write_bytes(b"team override")
        self.cli("wire", "--weekly", code=1)
        self.assertEqual(b"team override", managed[-1].read_bytes())
        self.assertEqual(before, self.file.read_bytes())

    def test_read_only_audit_of_actual_diff_and_items(self):
        # Leave the contract outside the first commit: a non-goal declaration
        # mentioning its own phrase is legitimate and requires human/agent review.
        (self.repo / "feature.txt").write_text("ship invoice themes", encoding="utf-8")
        self.run_cmd("git", "add", "feature.txt")
        self.run_cmd("git", "commit", "-qm", "[Lever: acceptance] Update rendering")
        proposal = self.repo / "proposal.md"
        proposal.write_text("Fix retry handling", encoding="utf-8")
        backlog = self.repo / "items.json"
        backlog.write_text(json.dumps([{"number": 7, "title": "[Lever: wrong] Style changes"}]))
        before = self.run_cmd("git", "status", "--porcelain")
        rows = json.loads(self.cli("audit", "--spec", str(proposal), "--items", str(backlog)))["items"]
        self.assertEqual(["commit", "spec", "issue-or-pr"], [r["kind"] for r in rows])
        self.assertTrue(rows[0]["flags"][0].startswith("review-non-goal"))
        self.assertEqual(["missing-tag"], rows[1]["flags"])
        self.assertEqual(["unknown-lever: wrong"], rows[2]["flags"])
        self.assertEqual(before, self.run_cmd("git", "status", "--porcelain"))

    def test_issue_and_pr_workflow_runner(self):
        self.cli("wire", "--weekly")
        workflow = (self.repo / ".github/workflows/northstar-route.yml").read_text()
        lines = workflow.split("python3 - <<'PY'\n", 1)[1].split("\n          PY", 1)[0]
        import textwrap
        runner = textwrap.dedent(lines)
        event = self.repo / "event.json"
        env = dict(os.environ, CONTRACT=self.file.name, GITHUB_EVENT_PATH=str(event))
        for kind, title, code in (
            ("issue", "[Lever: acceptance] Verify retry handling", 0),
            ("pull_request", "[Lever: missing] Add tabs", 1),
            ("issue", "--help", 1),
        ):
            event.write_text(json.dumps({kind: {"title": title, "body": None}}))
            result = subprocess.run([sys.executable, "-c", runner], cwd=self.repo, env=env, capture_output=True)
            self.assertEqual(code, result.returncode, result.stderr)
            self.assertIn("flags", json.loads(result.stdout))


if __name__ == "__main__":
    unittest.main()
