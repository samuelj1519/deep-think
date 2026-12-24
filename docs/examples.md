# Try Deep Think

Select `deep-think` using your agent's skill picker or invocation syntax. These synthetic examples are edited illustrations of the 3-step protocol: calibrate level and scope, verify before concluding, and deliver a professional report with concrete value to you.

## 1. Deep topic analysis with adaptive calibration

> Help me deeply understand event-driven queues vs. polling for backend jobs.

**Turn 1 — One brief calibration round (only because the topic is broad and goal/level are unstated)**

Before writing a report, give me three quick details:
1. Your current familiarity (new to queues, have used one in production, or designing architecture)?
2. Primary goal (build a mental model, decide on a stack, or debug an existing system)?
3. Any hard constraints (team size, traffic scale, latency or reliability bar)?

**User reply**

> Practitioner—I've shipped cron/polling jobs before. I'm deciding whether a 3-person team should migrate a ~50k events/day billing-adjacent workflow. Reliability and low maintenance matter more than sub-second latency.

**Turn 2 — Structured professional report**

- **Executive conclusion:** Keep polling with an idempotent DB-backed job table for now (high confidence within the stated scale and team constraints). A queue solves latency and fan-out scaling you do not currently have, while adding operational failure modes you would have to maintain.
- **Core mechanism and mental model:** Think of polling vs. queues as *where state and failure recovery live*. A DB-backed polling table keeps state change and job creation in one transaction, so "did we record the event and enqueue the work?" cannot diverge. A separate broker splits those into two systems, introducing dual-write gaps, outbox patterns, consumer lag, and dead-letter replay.
- **Evidence, trade-offs, and key distinctions:** At 50k events/day (~0.6 events/sec average, perhaps 5–10/sec burst), a properly indexed relational table (`status`, `next_run_at`, `FOR UPDATE SKIP LOCKED`) handles the load comfortably without a new infrastructure component. If the workflow is billing-adjacent, transactional consistency and easy SQL inspection outweigh broker throughput. *(Without inspecting your actual peak burst rate, DB engine, and payload size, those figures are design-level estimates—check them against production metrics first.)*
- **Strongest objections and reversal conditions:** The strongest case for switching is multi-consumer fan-out or spiky traffic that saturates DB connections/locks during polling sweeps. Revisit the choice if any of these hold: sustained burst load pushes job-table locking onto DB CPU, more than 2–3 independent teams need to subscribe to the same events, or sub-second end-to-end latency becomes a hard requirement.
- **Reusable mental model:** *Avoid keeping two separate ledgers.* Whenever two systems have to agree on the same facts, the real trouble is rarely normal speed—it is fixing the mess when one side updates and the other fails. That is the same reason small teams keep state and jobs in one database, small shops avoid tracking inventory and sales in two disconnected spreadsheets, and work gets dropped most often at handoffs between departments.
- **Value and implications for you:**
  - *Mental-model update:* Queues are not a universal "next maturity step"; for low-throughput, high-integrity jobs, they often shift complexity from application code into distributed failure recovery.
  - *Avoidable trap:* Migrating to a broker before adopting idempotent handlers and dead-letter visibility still loses or duplicates billing work—just across two systems instead of one.
  - *Concrete next steps:* Add a `status` + `attempts` + `next_run_at` index, enforce idempotency keys on handlers, alert on oldest pending job age, and record peak events/minute before considering a broker.

## 2. Claim and metric verification

> Two summaries say our event attendance doubled when we dropped advance reservations. Both cite one gate report showing counts rose from 100 to 200. A separate ticket log with repeat scans removed shows 80 unique visitors before and 100 after; a guest concert also ran the second day. Should we drop reservations next time?

**Sample answer**

- **Executive conclusion:** Do not treat "attendance doubled" as established, and hold off on making no-reservation a permanent rule until you isolate the guest-concert effect.
- **Evidence and distinctions:** Both summaries derive from a single gate report—so they count as **one source**, not independent confirmation—and that report counts *entries* (including repeat scans) rather than unique people. Deduplicated ticket logs show unique attendance rose **25%** (80 to 100), not 100%. Meanwhile, the guest concert ran on the same day, confounding cause and effect.
- **Strongest objection and missing check:** Dropping reservations may still have driven part of the +20 unique visitors, and a daily total cannot prove whether simultaneous occupancy stayed inside venue limits.
- **Value and next steps:** Run one comparable event *without* special programming while tracking deduplicated entries and peak interval occupancy; only generalize if both attendance and capacity stay acceptable.

## 3. Targeted multi-turn follow-up (no forced report template)

For narrow questions or updates to earlier numbers, Deep Think skips the full report layout and recomputes every dependent conclusion directly.

> *Turn 1:* A new printer quotes $50 setup plus $1/poster against our usual $2/poster. Three newsletters say it saves 25%, all citing one quote for 100 posters. We'll order either 40 or 80 posters.
>
> *Sample answer:* The 25% claim holds only at 100 posters ($150 vs. $200; all three newsletters share one source). Wait for the count: choose the usual printer at 40 ($80 vs. $90) and the new printer at 80 ($130 vs. $160). Break-even is 50 posters.
>
> *Turn 2:* The printer corrected setup to $90. Everything else stands. What changes?
>
> *Sample answer:* Choose the usual printer for either order. The 40-poster choice holds ($80 vs. $130), but 80 flips ($160 vs. $170). Break-even moves from 50 to 90 posters, and the 100-poster saving drops to $10 (5%).

[Back to the README](../README.md) · [Read the skill](../SKILL.md)
