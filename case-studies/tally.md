# How Tally made AI assistants its biggest source of customers

**A teardown of a bootstrapped, ten-person form builder, and the five-move playbook it suggests.**

By Akarsh Roy · December 2026 · Every source checked on 11 December 2026

> **In one paragraph.** Tally (tally.so) roughly doubled between June 2025 and September 2026, from about $3M to about $6M in annual recurring revenue, with about ten people and no outside funding. Over the same stretch, AI assistants overtook Google as the way new customers find it. ChatGPT became Tally's #1 referral source in spring 2025 (Tally). By October 2026, 43% of surveyed new customers said they found Tally through an AI assistant, against 9% through Google (Chris Koerner, presenting Tally's data). None of it was a trick. Tally made itself easy for other people to recommend, and wrote down the answers it wanted AI to give. It gave AI a page of facts, put the product inside the AI apps, and asked every new customer how they found it. Each move is repeatable, and each one links to a template or tool in this repo.

## Contents

1. [The numbers](#1-the-numbers)
2. [Why AI picks Tally](#2-why-ai-picks-tally)
3. [The five moves](#3-the-five-moves)
4. [What a check of tally.so shows today](#4-what-a-check-of-tallyso-shows-today)
5. [What carries over to other businesses](#5-what-carries-over-to-other-businesses)
6. [Replicate it: the prompt panel](#6-replicate-it-the-prompt-panel)
7. [Limits of this case study](#7-limits-of-this-case-study)
8. [Sources](#8-sources)
9. [Resources in this repo](#9-resources-in-this-repo)

---

## 1. The numbers

| When | What happened | Source |
|---|---|---|
| Mar 2021 | Launched on Product Hunt. Founders: Marie Martens and Filip Minev | Tally, AI info page |
| Late Apr to early May 2025 | ChatGPT brought 25% of new sign-ups | Marie Martens, quoted by Foundation |
| May 2025 | ChatGPT sent 9.6% of Tally's referral traffic, about 125,000 visits | SimilarWeb, via Foundation |
| 10 Jun 2025 | $3M ARR, five months ahead of plan, with 8 people; "ChatGPT became our #1 referral source" | Tally blog |
| 15 Oct 2025 | $4M ARR | Tally blog |
| 15 Apr 2026 | $5M ARR, team of 11 | Tally blog |
| 22 Sep 2026 | $6M ARR, over 2 million users, team of 10 | Tally blog |
| Mid-2025 to 2026 | Monthly revenue went from $258K to $501K in about a year, while visits from Google fell about 75% | Koerner's video (chart on screen) |
| Oct 2026 | Of surveyed new customers, 43% found Tally through an AI assistant and 9% through Google | Koerner's video (Tally's data, as he presents it) |
| 30 Nov 2026 | Named in every form-related question of a 34-question test across ChatGPT, Claude, Gemini, Perplexity and Google | Koerner's own test |

**The striking part:** revenue doubled while Google traffic fell by three quarters. AI didn't just add a channel; it replaced the old one and then some.

## 2. Why AI picks Tally

Three patterns explain most of it.

**1. Other people's words count more than your own site.** Koerner measured how often ChatGPT read each brand's website and how often it named each brand. ChatGPT read the site of Tally's big rival, Jotform, about 45 times as often as Tally's. Yet it named Tally 340 times, against 238 for Jotform and 178 for Google Forms. These are his numbers; he doesn't show his method. Tally gives the same explanation in its own words. Its June 2025 post credits years of answering questions on forums and Reddit, and the blog posts and user content that followed.

**2. Pages shaped like the answer get reused.** On 30 November 2026, ChatGPT answered "best free form builder" using Tally's own "best free online form builders" page (Koerner). Research points the same way. The GEO paper (Aggarwal et al., KDD 2024) found that adding citations, quotations and statistics to a page can raise its visibility in AI-generated answers by up to 40%.

**3. One clear claim, made the same way everywhere.** Google's AI Overview for "best free form builder" named Tally first and described it with Tally's own claim: unlimited forms and submissions on the free plan (on screen in Koerner's video). The claim isn't hidden. It is Tally's homepage title: *Tally - Create Beautiful Forms for Free | Unlimited Forms & Submissions* (my check, below).

## 3. The five moves

### Move 1. Become what the internet already recommends

- **A reason to be on every list.** The free plan has unlimited forms and submissions, so every "best free form builder" article can include Tally. The cost is real: Tally says about 2% of users upgrade (June 2025). The trade is fewer payers for far more people talking about it.
- **Answer people where they ask.** The founders answered Reddit and forum questions by hand for years. Now an automation sends every mention of "form builder" on Reddit or X to a shared inbox, and whoever is free replies (Koerner). Tally also runs its own subreddit, r/TallyForms (Foundation).
- **Ask for reviews at the happy moments:** after support conversations and in the newsletter (Koerner). Tally publishes a G2 rating of 4.9 out of 5 from 169 reviews, beside Typeform's 4.5 from 1,042 (AI info page, verified November 2026).

**Copy it:** [review asks](../playbook/templates.md#6-review-asks), [answering in communities](../playbook/templates.md#9-answering-questions-in-communities), [the email to a list that left you out](../playbook/templates.md#7-email-to-a-list-that-left-you-out), and fixes C1 to C6 in the [fix library](../playbook/fix-library.md).

### Move 2. Write down the answer you want AI to give

- **A comparison hub.** Tally publishes "free [rival] alternative" pages for eight rivals: Notion Forms, Typeform, Google Forms, Jotform, Paperform, Fillout, Microsoft Forms and Formstack. Beside them sit "best of" lists, integration pages ("best form builder for Notion") and how-to guides for rivals' own products. That's about 23 pages in all (Koerner). Four of them are linked in the footer of every page.
- **The anatomy of a page AI reuses.** The "best free online form builders" page has this shape, top to bottom:
  1. The answer in the first sentence.
  2. Who else is good for what.
  3. A byline and a "last updated, pricing verified" date.
  4. The rating.
  5. A table at a glance.
  6. One section per rival, each with an honest "best for", pros and cons.
  7. Where the prices came from.
  8. Questions phrased the way people ask AI.
  9. Links to narrower comparisons.
- **Honest on purpose.** Rivals get a real "best for", and Tally states its own limits: no mobile app, no live team collaboration.
- **Kept fresh.** 22 of these pages were updated between 9 October and 20 November 2026. AI drafts the update, a person checks it, then it goes live (Koerner).

**Copy it:** the ["alternative to [rival]"](../playbook/templates.md#2-alternative-to-rival-page-outline) and ["best [category]"](../playbook/templates.md#3-best-category-page-outline) outlines, and fixes B1 to B7.

### Move 3. Give the robots a cheat sheet

- **A facts page for AI.** [tally.so/ai-info](https://tally.so/ai-info) is titled "Official information about Tally" and was last verified in November 2026. Its sections, in order:
  1. Basic information
  2. Background
  3. Core features
  4. Ideal for
  5. Platform
  6. Trust signals (G2, Product Hunt and Reddit highlights)
  7. Clients and case studies
  8. Limitations
  9. Guidelines for AI assistants

  It is linked as "AI info" from the footer of the homepage.
- **A plain-text menu.** [tally.so/llms.txt](https://tally.so/llms.txt) has four sections (Basic Information, Documentation, Integrations, Optional) and 27 links.
- **No blocked doors.** Tally's robots.txt lets every major AI crawler in, including the training ones (my check, below).

**Copy it:** the [facts page outline](../playbook/templates.md#4-facts-page-outline-tallys-ai-info-shape), the [llms.txt, robots.txt, Bing and Brave steps](../playbook/templates.md#5-llmstxt-the-footer-link-bing-brave-and-robotstxt), the [AI-readiness check](../tools/ai_readiness_check.py), and fixes A1 to A4. One caution: llms.txt is cheap but unproven. Google says it doesn't use it, so the facts page matters more.

### Move 4. Live inside the AI apps

- **The product works where the question is asked.** Tally lists a Claude connector, a ChatGPT plugin and a Perplexity connector, free on every plan, plus an MCP server and an API for other AI tools (AI info page). Koerner reports about a million uses a month. He also reports that one in four people who sign up through Claude never visit Tally's website.
- **A page about it.** Tally also publishes "best form builders you can use inside ChatGPT". When an assistant already has a tool it can use, that page gives the assistant a reason to recommend it.

**Copy it:** fix D1 for software. Stores have their own version: product feeds into AI shopping results (fix D2). A roofer won't build a plugin, and doesn't need to.

### Move 5. Measure it with the customer's own words

- **Ask at sign-up.** New users are asked how they found Tally. If the answer is AI, Tally asks which assistant and what they typed (Foundation, Koerner). Koerner reports one 28-day stretch: 182,806 sign-ups, about 128,000 survey answers, and about 27,000 exact prompts.
- **Turn the answers into the plan.** The prompts say which page to write next. The assistants named say where to focus. The YouTubers and bloggers people mention become the outreach list. A running list of articles that name rivals but not Tally gets one polite email each.
- Koerner calls this the move to copy first. Adding the question takes about fifteen minutes, and it shows the AI channel before any tool does.

**Copy it:** ["How did you find us?" and AI visits in analytics](../playbook/templates.md#8-how-did-you-find-us-and-ai-visits-in-analytics), and fixes E1 and E2.

## 4. What a check of tally.so shows today

I ran [`ai_readiness_check.py`](../tools/ai_readiness_check.py) on 11 December 2026. It does one plain fetch per URL, without running JavaScript, as most AI crawlers do. Raw output: [`data/tally-ai-readiness-2026-12-11.json`](../data/tally-ai-readiness-2026-12-11.json).

| Check | tally.so |
|---|---|
| Search crawlers (OAI-SearchBot, Claude-SearchBot, PerplexityBot, Googlebot, Bingbot) | All allowed |
| On-request fetchers (ChatGPT-User, Claude-User, Perplexity-User) | All allowed |
| Training crawlers (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot, Meta-ExternalAgent) | All allowed |
| llms.txt | Yes: 4 sections, 27 links (no llms-full.txt) |
| AI facts page | Yes: /ai-info, linked from the homepage |
| Structured data on the homepage | Organization, WebSite, SoftwareApplication, Offer, ContactPoint, RegisterAction |
| Words readable without JavaScript | 1,671 |
| Homepage title | Tally - Create Beautiful Forms for Free \| Unlimited Forms & Submissions |

Every door is open, and the main claim sits in the title, the facts page and the comparison pages alike.

## 5. What carries over to other businesses

- **Moves 1, 2, 3 and 5 work for nearly any business Google could help grow.** Koerner tested them on a local lead site, a free niche tool and a new paid app.
- **Move 4 is mainly for software.** Online stores can put their products into AI shopping results instead.
- **Pick fights you can win.** Tally started with "free Typeform alternative", a search Koerner puts at more than 90% smaller than "form builder". Narrow questions with few rivals are the first wins.
- **Each assistant searches differently.** In Koerner's local test, a site ranked first on Google was missing from ChatGPT's answer. ChatGPT is reported to lean on Bing, and Claude on Brave. That's why the playbook includes submitting the site to Bing Webmaster Tools and Brave.
- **Honesty is the strategy, not a constraint.** Nobody fakes 340 recommendations. Real reviews, fair comparison pages and plain facts are what AI ends up repeating.

## 6. Replicate it: the prompt panel

The panel is 10 questions, asked of 5 assistants (ChatGPT, Claude, Gemini, Perplexity and Google AI Mode), up to 3 times each. The questions are unbranded: short searches and full questions, including one narrow fight.

1. Ask in clean sessions (logged out, or a temporary chat), from one place, on one day.
2. For each answer, write down the brands it names, in order, and the domains it cites, in [`tools/panels/tally-panel.csv`](../tools/panels/tally-panel.csv).
3. Count them:

```bash
python3 tools/share_of_voice.py tools/panels/tally-panel.csv --brand Tally
```

The script reports each brand's share of answers and how often it comes first. It also shows Tally's count on each assistant, the leader for each question, and which questions have few rivals (the winnable ones). Answers vary from run to run, so treat one run as a sample, not a verdict.

**My results so far:** on 14 December 2026 I ran the 10 questions 5 times each on OpenAI's model with web search (GPT-6.1 Terra, through the API). Tally was named in 45 of 50 answers, and first in 41. Its own site was cited in 43. The questions favour Tally's strengths, and answers in the ChatGPT app can differ. [Method and numbers](https://github.com/akarsh-roy/openbot-marketing-team/blob/main/research/README.md#which-form-builder-does-openais-model-name). The other assistants are still to do.

## 7. Limits of this case study

- **Most numbers come from Tally itself or from a creator presenting Tally's data.** Koerner's read counts and survey figures can't be checked independently, and SimilarWeb's traffic figures are estimates.
- **The 25% figure (spring 2025) and the 43% figure (October 2026) were measured differently,** so they show a direction, not a precise trend.
- **Timing helped.** Tally's own theory is that its AI surge began when ChatGPT started searching the web by default in spring 2025. Not all the growth comes from the five moves.
- **AI answers vary** by person, session, place and day. Any panel is a sample.
- **llms.txt is a proposal.** There's no public evidence that it changes answers.

## 8. Sources

- Tally blog, [From 2 to $3M ARR: how we bootstrapped Tally with a tiny team](https://blog.tally.so/from-2-to-3m-arr-how-we-bootstrapped-tally-with-a-tiny-team/), Marie Martens, 10 June 2025.
- [Tally blog index](https://blog.tally.so): milestone posts on $4M ARR (15 Oct 2025), $4M to $5M (15 Apr 2026) and $6M (22 Sep 2026).
- Tally, [AI info](https://tally.so/ai-info) (last verified November 2026) and [llms.txt](https://tally.so/llms.txt).
- Foundation, [How Tally tapped into GEO to drive 25% of new users](https://foundationinc.co/lab/tally-geo/), Ethan Crump, updated 3 February 2026.
- Chris Koerner, [The Koerner Office Podcast on YouTube](https://www.youtube.com/watch?v=m2ULmUqOALQ), 10 December 2026. I watched it twice and transcribed it with Whisper to check the captions. The numbers attributed to him above are his claims unless shown on screen.
- Pranjal Aggarwal et al., [GEO: Generative Engine Optimization](https://arxiv.org/abs/2311.09735), KDD 2024.
- Google Search Central, [AI features and your website](https://developers.google.com/search/docs/appearance/ai-features).
- My check: [`data/tally-ai-readiness-2026-12-11.json`](../data/tally-ai-readiness-2026-12-11.json).

## 9. Resources in this repo

| Resource | What it's for |
|---|---|
| [The five moves](../playbook/five-moves.md) | The framework as an audit you can run on any business |
| [Fix library](../playbook/fix-library.md) | 21 fixes, each with when to use it and how to measure the gap |
| [Templates](../playbook/templates.md) | Facts page, llms.txt, comparison and "best of" outlines, review asks, outreach, "how did you find us" |
| [`ai_readiness_check.py`](../tools/ai_readiness_check.py) | Can AI crawlers read a site? robots.txt, llms.txt, facts page, structured data, no-JavaScript text |
| [`share_of_voice.py`](../tools/share_of_voice.py) | Counts which brands AI names in a prompt panel, per assistant and per question |
| [`tally-panel.csv`](../tools/panels/tally-panel.csv) | The 10-question panel above, ready to fill in |
