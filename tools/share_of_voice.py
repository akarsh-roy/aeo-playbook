#!/usr/bin/env python3
"""Count which brands AI assistants name, from a prompt panel you ran by hand.

Input: a CSV with one row per AI answer and these columns:
  date, engine, question_id, question, try, brands, cited_domains
  - date: when you asked. Rows without a date are skipped (not run yet).
  - brands: the brands the answer named, in the order it named them, separated
    by ";". Leave it empty if the answer named none.
  - cited_domains (optional): domains the answer cited or linked, separated by ";".
Fill it in a spreadsheet, then export it as CSV.

Usage:
  python3 share_of_voice.py panels/tally-panel.csv --brand Tally
  python3 share_of_voice.py runs.csv --brand Tally --alias "Tally=Tally.so|Tally Forms"
  python3 share_of_voice.py runs.csv --brand Tally --json ../data/tally-panel-results.json

Reports:
  - share of voice: the share of answers that name each brand, and how often it comes first
  - your brand on each engine, and the engines that never name it
  - each question: your count, the leader, and how many brands compete for it
    (few names means a fight you can win)
  - the most-cited domains, if you filled in cited_domains

Answers vary from run to run and from person to person: ask in a clean session
(logged out, or a temporary chat), and ask each question more than once.
Standard library only.
"""
import argparse
import csv
import json
import sys
from collections import Counter, defaultdict


def key(name):
    return " ".join(name.split()).casefold()


def parse_aliases(specs):
    """--alias "Tally=Tally.so|Tally Forms" maps every spelling to one name."""
    out = {}
    for spec in specs or []:
        if "=" not in spec:
            sys.exit(f"--alias needs NAME=alias1|alias2, got {spec!r}")
        name, rest = spec.split("=", 1)
        for alias in [name, *rest.split("|")]:
            if alias.strip():
                out[key(alias)] = name.strip()
    return out


def load(path, aliases):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = {"date", "engine", "question_id", "brands"} - set(reader.fieldnames or [])
        if missing:
            sys.exit(f"{path}: missing column(s): {', '.join(sorted(missing))}")
        for r in reader:
            if not (r.get("date") or "").strip() or not (r.get("engine") or "").strip():
                continue
            names, seen = [], set()
            for raw in (r.get("brands") or "").split(";"):
                if not raw.strip():
                    continue
                name = aliases.get(key(raw), " ".join(raw.split()))
                if key(name) not in seen:  # one count per brand per answer
                    seen.add(key(name))
                    names.append(name)
            rows.append({
                "engine": r["engine"].strip(),
                "qid": r["question_id"].strip(),
                "question": (r.get("question") or "").strip(),
                "names": names,
                "cited": [d.strip().lower().removeprefix("www.")
                          for d in (r.get("cited_domains") or "").split(";") if d.strip()],
            })
    return rows


def analyse(rows, brand, top):
    n = len(rows)
    display = {}
    mentions, firsts = Counter(), Counter()
    for r in rows:
        for i, name in enumerate(r["names"]):
            display.setdefault(key(name), name)
            mentions[key(name)] += 1
            if i == 0:
                firsts[key(name)] += 1
    board = [{"brand": display[k], "answers": c, "share": round(c / n, 3),
              "named_first": firsts[k]} for k, c in mentions.most_common(top)]
    res = {"answers": n, "engines": sorted({r["engine"] for r in rows}),
           "questions": len({r["qid"] for r in rows}), "share_of_voice": board}

    if brand:
        b = key(brand)
        by_engine = defaultdict(lambda: [0, 0])
        by_q = defaultdict(lambda: {"named": 0, "answers": 0, "names": Counter(), "question": ""})
        for r in rows:
            hit = any(key(x) == b for x in r["names"])
            by_engine[r["engine"]][0] += hit
            by_engine[r["engine"]][1] += 1
            q = by_q[r["qid"]]
            q["named"] += hit
            q["answers"] += 1
            q["question"] = q["question"] or r["question"]
            q["names"].update(key(x) for x in r["names"])
        res["brand"] = {
            "name": brand,
            "share": round(mentions[b] / n, 3) if n else 0,
            "named_first": firsts[b],
            "rank": next((i + 1 for i, (k, _) in enumerate(mentions.most_common()) if k == b), None),
            "by_engine": {e: {"named": v[0], "answers": v[1]} for e, v in sorted(by_engine.items())},
            "engines_never": sorted(e for e, v in by_engine.items() if v[0] == 0),
        }
        qs = []
        for qid, q in sorted(by_q.items()):
            leader = q["names"].most_common(1)
            qs.append({"id": qid, "question": q["question"], "named": q["named"],
                       "answers": q["answers"], "brands_named": len(q["names"]),
                       "leader": display[leader[0][0]] if leader else None,
                       "leader_answers": leader[0][1] if leader else 0})
        res["questions_detail"] = qs

    cited = Counter(d for r in rows for d in set(r["cited"]))
    res["cited_domains"] = [{"domain": d, "answers": c} for d, c in cited.most_common(top)]
    return res


def plural(n, word):
    return f"{n} {word}" + ("" if n == 1 else "s")


def render(res, brand):
    out = [f"{plural(res['answers'], 'answer')} · {plural(res['questions'], 'question')} · "
           f"engines: {', '.join(res['engines'])}", "",
           "Share of voice (share of answers naming the brand)"]
    for i, row in enumerate(res["share_of_voice"], 1):
        out.append(f"  {i:>2}. {row['brand']:<28} {row['share']:>6.0%}  "
                   f"({plural(row['answers'], 'answer')}, first in {row['named_first']})")
    if brand:
        b = res["brand"]
        out += ["", f"{b['name']}: named in {b['share']:.0%} of answers, rank {b['rank'] or '-'}, first in {b['named_first']}"]
        for e, v in b["by_engine"].items():
            out.append(f"  {e:<20} {v['named']}/{v['answers']}")
        if b["engines_never"]:
            out.append(f"  never named by: {', '.join(b['engines_never'])}")
        out += ["", f"By question ({b['name']} / answers · brands competing · leader)"]
        for q in sorted(res["questions_detail"], key=lambda q: (q["brands_named"], q["id"])):
            lead = f"{q['leader']} ({q['leader_answers']})" if q["leader"] else "-"
            flag = "  <- winnable: few rivals" if q["brands_named"] <= 4 and q["named"] < q["answers"] else ""
            out.append(f"  {q['id']:<5} {q['named']}/{q['answers']} · {q['brands_named']:>2} brands · {lead}  {q['question'][:60]}{flag}")
    if res["cited_domains"]:
        out += ["", "Most-cited domains"]
        for row in res["cited_domains"]:
            out.append(f"  {row['domain']:<36} {plural(row['answers'], 'answer')}")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("csv", help="the panel, one row per answer")
    ap.add_argument("--brand", help="your brand, for the per-engine and per-question view")
    ap.add_argument("--alias", action="append", help='spellings of one brand: "Name=alias1|alias2"')
    ap.add_argument("--top", type=int, default=15, help="how many brands and domains to list")
    ap.add_argument("--json", metavar="FILE", help="also save the results as JSON")
    args = ap.parse_args()
    rows = load(args.csv, parse_aliases(args.alias))
    if not rows:
        sys.exit("No answers yet: fill in date and brands for the rows you ran.")
    res = analyse(rows, args.brand, args.top)
    print(render(res, args.brand))
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=2)
            f.write("\n")
        print(f"\nSaved {args.json}")


if __name__ == "__main__":
    sys.exit(main())
