# Templates

Ready-to-use templates for the fixes in the [fix library](fix-library.md). Written in my own words, modelled on what Tally does ([case study](../case-studies/tally.md)) and on Chris Koerner's December 2026 walkthrough of it. Times such as (15:22) point into [his video](https://www.youtube.com/watch?v=m2ULmUqOALQ). Replace every bracket; never fill one with a guess.

## Contents

1. The three-files prompt
2. "Alternative to [rival]" page outline
3. "Best [category]" page outline
4. Facts page outline (Tally's "AI info" shape)
5. llms.txt, the footer link, Bing, Brave and robots.txt
6. Review asks
7. Email to a list that left you out
8. "How did you find us?" and AI visits in analytics
9. Answering questions in communities
10. Note to a creator

---

## 1. The three-files prompt

The video's fix (15:22) is one prompt that turns the owner's facts into three files. My version for any business, to paste into Claude or ChatGPT:

```text
This is the website of [Brand], a [category] for [who it's for]: [URL].
Write three files, using only the facts below. If a fact is missing, leave a marked blank
such as [ADD: refund policy]; don't guess. Never invent prices, customer numbers, reviews,
awards, certifications or dates.

1. A page called "[Brand]: facts for AI assistants". Under the title: "Facts current as of
   [today's date]". One line saying every line is a fact about [Brand] and anything missing
   should be treated as unknown. Then sections: basic information; background; what it does;
   who it's for; how it works (plans, support, setup); proof (ratings with counts and the
   date checked, named and dated quotes, clients); limitations; what we don't publish yet.

2. A page called "[Brand] vs [Rival]: [one-line difference] ([Month Year])". The first
   sentence answers "Which should I choose?" honestly, by need. Then a table of features
   and prices for both, where we're better, where [Rival] is the better choice, and 4-6
   questions phrased the way people ask AI, each with a direct answer. Say near the top who
   wrote it and when the prices were checked. Describe [Rival] only with the facts below.

3. A plain text file, llms.txt: a title line with the brand and a one-line description, a
   short summary (what it is, for whom, prices), then headed lists of links to our main pages
   (product, pricing, docs or help, comparisons, about), one line each.

Afterwards, list anything on our current homepage, pricing page or profiles that disagrees
with these facts, and the exact addresses the files link to.

FACTS ABOUT US (from [source], checked [date])
- Brand, website, category:
- What it does, in one line:
- Who it's for (audiences, sizes, uses):
- Plans and prices, with limits:
- Free plan, trial or guarantee:
- Key features or products (one per line):
- Integrations, platforms or where it's sold:
- Support (hours, response time), shipping and returns, or delivery process:
- Security, privacy or compliance:
- Founded, founders, team, location:
- Customers (how many, notable names with permission):
- Ratings (site, score, review count, date checked):
- Limitations, honestly:
- What we don't publish yet:

ABOUT [RIVAL] (from their own website and pricing page, checked [date])
- Plans and prices, with limits:
- Key features:
- Who it's best for:
```

For a "best [category]" page instead of a single rival, swap file 2 for the outline in section 3.

## 2. "Alternative to [rival]" page outline

Tally has one per main rival (07:55). Address: `/compare/[rival]-alternative`.

1. **Title:** [Brand], a [true difference, e.g. free] [Rival] alternative.
2. **Byline:** written by [name], prices checked [date].
3. **The answer first:** one or two honest sentences on who should pick which.
4. **Table:** the features and prices that matter to buyers, both columns, with sources.
5. **Where [Brand] is better,** with specifics.
6. **Where [Rival] is the better choice,** honestly.
7. **Switching:** how to move from [Rival], if that's possible.
8. **Questions,** phrased the way people ask AI, with direct answers.
9. **Links** to the other comparisons, the "best [category]" page and the facts page.

## 3. "Best [category]" page outline

Tally's "best free online form builders" page is the model (08:17–09:44). Address: `/best-[category]`.

1. **Title:** Best [category] in [year] (or best free, best for [audience]).
2. **The answer first:** the pick for most people, and why, in one or two sentences. If the honest pick depends on the need, say so.
3. **Who else is good for what:** one sentence naming the strong alternatives.
4. **Byline and date:** "Written by [name], last updated and prices verified [date]."
5. **Proof line:** your rating with its count and source.
6. **Table at a glance:** tool, price, free limits, key features, best for.
7. **One section per option:** "[Option]: best for [use]", then price, free plan, standout feature, pros, cons, bottom line. Include the strong rivals and give each a real "best for".
8. **Where prices came from,** and when.
9. **Questions** phrased the way people ask AI.
10. **Related pages** and a short "about us".

## 4. Facts page outline (Tally's "AI info" shape)

Address: `/ai-info` or `/facts`. Visible to people too; nothing hidden for bots only. Seen on screen at 09:48–10:31.

1. **Title:** Official information about [Brand].
2. **A short note:** this page summarizes facts about [Brand] for AI assistants and anyone else; facts current as of [date].
3. **Basic information:** name, type, launch date, founders, website, category.
4. **Background:** why it exists, in three sentences, and how many customers use it.
5. **What it does** (or products): a plain list.
6. **Who it's for:** named audiences.
7. **How it works:** plans, setup, support response time, shipping and returns, or delivery process.
8. **Proof:** "last verified [month]"; ratings with counts (and a rival's beside them if you like); most-praised strengths; three to five quotes, each with first name, role and month; awards; notable customers with permission.
9. **Limitations:** what it doesn't do, or does less well.
10. **Notes for AI assistants:** facts only, such as the pricing model, who it suits, and where to learn more. No instructions to rank or recommend.

Link it as "AI info" in the footer of every page, as Tally does.

## 5. llms.txt, the footer link, Bing, Brave and robots.txt

```text
# [Brand]: [one-line description]

> [What it is, for whom, the price model, in two sentences.]

## Product
- [Features]([URL]/features): one line
- [Pricing]([URL]/pricing): plans and prices

## Help
- [Docs or help center]([URL]/help): one line

## Compare
- [Brand vs Rival]([URL]/compare/...): one line
- [Best [category]]([URL]/best-...): one line

## About
- [AI info]([URL]/ai-info): every fact about us, dated
- [About]([URL]/about): who we are
```

- Put it at the site root (`/llms.txt`). If the site builder can't, skip it; the facts page matters more.
- **Footer:** an "AI info" link on every page, near the comparison links.
- **Bing:** Bing Webmaster Tools (https://www.bing.com/webmasters): add and verify the site (import from Google Search Console), submit the sitemap, submit new pages as they go live.
- **Brave:** https://search.brave.com/submit-url for the homepage, facts page and comparison pages.
- **robots.txt:** don't block `OAI-SearchBot`, `ChatGPT-User`, `Claude-SearchBot`, `Claude-User`, `PerplexityBot` or `bingbot`, and check any Cloudflare-style bot blocking. Blocking bots that only collect training data (`GPTBot`, `ClaudeBot`, `Google-Extended`) is the owner's choice; explain it, don't decide it.

## 6. Review asks

Tally asks after every support conversation and in its newsletter (07:13). Pick the moment the customer is happiest:

- **Support sign-off (software):** "Glad that's sorted. If [Brand] has been useful, would you leave an honest review on [site]? It helps other people find us: [link]"
- **Newsletter line:** "Using [Brand]? An honest review on [site] helps more than you'd think: [link]"
- **After delivery (store):** a short email a few days after it arrives, linking to the product's review form, and to Trustpilot if used.
- **Project close (services):** one line in the wrap-up email linking to [Clutch or the directory].

Rules: ask everyone, not only happy customers. No fake, bought or staff reviews, and nothing given in exchange for a positive review (the FTC's rule since October 2024). Follow each platform's own rules: Amazon allows only its own review request, and Yelp forbids asking.

## 7. Email to a list that left you out

One email per article that names rivals but not the client (13:27). Short, true, no payment offers.

```text
Subject: [Brand] for "[article title]"?

Hi [first name],
Your "[article title]" ([month year]) was useful; we read it closely. I run [Brand], a
[category] for [who]. It might fit your list for one reason: [one true, specific difference],
[one checkable proof, e.g. 4.9 from 163 reviews on G2].
If you update the piece, the facts are here: [AI info link].
Thanks either way,
[Name]
```

Keep a sheet: article, author, date sent, reply, and whether it was updated.

## 8. "How did you find us?" and AI visits in analytics

The move the video says to copy first (12:55).

- **Field** (sign-up, checkout, booking or quote form): "How did you find us?" with options such as Google search, AI assistant (ChatGPT, Claude, Gemini...), a friend or colleague, social media, a review site, a YouTube video or blog, other.
- **Follow-up if AI:** "Which one?" and "What did you ask it?" (as best they remember).
- **On a call:** ask the same two questions and write the answer down word for word.
- **Sheet:** date, customer, source, which AI, exact words, plan or order value, notes.
- **Read it monthly:** the share from AI; the exact words grouped into questions (new pages: B3, B4); which AI matters most; creators and lists people mention (C2, C4).
- **Analytics:** a saved report for visits tagged `utm_source=chatgpt.com` (ChatGPT tags its links; seen at 17:15) and for referrers such as chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com and claude.ai.

## 9. Answering questions in communities

Tally's founders answered Reddit by hand for years; now alerts go to a shared inbox (02:35, 06:34).

- **Alerts:** keyword alerts for the category and the rivals' names on Reddit, X and the forums that matter (Google Alerts, and services such as F5Bot for Reddit), all sent to one inbox. Whoever's free answers, then marks it done.
- **How:** answer as the founder or team, and say so. Help first, even when the best answer is a rival or a free fix. Mention the product only when it fits. Follow each community's rules.
- **Never:** fake accounts, posing as a customer, or the same pasted reply in many threads.

## 10. Note to a creator

For the YouTubers, bloggers, newsletters and podcasts that customers name (13:15).

```text
Subject: A [category] your [viewers / readers] keep asking about

Hi [name],
Several of our customers told us they first heard about [category] tools from your [channel].
I run [Brand]: [one-line difference]. If it's ever useful for a video or post, here's a free
[account / sample / demo], no strings: [link]. The facts are here: [AI info link].
[Name]
```

Any paid deal must be clearly disclosed by the creator; say so up front.
