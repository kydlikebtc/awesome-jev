#!/usr/bin/env python3
"""Say when a scheduled workflow has stopped doing its job.

Each weekly job here reports through an issue or a commit — claims through its
issue, metadata through its commit and its digest, discover through its queue,
links (since 2026-10-24) through its issue. A job that stops running, or fails
before it reports, says nothing at all, and nothing noticed: links failed on
each of its first four Mondays (2026-09-28 to 2026-10-19), and the only sign
was a red cross on the Actions page. GitHub also turns a public repository's
schedules off after 60 days without activity, which looks the same: silence.

So once a day this asks the Actions API about every workflow under
.github/workflows that has a `schedule:` trigger (this one aside) and reports
one when

- it is not `active`: disabled by hand, or by GitHub for inactivity; or
- no run of it, scheduled or dispatched, has succeeded in the last MAX_DAYS
  days: a week, and a day of slack for GitHub starting scheduled runs late.
  A job whose every cron names a day of the month (data-release.yml, since
  2026-10-31) is monthly, and gets MONTHLY_DAYS instead. A job GitHub created
  within that span that has not run at all yet is new, not stopped.

A workflow is found by its file, so a new scheduled job is watched from its
first day without editing anything here.

Since 2026-10-30 it also watches the one job no workflow does: drafting rows.
The daily and weekly drafting tasks run outside GitHub (MAINTAINING.md), and
what they report through is rows reaching catalog.json. Until 2026-11-05 the
owner merged their pull requests on Fridays; since then each task merges its
own once its checks pass. So the issue also opens when the newest `first_seen`
in catalog.json is more than INTAKE_DAYS old, as it did when a week of
drafting waited for a Friday merge. Then the tasks have stopped, or their pull
requests could not pass their checks, and nothing else would say so. The daily
task reads this issue first and fixes what it names. Only a successful run counts: one
that went red, was cancelled or is still queued says nothing about whether the
job can do its work.

`--markdown FILE` writes the issue body watchdog.yml keeps. It quotes dates,
never "N days ago", so the body changes only when the facts do and the
workflow can leave an unchanged issue alone.

Exit codes: 0 every scheduled workflow is healthy and rows are arriving, 1 at
least one workflow is not or no row has arrived, 2 the Actions API could not be
read, so nothing was judged.

Usage:
  python3 scripts/watchdog.py
  python3 scripts/watchdog.py --markdown /tmp/body.md
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import _github  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORKFLOWS = ROOT / ".github" / "workflows"
# This workflow runs the check; it cannot report its own silence.
OWN = "watchdog.yml"
MAX_DAYS = 8
MONTHLY_DAYS = 32
CRON = re.compile(r"""^\s*-\s*cron:\s*["']([^"']+)["']""", re.MULTILINE)
CATALOG = ROOT / "catalog.json"
INTAKE_DAYS = 10
SCHEDULE = re.compile(r"^  schedule:\s*$", re.MULTILINE)


def scheduled(directory: pathlib.Path = WORKFLOWS) -> list[str]:
    """File names of the workflows with a `schedule:` trigger, this one aside."""
    return [
        path.name
        for path in sorted(directory.glob("*.yml"))
        if path.name != OWN and SCHEDULE.search(path.read_text(encoding="utf-8"))
    ]


def allowed_days(name: str, directory: pathlib.Path = WORKFLOWS) -> int:
    """MONTHLY_DAYS for a workflow whose every cron names a day of the month,
    MAX_DAYS for any other."""
    crons = CRON.findall((directory / name).read_text(encoding="utf-8"))
    monthly = bool(crons) and all(len(c.split()) == 5 and c.split()[2] != "*" for c in crons)
    return MONTHLY_DAYS if monthly else MAX_DAYS


def stamp(value: str) -> dt.datetime:
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))


def when(run: dict) -> dt.datetime:
    return dt.datetime.fromisoformat(run["created_at"].replace("Z", "+00:00"))


def day(run: dict | None) -> str:
    return when(run).date().isoformat() if run else "never"


class Unreadable(Exception):
    """The Actions API gave no usable answer about a workflow."""


# How many of a workflow's newest runs are read to find its newest success.
RECENT = 10


def newest_success(recent: list, filtered: dict | None) -> dict | None:
    """The newest successful run, from the workflow's newest runs and from the
    `status=success` query. That query can miss a run for days after it passed
    (metadata's 2026-12-30 success was still missing on 2026-12-31 and raised
    watchdog #191), so a success among the newest runs counts as well."""
    found = [r for r in recent if r and r.get("conclusion") == "success"]
    if filtered:
        found.append(filtered)
    return max(found, key=when, default=None)


def look(name: str, repo: str) -> dict:
    """What the Actions API says about one workflow file: its state and page,
    its newest run of any outcome and its newest successful run (or None)."""
    base = f"/repos/{repo}/actions/workflows/{name}"
    workflow = _github.api_get(base)
    latest = _github.api_get(f"{base}/runs?per_page={RECENT}")
    success = _github.api_get(f"{base}/runs?per_page=1&status=success")
    for answer in (workflow, latest, success):
        if not isinstance(answer, dict) or answer.get("blocked"):
            raise Unreadable(f"{name}: the Actions API did not answer")
    recent = latest.get("workflow_runs") or []
    return {
        "name": name,
        "state": workflow.get("state", "unknown"),
        # Its Actions page, where its runs are listed and "Run workflow" is.
        "url": f"https://github.com/{repo}/actions/workflows/{name}",
        "latest": (recent or [None])[0],
        "success": newest_success(recent, (success.get("workflow_runs") or [None])[0]),
        "created": workflow.get("created_at"),
        "allowed": allowed_days(name),
    }


def problem(seen: dict, now: dt.datetime) -> str | None:
    """Why this workflow needs attention, or None when it is healthy."""
    if seen["state"] != "active":
        if seen["state"] == "disabled_inactivity":
            return ("GitHub turned its schedule off after 60 days without repository activity; "
                    "enable it on its Actions page")
        return f"it is {seen['state'].replace('_', ' ')}; enable it on its Actions page"
    allowed = seen.get("allowed", MAX_DAYS)
    if seen["success"] is None:
        created = seen.get("created")
        if seen.get("latest") is None and created and (now - stamp(created)).total_seconds() / 86_400 <= allowed:
            return None  # new: its first scheduled run is still to come
        return "no run of it has ever succeeded"
    age = (now - when(seen["success"])).total_seconds() / 86_400
    if age > allowed:
        return f"no run of it has succeeded in the last {allowed} days"
    return None


def intake(catalog: list, now: dt.datetime) -> tuple[str, str | None]:
    """The newest `first_seen` in the catalogue, and why that needs attention
    (or None when a row arrived within INTAKE_DAYS)."""
    newest = max((str(e.get("first_seen") or "") for e in catalog if isinstance(e, dict)), default="")
    if not newest:
        return "never", "no row in catalog.json has a first_seen date"
    if (now.date() - dt.date.fromisoformat(newest)).days > INTAKE_DAYS:
        return newest, (f"no row has entered catalog.json in {INTAKE_DAYS} days: the drafting tasks "
                        "may have stopped, or their pull requests cannot pass their checks (MAINTAINING.md)")
    return newest, None


def run_cell(run: dict | None) -> str:
    if not run:
        return "none"
    outcome = run.get("conclusion") or run.get("status") or "unknown"
    return f"{day(run)}, {outcome} ([run]({run.get('html_url', '')}))"


def table(found: list[tuple[dict, str | None]]) -> list[str]:
    """One row per scheduled workflow, the ones that need attention first."""
    rows = [item for item in found if item[1]] + [item for item in found if not item[1]]
    lines = ["| Workflow | Last success | Newest run | Needs |", "| --- | --- | --- | --- |"]
    for seen, why in rows:
        name = seen["name"].removesuffix(".yml")
        lines.append(
            f"| [{name}]({seen['url']}) | {day(seen['success'])} | {run_cell(seen['latest'])} | {why or 'nothing'} |"
        )
    return lines


def intake_lines(arrived: tuple[str, str | None]) -> list[str]:
    newest, why = arrived
    return [
        "| Rows | Newest first_seen | Needs |",
        "| --- | --- | --- |",
        f"| [catalog.json](https://github.com/{_github.SELF}/blob/main/catalog.json) | {newest} | {why or 'nothing'} |",
    ]


def markdown(found: list[tuple[dict, str | None]], arrived: tuple[str, str | None] | None = None) -> str:
    """The issue body watchdog.yml keeps. `arrived` is intake()'s answer."""
    broken = sum(1 for _, why in found if why)
    stalled = bool(arrived and arrived[1])
    return "\n".join([
        "A daily check found scheduled work that has stopped doing its job. Each workflow",
        "reports through an issue or a commit, and the drafting tasks through rows reaching",
        "catalog.json, so one that stops or fails before it reports says nothing; this issue",
        "is how that silence is heard.",
        "",
        *table(found),
        "",
        *(intake_lines(arrived) + [""] if arrived else []),
        "The daily drafting task reads this issue first (MAINTAINING.md, \"When something stops\").",
        "For a workflow, it opens the newest run, fixes what stopped it in its pull request, and the",
        "next scheduled run picks the fix up. For rows, it finds the drafting pull requests that",
        "could not merge and fixes them. This issue closes itself on the first day every",
        f"scheduled workflow has succeeded within {MAX_DAYS} days ({MONTHLY_DAYS} for a monthly one) and a",
        f"row has arrived within {INTAKE_DAYS}, and its description is rewritten whenever what it says changes.",
        "",
        f"<!-- Written by scripts/watchdog.py; {broken} of {len(found)} need attention"
        + ("; so do the rows" if stalled else "") + ". -->",
        "",
    ])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--markdown", default="", metavar="FILE", help="write the issue body here")
    args = parser.parse_args(argv)

    # Actions sets GITHUB_REPOSITORY, so a fork watches its own runs.
    repo = os.environ.get("GITHUB_REPOSITORY") or _github.SELF
    now = dt.datetime.now(dt.timezone.utc)
    names = scheduled()
    try:
        found = [(seen, problem(seen, now)) for seen in (look(name, repo) for name in names)]
    except (Unreadable, _github.RateLimited) as exc:
        print(f"::error title=Watchdog could not read the Actions API::{exc}")
        return 2

    for seen, why in found:
        print(f"  {'ok  ' if not why else 'STOP'} {seen['name']:<16} last success {day(seen['success'])}"
              + (f": {why}" if why else ""))
    arrived = intake(json.loads(CATALOG.read_text(encoding="utf-8")), now)
    print(f"  {'ok  ' if not arrived[1] else 'STOP'} {'catalog.json':<16} newest row {arrived[0]}"
          + (f": {arrived[1]}" if arrived[1] else ""))
    broken = sum(1 for _, why in found if why)
    body = markdown(found, arrived)
    if args.markdown:
        pathlib.Path(args.markdown).write_text(body, encoding="utf-8")
    _github.step_summary("## Scheduled workflows\n\n" + "\n".join(table(found))
                         + "\n\n## Rows\n\n" + "\n".join(intake_lines(arrived)))
    print(f"watchdog: {len(found)} scheduled workflow(s), {broken} need attention; "
          f"newest row {arrived[0]}{', stalled' if arrived[1] else ''}")
    return 1 if broken or arrived[1] else 0


if __name__ == "__main__":
    sys.exit(main())
