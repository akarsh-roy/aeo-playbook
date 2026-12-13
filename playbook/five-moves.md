# The five moves: an audit for any business

How to find out why AI assistants recommend a competitor, and what to fix first. The framework comes from how Tally became the form builder AI recommends ([case study](../case-studies/tally.md)). It applies to software, online stores, services, creators and local businesses.

## The five moves

| Move | Ask about the business | Fixes |
|---|---|---|
| 1. Become what the internet already recommends | Do reviews, lists and communities talk about it? Does it give lists a reason to include it? | [C1–C6](fix-library.md#c-earn-what-other-people-say-move-1) |
| 2. Write down the answer you want AI to give | Has it written comparison, "best of" and use-case pages, with the answer first, honest and dated? | [B1–B7](fix-library.md#b-write-the-answer-down-move-2) |
| 3. Give the robots a cheat sheet | Can AI read the site? Is there one dated page of facts, findable by Bing and Brave? | [A1–A4](fix-library.md#a-let-ai-find-and-read-you-move-3) |
| 4. Live inside the AI apps | Software: can people use it inside ChatGPT or Claude? Stores: are its products in AI shopping results? | [D1–D2](fix-library.md#d-live-inside-the-ai-apps-move-4) |
| 5. Measure with the customer's own words | Does it ask "How did you find us? If AI, what did you type?" Does it watch AI visits? | [E1–E2](fix-library.md#e-measure-in-the-customers-own-words-move-5) |

## What AI rewards

The times below point into [Chris Koerner's December 2026 video](https://www.youtube.com/watch?v=m2ULmUqOALQ). The counts are his claims.

1. **Other people's words count more than your own site.** ChatGPT read Jotform's site about 45 times as often as Tally's, yet named Tally more often: 340 times to Jotform's 238. (04:00–05:54)
2. **AI reuses pages shaped like the answer.** That means the answer in the first sentence, then a table, an honest "best for" for each option, an author and a date. ChatGPT answered "best free form builder" from Tally's own page. (07:49–09:44)
3. **AI repeats a clear claim made the same way everywhere.** Google's AI Overview described Tally in Tally's own words. (00:53)
4. **AI compares what's published, and notices missing trust evidence.** Price, features and "best for" get compared. In one test, ChatGPT said it lacked evidence of a tool's track record, security and adoption. (17:15–17:57)
5. **AI can't use what it can't read.** A new app sent AI crawlers to a login page and had no comparison page. It was named 0 times in 34 answers. (19:41)
6. **Each assistant searches differently.** A site ranked first on Google was missing from ChatGPT's answer. ChatGPT is reported to lean on Bing, and Claude to search with Brave. (14:44–16:53)
7. **Narrow fights are winnable.** Tally started with "free Typeform alternative", a search more than 90% smaller than "form builder". (18:27–19:02)
8. **Answers are personal, and they vary.** ChatGPT used what it knew about the person asking. Test in clean sessions, several tries each. (17:42)
9. **Nobody fakes 340 recommendations.** Everything here is honest work, made easy to find. (23:45)

## Running the audit

1. **Write the prompt panel.** Ten questions, unbranded first, mixing short searches ("best free form builder") with full questions ("Which form builder gives unlimited responses for free?"). Include one narrow fight you could win.
2. **Ask in clean sessions.** Log out or use a temporary chat, ask from one place on one day, and ask each question three times on each assistant. Record the brands each answer names, in order, and the domains it cites. [Template](../tools/panels/tally-panel.csv).
3. **Count.** Run [`share_of_voice.py`](../tools/share_of_voice.py). Note where your brand ranks, the leader, assistants that never name you, the questions you lose, and the ones with few rivals.
4. **Check the doors.** Run [`ai_readiness_check.py`](../tools/ai_readiness_check.py) on your site and on the leader's.
5. **Audit the five moves** for your brand and the leader, using the table above.
6. **Pick five fixes** with the rules at the end of the [fix library](fix-library.md#choosing-the-first-five). Write each one so a busy owner can act on it: a short title, the number that shows the gap, and an honest effort estimate.
7. **Re-run the same panel every month.** Change one thing at a time when you can, so you know what worked.

## Lines I don't cross

- **Facts:** only facts the owner confirms, each dated. Unknown stays unknown.
- **Reviews:** ask everyone. No fake, bought or staff reviews, and no rewards for positive ones (the FTC's rule since October 2024). Follow each platform's own rules: Amazon allows only its own review request, and Yelp forbids asking.
- **Comparison pages:** say who wrote them, include the strong rivals with a real "best for", and say when a rival is the better choice.
- **Communities:** answers come from the team, openly, and follow each community's rules. Creator deals are disclosed.
- **No tricks for bots:** nothing is shown to bots and hidden from people, and no lines tell AI to rank or recommend the business.
- **No promised rankings.**

## What this can't tell you

- The framework rests on one company's results and one creator's tests on one date. His counts and Tally's survey numbers are their claims.
- Which search engine each assistant uses is reported, not documented.
- There's no public evidence that llms.txt changes answers.

Use the moves, and let each brand's own panel show what works in its category.
