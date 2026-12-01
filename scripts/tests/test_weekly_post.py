"""The week's post for the owner to publish (scripts/weekly_post.py, since
2026-12-01): what it says in each state the board can be in, that each text
fits one post on X as X counts it, and that it is read from files and the day
given, never the clock. No network."""

from __future__ import annotations

import datetime as dt
import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import launches  # noqa: E402
import weekly_post as wp  # noqa: E402
from readme.board import Board, read_board  # noqa: E402

MONDAY = dt.date(2026, 12, 7)  # 2026-W50; last week is 2026-W49


def row(slug: str, first_seen: str = "2026-11-01", title: str | None = None, **extra) -> dict:
    return {"slug": slug, "title": title or slug, "kind": "project", "has_code": True,
            "url": f"https://github.com/o/{slug}", "first_seen": first_seen, "checked": "2026-12-06",
            "repo_pushed_at": "2026-12-01T00:00:00Z", **extra}


def reading(date: str, stars: dict[str, int]) -> dict:
    return {"date": date, "rows": [{"slug": s, "stars": n} for s, n in stars.items()]}


def launch(product: str, n: int, **extra) -> dict:
    return {"product": product, "issue": n, "submitted_by": "someone", "role": "hunter",
            "submitted_on": "2026-12-01", "tagline": "t", "status": "scheduled", **extra}


def board(catalog: list[dict], weeks: list[dict] = (), snapshots: list[dict] = ()) -> Board:
    weeks = list(weeks)
    running = next((w for w in weeks if w["status"] == "open"), None)
    closed = next((w for w in reversed(weeks) if w["status"] == "closed"), None)
    return Board({r["slug"]: r for r in catalog}, weeks, running, closed, None, list(snapshots))


CATALOG = [
    row("alpha", "2026-12-01", "Alpha"),       # entered in 2026-W49
    row("beta", "2026-12-06", "Beta"),         # entered in 2026-W49
    row("gamma", "2026-11-20", "Gamma"),       # older
    row("delta", "2026-12-02", "Delta", kind="article"),  # not a product
    row("eps", "2026-12-03", "Eps", repo_pushed_at="2026-08-01T00:00:00Z"),  # quiet
]
RISEN = [reading("2026-11-29", {"alpha": 100, "beta": 200, "gamma": 50}),
         reading("2026-12-06", {"alpha": 150, "beta": 220, "gamma": 50})]


class LengthTest(unittest.TestCase):
    def test_x_counts_a_link_as_23_and_cjk_and_emoji_as_two(self):
        self.assertEqual(wp.x_length("abc"), 3)
        self.assertEqual(wp.x_length("发布榜"), 6)
        self.assertEqual(wp.x_length("👍"), 2)
        self.assertEqual(wp.x_length("see https://kydlikebtc.github.io/awesome-jev/launches.html"), 4 + 23)
        self.assertEqual(wp.x_length("a · b"), 5, "a middle dot is one, as X counts Latin-1")


