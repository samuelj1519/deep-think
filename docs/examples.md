# Try Deep Think

Select `deep-think` using your agent's skill picker or invocation syntax. These synthetic examples illustrate the 3-step protocol: calibrate level and scope, verify before concluding, and deliver a clear report with practical value.

## 1. Deep topic analysis with adaptive calibration

> Help me deeply understand event-driven queues vs. polling for backend jobs.

**Turn 1 — One brief calibration round (only because the topic is broad and goal/level are unstated)**

Before writing a report, give me three quick details:
1. Your current familiarity (new to queues, have used one in production, or designing architecture)?
2. Primary goal (build a mental model, decide on a stack, or debug an existing system)?
3. Any hard constraints (team size, traffic scale, latency or reliability bar)?

**User reply**

> Practitioner—I've shipped cron/polling jobs before. I'm deciding whether a 3-person team should migrate a ~50k events/day billing-adjacent workflow. Reliability and low maintenance matter more than sub-second latency.

**Turn 2 — Clear report aligned with `v0.4.0`**

### Bottom line

Keep polling with a database-backed job table for now. Within this traffic scale and team size, a separate message broker solves problems you do not yet have while adding failure modes you would have to maintain.

### Where the real cost hides

A DB-backed polling table keeps state change and job creation inside one transaction, so "did we record the payment and queue the follow-up?" stays consistent automatically. A separate broker splits that work across two systems, introducing dual-write gaps, outbox patterns, consumer lag, and dead-letter replay.

At 50k events/day (~0.6 events/sec average, perhaps 5–10/sec burst), a properly indexed relational table (`status`, `next_run_at`, `FOR UPDATE SKIP LOCKED`) handles the load comfortably. Because the workflow is billing-adjacent, transactional consistency and easy SQL inspection matter more than broker throughput. *(Without inspecting your real burst peak, DB engine, and payload size, treat those numbers as design-level estimates.)*

| Dimension | DB-backed polling table | Separate message broker |
|---|---|---|
| State consistency | Single DB transaction | Two systems; needs outbox/retries |
| Burst & fan-out ceiling | Solid for tens of jobs/sec | Built for high bursts and many consumers |
| Maintenance for 3 engineers | Low; standard SQL inspection | Higher; queue ops, lag alerts, replay tooling |
| Typical break-even trigger | Default starting point | Multi-team consumers, heavy bursts, or sub-second SLA |

### Best case for switching and main failure risks

The strongest argument for a broker is multi-consumer fan-out or spiky bursts that pin DB connections during polling sweeps. On the flip side, the most common way a migration backfires is assuming a broker removes bugs—without idempotent handlers and dead-letter visibility, billing jobs still duplicate or silently fail, just across two systems instead of one.

### Avoid keeping two separate ledgers

Whenever two systems have to agree on the same facts, the real trouble is rarely normal speed—it is fixing the mess when one side updates and the other fails. That same pattern explains why small teams keep state and jobs in one database, why small shops avoid tracking inventory and sales in two disconnected spreadsheets, and why work gets dropped most often at handoffs between departments.

### Quick self-check before migrating

Revisit a message broker once any two of these hold in production logs:
- Job-table polling pushes sustained DB CPU or lock contention into alert territory.
- More than 2–3 independent teams need to subscribe to the same events.
- End-to-end latency under one second becomes a hard product requirement.
- Burst traffic routinely exceeds what indexed polling drains inside your SLA window.

### Next steps

- **Low-risk moves now:** Add a `(status, next_run_at)` index, enforce idempotency keys on handlers, alert on oldest pending job age, and log peak events/minute for 30 days.
- **Hold off for now:** Wait to introduce a broker until those 30-day peak numbers show a real bottleneck; staying on polling costs almost nothing today except keeping handler interfaces clean for a later swap.

*Further directions if useful: estimate polling load from your actual peak burst and payload size, or sketch a minimal outbox design in case you later need a broker.*

## 2. Claim and metric verification

> Two summaries say our event attendance doubled when we dropped advance reservations. Both cite one gate report showing counts rose from 100 to 200. A separate ticket log with repeat scans removed shows 80 unique visitors before and 100 after; a guest concert also ran the second day. Should we drop reservations next time?

### Verdict

Do not treat "attendance doubled" as established, and avoid making no-reservation a permanent rule until you separate out the guest-concert effect.

### What the numbers actually show

Both summaries trace back to a single gate report, so they count as **one source**, not independent confirmation. Worse, that gate counter simplifies reality by counting *entries* (including repeat scans) rather than unique visitors—deduplicated ticket logs show unique attendance rose **25%** (80 to 100), not 100%.

### Confounders and missing checks

Because the guest concert ran on the same day, the data cannot isolate how much of the extra 20 visitors came from dropping reservations. Also, a daily total cannot confirm whether simultaneous crowd size stayed within venue limits.

### Next step

Run one comparable event *without* special programming, tracking both deduplicated entries and peak interval occupancy. Generalize only if attendance and crowd safety both hold up.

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
