#!/usr/bin/env python3
"""Write the week's post for the owner to publish (since 2026-12-01).

The launch board lives inside this repository, and nobody came to it: the
five launches of 2026-W46 closed with no vote, and no launch was filed for
2026-W47, W48 or W49. On 2026-12-01 the owner chose to post once a week
themselves, wherever they choose, from a text written for them. The
repository still posts nothing outside itself (docs/launches.md,
"Decisions (2026-12-01)"): weekly-post.yml runs this on Mondays and keeps the
text in an issue labelled `weekly-post` and assigned to the owner, which
GitHub notifies them of; they copy a block, post it, and close the issue.

The post, in Chinese and in English, says in this order what applies:

  * what the board is, how many products entered the catalogue last week and
    how many it holds;
  * this week's launches and when voting closes, when a week is on file for
    this week (running, or filed and about to open); like the board, it asks
    nobody to vote for anything (docs/launches.md, "What is never done");
  * last week's first place and its counted votes, when a vote counted
    (launches.placed);
  * the products rising fastest (launches.rising, as many as fit, at most
    RISING);
  * how to launch, when no week runs, and the board's link.

Each text fits one post on X: TEXT_LIMIT, counted as X counts (x_length: a
link is 23, a CJK character or an emoji 2). What does not fit is left out, the
rising products first, one at a time.

Everything is read from files (catalog.json, launches/, history/) and the day
given, so the same tree and the same day write the same text.

Usage:
  python3 scripts/weekly_post.py                    # print both texts
  python3 scripts/weekly_post.py --today 2026-12-07 \\
      --markdown /tmp/post.md --title-file /tmp/title.txt
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import launches  # noqa: E402
from readme.board import Board, board_url, read_board  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog.json"

# X's limit for one post, in its weighted characters.
TEXT_LIMIT = 280
# What X counts a link as, whatever its length.
LINK_WEIGHT = 23
# The most rising products a post names.
RISING = 3
# This week's launches a post names before "and N more".
NAMED = 3
LABEL = "weekly-post"
LINK = re.compile(r"https?://\S+")
# Code points X counts as one character (twitter-text, config v3); every other
# one, CJK and emoji among them, counts two.
LIGHT = ((0x0000, 0x10FF), (0x2000, 0x200D), (0x2010, 0x201F), (0x2032, 0x2037))


def x_length(text: str) -> int:
    """The text's length as X counts it against TEXT_LIMIT."""
    links = LINK.findall(text)
    rest = LINK.sub("", text)
    weight = sum(1 if any(lo <= ord(ch) <= hi for lo, hi in LIGHT) else 2 for ch in rest)
    return weight + LINK_WEIGHT * len(links)


def title(week: str) -> str:
    return f"Weekly post: {week}"


def number(value: float) -> str:
    """A vote count as the board prints it: whole counts without a decimal."""
    return f"{value:,.0f}" if float(value).is_integer() else f"{value:,.1f}"


def facts(catalog: list[dict], board: Board, today: dt.date) -> dict:
    """What this Monday's post can say, all from files and `today`."""
    week = launches.week_of(today)
    last = launches.week_of(today - dt.timedelta(days=7))
    as_of = launches.as_of(catalog)
    products = [r for r in catalog if launches.is_product(r)]
    entered = [
        r for r in products
        if (seen := launches.day(r.get("first_seen"))) and launches.week_of(seen) == last
        and not launches.quiet(r, as_of)
    ]
    this = next((w for w in board.weeks if w.get("week") == week and w.get("status") in ("open", "scheduled")), None)
    on = [board.rows[x["product"]]["title"] for x in board.shuffled(this)] if this else []
    closed = next((w for w in board.weeks if w.get("week") == last and w.get("status") == "closed"), None)
    first = board.ranked(closed)[:1] if closed else []
    winner = None
    if first and launches.placed(first[0].get("result")):
        winner = (board.rows[first[0]["product"]]["title"], float(first[0]["result"].get("counted") or 0))
    risen = board.rising(catalog, RISING)
    readings = [s.get("date", "") for s in board.snapshots[-2:]] if len(board.snapshots) >= 2 else []
    return {
        "week": week,
        "last_week": last,
        "today": today.isoformat(),
        "entered": len(entered),
        "products": len(products),
        "launches": on,
        "winner": winner,
        "rising": [(x["row"]["title"], launches.share(x["gained"], x["before"])) for x in risen],
        "readings": readings,
    }


