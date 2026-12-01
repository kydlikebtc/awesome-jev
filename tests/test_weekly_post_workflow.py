"""weekly-post.yml (since 2026-12-01): the issue step that hands the week's
post to the owner, run as GitHub runs it (`bash -e`, no pipefail) with a stub
`gh` on PATH. One issue per week, assigned to the owner; a rerun rewrites it
only when the text changed; last week's is closed. No network."""

from __future__ import annotations

import os
import pathlib
import stat
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "weekly-post.yml"
sys.path.insert(0, str(ROOT / "tests"))

from test_watchdog import event_values  # noqa: E402
from test_weekly_jobs import run_block, step_lines  # noqa: E402

# Logs each call; `issue list` answers with this week's issue for the jq that
# selects the title and with the older ones for the jq that excludes it.
GH_STUB = """#!/bin/bash
printf '%s\\n' "$*" >> "$STUB_LOG"
if [ "$1 $2" = "issue list" ]; then
  case "$*" in
    *'.title == '*) [ -n "$STUB_THIS" ] && echo "$STUB_THIS" ;;
    *'.title != '*) for n in $STUB_OLD; do echo "$n"; done ;;
  esac
  exit 0
fi
if [ "$1 $2" = "issue view" ]; then
  printf '%s\\n' "$STUB_CURRENT"
fi
exit 0
"""


class IssueStepTest(unittest.TestCase):
    NAME = "Open or rewrite this week's issue, and close last week's"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = pathlib.Path(tmp.name)
        stub = self.dir / "bin" / "gh"
        stub.parent.mkdir()
        stub.write_text(GH_STUB)
        stub.chmod(stub.stat().st_mode | stat.S_IXUSR)
        self.log = self.dir / "gh.log"
        self.script = run_block(step_lines(WORKFLOW.read_text(), self.NAME)).replace("/tmp/", f"{self.dir}/")

    def run_step(self, this: str = "", old: str = "", current: str = "") -> list[str]:
        (self.dir / "post.md").write_text("the post\n")
        (self.dir / "title.txt").write_text("Weekly post: 2026-W50\n")
        self.log.write_text("")
        env = {**os.environ, "PATH": f"{self.dir / 'bin'}{os.pathsep}{os.environ['PATH']}",
               "STUB_LOG": str(self.log), "STUB_THIS": this, "STUB_OLD": old, "STUB_CURRENT": current,
               "OWNER": "kydlikebtc"}
        done = subprocess.run(["bash", "--noprofile", "--norc", "-e", "-c", self.script],
                              cwd=self.dir, env=env, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        return [line for line in self.log.read_text().splitlines()
                if not line.startswith(("label create", "issue list"))]

    def test_a_new_week_opens_one_issue_assigned_to_the_owner(self):
        self.assertEqual(self.run_step(), [
            f"issue create --title Weekly post: 2026-W50 --label weekly-post --assignee kydlikebtc "
            f"--body-file {self.dir}/post.md"])

    def test_this_weeks_issue_is_rewritten_only_when_the_text_changed(self):
        self.assertEqual(self.run_step(this="60", current="an older post"),
                         ["issue view 60 --json body --jq .body", f"issue edit 60 --body-file {self.dir}/post.md"])
        self.assertEqual(self.run_step(this="60", current="the post\r"), ["issue view 60 --json body --jq .body"])

    def test_last_weeks_issues_are_closed(self):
        calls = self.run_step(old="51 55")
        self.assertTrue(calls[0].startswith("issue create"))
        self.assertEqual(calls[1:], ["issue close 51 --comment This week's post is open: Weekly post: 2026-W50.",
                                     "issue close 55 --comment This week's post is open: Weekly post: 2026-W50."])

    def test_it_asks_for_its_own_label_and_selects_by_the_title(self):
        self.run_step()
        log = self.log.read_text()
        self.assertIn("label create weekly-post", log)
        self.assertIn('select(.title == "Weekly post: 2026-W50")', log)


class WorkflowTest(unittest.TestCase):
    def test_it_runs_on_mondays_and_no_event_value_reaches_the_shell(self):
        text = WORKFLOW.read_text()
        self.assertIn('    - cron: "0 8 * * 1"\n', text)
        self.assertEqual(event_values(text), [])
        self.assertIn("  issues: write\n", text)
        self.assertIn("  contents: read\n", text)
        self.assertNotIn("contents: write", text)
        self.assertIn("python3 scripts/weekly_post.py --markdown /tmp/post.md --title-file /tmp/title.txt", text)


if __name__ == "__main__":
    unittest.main()