class PostTest(unittest.TestCase):
    def compose(self, weeks=(), snapshots=RISEN, catalog=CATALOG, today=MONDAY) -> dict:
        return wp.compose(catalog, board(catalog, weeks, snapshots), today)

    def test_with_no_week_on_file_it_asks_for_launches(self):
        post = self.compose()
        self.assertEqual(post["title"], "Weekly post: 2026-W50")
        self.assertIn("2 new products entered its catalogue last week, 4 in all.", post["en"])
        self.assertIn("上周目录新收录 2 个产品，共 4 个。", post["zh"])
        self.assertIn("Rising fastest: Alpha +50%, Beta +10%.", post["en"])
        self.assertIn("涨星最快：Alpha +50%、Beta +10%。", post["zh"])
        self.assertIn("Launch it by Thursday 23:59 UTC for next Monday's board.", post["en"])
        self.assertIn("周四 23:59 UTC 前提交，下周一上榜。", post["zh"])
        self.assertTrue(post["en"].endswith("\nhttps://kydlikebtc.github.io/awesome-jev/launches.html"))
        self.assertTrue(post["zh"].endswith("\nhttps://kydlikebtc.github.io/awesome-jev/launches.zh.html"))

    def test_a_week_on_file_for_this_week_is_named_with_how_to_vote(self):
        catalog = CATALOG + [row(f"p{i}", "2026-10-01", f"P{i}") for i in range(3)]
        week = {"week": "2026-W50", "status": "scheduled",
                "launches": [launch(s, n) for n, s in enumerate(["alpha", "beta", "p0", "p1", "p2"], 1)]}
        post = self.compose([week], catalog=catalog)
        self.assertIn("and 2 more; voting closes Sunday 23:59 UTC.", post["en"])
        self.assertIn("等 5 个，投票到周日 23:59 UTC 截止。", post["zh"])
        self.assertNotIn("Launch it by Thursday", post["en"])
        self.assertNotIn("周四 23:59 UTC 前提交", post["zh"])
        # Like the board, the post asks nobody to vote (docs/launches.md, "What is never done").
        for lang in ("en", "zh"):
            self.assertNotRegex(post[lang], r"(?i)\bvote (for|with)|请投|去投票|点 👍")
        named = post["en"].split("On the board this week: ")[1].split(" and 2 more")[0].split(", ")
        titles = {r["slug"]: r["title"] for r in catalog}
        order = [titles[x["product"]] for x in launches.shuffled(week["launches"], "2026-W50")]
        self.assertEqual(named, order[:3], "in the order the board shows a running week")

    def test_a_removed_launch_or_another_weeks_file_is_not_named(self):
        weeks = [{"week": "2026-W51", "status": "scheduled", "launches": [launch("gamma", 3)]},
                 {"week": "2026-W50", "status": "open",
                  "launches": [launch("alpha", 1), launch("beta", 2, status="removed", removed_reason="not-jev")]}]
        post = self.compose(weeks)
        self.assertIn("On the board this week: Alpha; voting closes", post["en"])
        self.assertNotIn("Gamma,", post["en"])

    def test_last_weeks_first_place_only_when_a_vote_counted(self):
        def closed(counted: float) -> dict:
            return {"week": "2026-W49", "status": "closed", "launches": [
                launch("alpha", 1, result={"votes": 3, "counted": counted, "discounted": 0, "rank": 1}),
                launch("beta", 2, result={"votes": 0, "counted": 0.0, "discounted": 0, "rank": 2})]}
        post = self.compose([closed(3.0)])
        self.assertIn("Last week's #1: Alpha (3 votes).", post["en"])
        self.assertIn("上周第一：Alpha（3 票）。", post["zh"])
        self.assertIn("(1.5 votes)", self.compose([closed(1.5)])["en"])
        nobody = self.compose([closed(0.0)])
        self.assertNotIn("#1", nobody["en"])
        self.assertNotIn("上周第一", nobody["zh"])

    def test_an_older_closed_week_is_not_last_week(self):
        old = {"week": "2026-W46", "status": "closed", "launches": [
            launch("alpha", 1, result={"votes": 3, "counted": 3.0, "discounted": 0, "rank": 1})]}
        self.assertNotIn("#1", self.compose([old])["en"])

    def test_nothing_entered_and_nothing_rising_still_makes_a_post(self):
        post = self.compose(snapshots=[], today=dt.date(2027, 3, 1))
        self.assertIn("No new product entered its catalogue last week, 4 in all.", post["en"])
        self.assertIn("上周目录没有新收录产品，共 4 个。", post["zh"])
        self.assertNotIn("Rising", post["en"])
        self.assertIn("1 new product entered", self.compose(catalog=CATALOG[:1] + CATALOG[2:])["en"])

    def test_what_does_not_fit_is_left_out_rising_first(self):
        long = [row(f"r{i}", "2026-10-01", "A rather long product name number " + str(i)) for i in range(3)]
        catalog = CATALOG + long
        snapshots = [reading("2026-11-29", {f"r{i}": 100 for i in range(3)}),
                     reading("2026-12-06", {f"r{i}": 200 - i for i in range(3)})]
        post = self.compose(snapshots=snapshots, catalog=catalog)
        for lang in ("en", "zh"):
            with self.subTest(lang=lang):
                self.assertLessEqual(wp.x_length(post[lang]), wp.TEXT_LIMIT)
                self.assertIn("number 0 +100%", post[lang])
        self.assertNotIn("number 2", post["en"])

    def test_the_same_files_and_day_write_the_same_post(self):
        self.assertEqual(self.compose(), self.compose())

    def test_the_issue_body_holds_both_texts_to_copy(self):
        post = self.compose()
        body = wp.markdown(post)
        self.assertIn(f"### 中文\n\n```text\n{post['zh']}\n```", body)
        self.assertIn(f"### English\n\n```text\n{post['en']}\n```", body)
        self.assertIn("Nothing here is posted outside this repository", body)
        self.assertIn("readings of 2026-11-29 and 2026-12-06", body)


class RealTreeTest(unittest.TestCase):
    def test_todays_files_make_a_post_that_fits(self):
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        today = launches.as_of(catalog) or MONDAY
        post = wp.compose(catalog, read_board(catalog), today)
        for lang in ("en", "zh"):
            with self.subTest(lang=lang):
                self.assertLessEqual(wp.x_length(post[lang]), wp.TEXT_LIMIT)
                self.assertIn("awesome-jev", post[lang])


if __name__ == "__main__":
    unittest.main()