def sentences(f: dict, lang: str, rising: int) -> list[str]:
    """The post's sentences in reading order, naming `rising` rising products."""
    zh = lang == "zh"
    out = []
    if zh:
        new = f"上周目录新收录 {f['entered']:,} 个产品" if f["entered"] else "上周目录没有新收录产品"
        out.append(f"awesome-jev 是用 Jev 做的产品的发布榜。{new}，共 {f['products']:,} 个。")
    else:
        new = (f"{f['entered']:,} new product{'s' if f['entered'] != 1 else ''} entered its catalogue last week"
               if f["entered"] else "No new product entered its catalogue last week")
        out.append(f"awesome-jev is the launch board for products built on Jev. {new}, {f['products']:,} in all.")
    names = f["launches"]
    if names:
        more = len(names) - NAMED
        if zh:
            listed = "、".join(names[:NAMED]) + (f" 等 {len(names)} 个" if more > 0 else "")
            out.append(f"本周上榜：{listed}，投票到周日 23:59 UTC 截止。")
        else:
            listed = ", ".join(names[:NAMED]) + (f" and {more} more" if more > 0 else "")
            out.append(f"On the board this week: {listed}; voting closes Sunday 23:59 UTC.")
    if f["winner"]:
        name, counted = f["winner"]
        out.append(f"上周第一：{name}（{number(counted)} 票）。" if zh
                   else f"Last week's #1: {name} ({number(counted)} vote{'s' if counted != 1 else ''}).")
    if rising:
        items = f["rising"][:rising]
        if zh:
            out.append("涨星最快：" + "、".join(f"{n} {s}" for n, s in items) + "。")
        else:
            out.append("Rising fastest: " + ", ".join(f"{n} {s}" for n, s in items) + ".")
    if not names:
        out.append("你做了用 Jev 的产品？周四 23:59 UTC 前提交，下周一上榜。" if zh
                   else "Built something on Jev? Launch it by Thursday 23:59 UTC for next Monday's board.")
    return out


def text(f: dict, lang: str) -> str:
    """The post in one language, as many rising products as fit TEXT_LIMIT."""
    url = board_url(lang)
    for rising in range(len(f["rising"][:RISING]), -1, -1):
        body = ("".join if lang == "zh" else " ".join)(sentences(f, lang, rising))
        post = f"{body}\n{url}"
        if x_length(post) <= TEXT_LIMIT:
            return post
    return post


def compose(catalog: list[dict], board: Board, today: dt.date) -> dict:
    f = facts(catalog, board, today)
    return {"week": f["week"], "title": title(f["week"]), "zh": text(f, "zh"), "en": text(f, "en"), "facts": f}


def markdown(post: dict) -> str:
    """The issue body weekly-post.yml keeps: both texts in copyable blocks."""
    f = post["facts"]
    span = " and ".join(f["readings"]) if f["readings"] else "no two readings yet"
    return "\n".join([
        "<!-- Written by scripts/weekly_post.py; weekly-post.yml keeps this issue. -->",
        "",
        f"This week's post for the owner to publish wherever they choose ({f['week']}). Nothing here is posted "
        "outside this repository: copy one block, post it, and close this issue. Next Monday's post replaces it.",
        "",
        "本周的帖子，由仓库主人自己发到想发的地方。仓库不会替你在外面发任何东西：复制一段、发出去，再关掉这个 issue。"
        "下周一会换成新的一条。",
        "",
        "### 中文",
        "",
        "```text",
        post["zh"],
        "```",
        "",
        "### English",
        "",
        "```text",
        post["en"],
        "```",
        "",
        f"<sub>From main on {f['today']}: products entered in {f['last_week']}, launches on file for {f['week']}, "
        f"stars rising between the readings of {span}. Length as X counts it: "
        f"{x_length(post['zh'])} and {x_length(post['en'])} of {TEXT_LIMIT}.</sub>",
        "",
    ])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--today", type=dt.date.fromisoformat,
                        default=dt.datetime.now(dt.timezone.utc).date(), help="the UTC day the post is for")
    parser.add_argument("--markdown", type=pathlib.Path, help="write the issue body here")
    parser.add_argument("--title-file", type=pathlib.Path, help="write the issue title here")
    args = parser.parse_args(argv)
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    post = compose(catalog, read_board(catalog), args.today)
    if args.markdown:
        args.markdown.write_text(markdown(post), encoding="utf-8")
    if args.title_file:
        args.title_file.write_text(post["title"] + "\n", encoding="utf-8")
    print(f"{post['title']}\n\n{post['zh']}\n\n{post['en']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
