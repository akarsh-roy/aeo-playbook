# Fix library

Twenty-one fixes for getting a business named by AI assistants, grouped by the [five moves](five-moves.md). Each fix says when to pick it and how to measure the gap against the brand AI names most. Templates for most of them are in [templates.md](templates.md).

D2 and E2 are my additions. The rest come from what Tally does, as shown in the [case study](../case-studies/tally.md).

## A. Let AI find and read you (move 3)

| ID | Fix | Pick it when | Measure the gap | Effort |
|---|---|---|---|---|
| A1 | Let AI read your website | robots.txt or a bot shield blocks AI search crawlers (OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot, Bingbot). Or key pages need a login or JavaScript to show anything. Or prices and docs live only in images or PDFs. **Fix this first: nothing else works until it's fixed.** | "AI tools can read the site": yes or no. Run [`ai_readiness_check.py`](../tools/ai_readiness_check.py), then open pricing and docs logged out with JavaScript off | One hour with a developer |
| A2 | Give AI one page of facts about you | No single page states what you are, who it's for, prices, limits and proof, or AI gets those facts wrong | "A page of facts written for AI": yes or no (look for /ai-info, a footer link, /llms.txt) | One afternoon |
| A3 | Tell Bing and Brave your site exists | Google's AI names you but ChatGPT doesn't, or Bing misses key pages | Search `site:yourdomain` on Bing | Twenty minutes |
| A4 | Fill in the profiles your category is judged on | You're missing or thin on the site that reviews your category: G2 or Capterra for software, app stores, Trustpilot or Amazon for products, Clutch or a directory for services, Google Business Profile for local | Profile complete: yes, partly or no, plus its review count | One afternoon |

## B. Write the answer down (move 2)

| ID | Fix | Pick it when | Measure the gap | Effort |
|---|---|---|---|---|
| B1 | Write an "alternative to [rival]" page for each main rival | "[Rival] alternative" questions go to others | Pages comparing you with a named rival: count | 2–3 hours per page |
| B2 | Write the "best [category]" page yourself | You lose the headline question, and no honest overview exists on your site | "Best [category]" pages on your site: count | 1–2 days |
| B3 | Write pages for each use, audience and integration | Narrow questions ("best [category] for [use]") go to others, or few brands compete for them | Use-case and integration pages: count | Half a day per page |
| B4 | Answer questions in the words people type into AI | Full-sentence questions go to others; your pages never ask and answer a question directly | Pages with questions and direct answers: yes or no | Two hours |
| B5 | Say in one line what you're best for, everywhere | AI describes you vaguely, or your site and profiles each say something different | One "best for" line used everywhere: yes or no | One hour |
| B6 | Publish what AI compares | AI compares on price, limits, features, support, security or track record, and lists yours as unknown | Publishes those details: yes or no | One afternoon |
| B7 | Put a name and a date on key pages, and refresh them | Comparison or pricing pages show old prices, old years or no date | Pages show author and last-updated date: yes or no | Thirty minutes a month |

## C. Earn what other people say (move 1)

This is the central finding of the case study: AI names who others talk about. A real gap here usually matters more than writing pages.

| ID | Fix | Pick it when | Measure the gap | Effort |
|---|---|---|---|---|
| C1 | Ask for reviews at the moments customers are happiest | Leaders have far more reviews, or more recent ones, where your category is judged | Review count and rating; new reviews in the last 30 days | Ten minutes a day |
| C2 | Get onto the lists that leave you out | "Best [category]" articles name your rivals and not you | Lists by others that name you: count | A few weeks of emails |
| C3 | Answer questions where your buyers ask | Buyers ask for recommendations on Reddit, X, forums or communities, and rivals get named | Reddit threads naming you, last 12 months: count | Fifteen minutes a day |
| C4 | Get in front of the creators your customers mention | Customers or AI answers mention YouTubers, bloggers, newsletters or podcasts | Creators in the category who've mentioned you: count | A few weeks |
| C5 | Give the lists a reason to include you | "Best free" lists dominate the category and you have no free plan, trial or starter offer | Free plan, trial or starter offer: yes or no | The owner's decision |
| C6 | Make your facts match everywhere | Your site, profiles, listings and directories disagree on name, prices or features | Main profiles that match the website: x of N | One afternoon |

## D. Live inside the AI apps (move 4)

| ID | Fix | Pick it when | Measure the gap | Effort |
|---|---|---|---|---|
| D1 | Software: let people use you inside ChatGPT and Claude | The product does something people ask an assistant to do, and rivals already have an app, connector or MCP server | ChatGPT app, Claude connector or MCP server: yes or no | A few weeks of developer time |
| D2 | Stores: put your products into AI shopping results | Shopping questions return rivals' products and not yours | Shows in ChatGPT shopping (tested); product feed in Google Merchant Center | One afternoon |

## E. Measure in the customer's own words (move 5)

| ID | Fix | Pick it when | Measure the gap | Effort |
|---|---|---|---|---|
| E1 | Ask every new customer how they found you | Sign-up, checkout or booking doesn't ask, or asks without an "AI assistant" option | Check the forms | Fifteen minutes |
| E2 | Watch AI visits in your analytics | There's no view of visits from AI assistants | Visits tagged `utm_source=chatgpt.com`, and referrals from chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com and claude.ai | Twenty minutes |

## Choosing the first five

Fill these slots in order, and let the data overrule the defaults:

1. **A blocker, if there is one:** A1 (AI can't read the site) or A4 (missing from the site the category is judged on).
2. **Two fixes from group C,** wherever the leaders are clearly ahead.
3. **One fix from group B,** aimed at the questions you lost: B1 for "[rival] alternative" questions, B2 for the headline question, B3 for narrow ones.
4. **A2 (the facts page),** or D1 or D2 when rivals are already inside the AI apps.
5. **E1, so the next round is measured in customers' own words.**

Order them by how much each closes the gap with the leader, and put a quick win first when two are close.
