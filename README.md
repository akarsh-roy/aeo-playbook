# AEO playbook

**How to get a business recommended by AI assistants: case studies, a five-move audit, templates and small Python tools.**

Answer engine optimization (AEO) is the work of getting a brand named and cited by ChatGPT, Claude, Gemini, Perplexity, and Google's AI Overviews and AI Mode. This repo is my working kit for it.

By **Akarsh Roy**, marketing engineer · akry2582@gmail.com

---

## Start here

**[Case study: How Tally made AI assistants its biggest source of customers](case-studies/tally.md)**

Tally is a bootstrapped form builder with about ten people. It roughly doubled, from about $3M to about $6M ARR, while AI assistants overtook Google as the way customers find it. The case study does three things:

- breaks Tally's growth into five repeatable moves;
- cross-checks every number against Tally's own posts and third-party data;
- adds a fresh technical check of tally.so.

## The playbook

| | |
|---|---|
| [The five moves](playbook/five-moves.md) | The audit: what AI rewards, how to run a prompt panel, which fixes to pick first, and the lines I don't cross |
| [Fix library](playbook/fix-library.md) | 21 fixes, each with when to use it, how to measure the gap and the effort |
| [Templates](playbook/templates.md) | AI facts page, llms.txt, "alternative to [rival]" and "best [category]" pages, review asks, outreach emails, "How did you find us?" |

## Tools

Python 3, standard library only. Nothing to install. Tests: `python3 -m unittest discover -s tools/tests`.

**[`ai_readiness_check.py`](tools/ai_readiness_check.py): can AI crawlers read a site?** It checks:

- robots.txt rules for 14 AI crawlers;
- llms.txt, and an AI facts page;
- the homepage's structured data;
- how much of the homepage is readable without JavaScript.

```bash
python3 tools/ai_readiness_check.py tally.so --json data/tally.json
```

```text
1. AI crawlers in robots.txt (HTTP 200)
   search      OAI-SearchBot allowed · Claude-SearchBot allowed · PerplexityBot allowed · Googlebot allowed · Bingbot allowed
   ...
2. llms.txt          yes: 4 sections, 27 links (llms-full.txt: NO)
3. AI facts page     yes: https://tally.so/ai-info (linked from the homepage, HTTP 200)
4. Homepage          ...readable without JavaScript: 1,671 words
```

**[`share_of_voice.py`](tools/share_of_voice.py): which brands does AI name?** Ask a set of questions, record what each answer names, and it reports:

- each brand's share of answers, and how often it comes first;
- your brand on each assistant;
- the questions with few rivals, which are the ones you can win.

```bash
python3 tools/share_of_voice.py tools/examples/synthetic-runs.csv --brand "Brand A"
```

The [Tally panel](tools/panels/tally-panel.csv) has 10 questions × 5 assistants × 3 tries, ready to fill in. The [example file](tools/examples/synthetic-runs.csv) uses made-up brands, only to show the output.

**[AI Visibility Tracker](https://github.com/akarsh-roy/ai-visibility-tracker): the same idea in a Google Sheet.** It asks the questions for you on up to five AI engines, then records which brands each answer names and which sites it cites. It needs your own API keys.

## Data

- [`data/tally-ai-readiness-2026-12-11.json`](data/tally-ai-readiness-2026-12-11.json): the full check of tally.so, run on 11 December 2026.

## About me

I'm a marketing engineer working on AEO. I research how AI assistants pick what to recommend, measure it with prompt panels, and build the pages and tools that change it. I build with Python and Claude Code.

Before AEO, I spent three years in paid search and social at Omnicom (IPG) and Dentsu, on brands including Myntra and Intel. I have a B.E. in Computer Science.

## Notes

- Every number in the case studies says who it comes from: the company itself, a third party, or my own check.
- The tools only read public pages, one request per URL.
