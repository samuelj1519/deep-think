# Try Deep Think

Select `deep-think` using your agent's skill picker or invocation syntax. These synthetic examples are edited illustrations of the checks the skill focuses on.

## 1. Recalculate after a follow-up update

Try these three prompts in the same conversation.

### Check the claim

> Three newsletters say a new printer saves us 25%. They all cite one quote for 100 posters. Our usual printer charges $2 per poster. The new one charges $50 for setup plus $1 per poster. Does the claim hold?

**Sample answer**

Yes, for 100 posters. The new printer charges $150 against the usual $200. The $50 saving is 25% of $200. All three newsletters rely on the same quote, so they count as one source, and the setup fee means the percentage changes with the order size.

### Make a conditional choice

> We'll need either 40 or 80 posters. Both printers can meet the deadline, and we can wait for the final count. Which costs less?

**Sample answer**

Wait for the count. At 40, choose the usual printer ($80 versus $90). At 80, choose the new one ($130 versus $160). They break even at 50 posters.

### Revisit the answer

> The printer sent a correction. Setup costs $90, replacing the $50 figure. Everything else stands. What changes?

**Sample answer**

Choose the usual printer for either order. The choice at 40 holds ($80 versus $130), but at 80 it flips ($160 versus $170). The new break-even point is 90 posters. The original claim changes too: at 100 posters, the saving falls to $10, or 5%.

## 2. Check definitions and what was actually counted

> Two summaries say our event attendance doubled when we dropped advance reservations. Both cite one gate report showing counts rose from 100 to 200. A separate ticket log with repeat scans removed shows 80 unique visitors before and 100 after; a guest concert also ran the second day. Should we drop reservations next time?

**Sample answer**

The two summaries trace back to one gate report, which counts entries rather than unique visitors. After deduplication, unique attendance rose 25% (80 to 100), not 100%. Because the guest concert ran on the same day, the available data cannot isolate the effect of dropping reservations. Before making it a standing rule, compare similar events without extra programming and decide whether peak occupancy—which a daily total cannot verify—stays within venue limits.

## 3. Disprove a guarantee and find a workable alternative

> Three people each read at least two of the same three articles. Must there be an article everyone read? Can we still get everyone into a discussion without assigning more reading?

**Sample answer**

No single article is guaranteed. The three readers could have read AB, BC, and AC. That counterexample disproves the guarantee without telling us what a specific group actually read.

Because any two readers have at least four readings across three articles, every pair shares at least one article. Let two readers discuss their shared article, then rotate in the third reader for a second exchange. If everyone must discuss the same article instead, check their actual reading lists first.

[Back to the README](../README.md) · [Read the skill](../SKILL.md)
