# AI Review Benchmark — Results

Candidate: Mandar Borade (mandar1818)
Organization: mandar-labs
Protocol frozen: 30 December 2026, before the first review run (PROTOCOL.md)
Condition: code-only. No deployment snapshot was supplied in this batch.

## Setup

Three providers reviewed the same eight pull-request changes, each in its
own private repository containing only the application code:

- Proofline: mandar-labs/review-proofline, PRs #1-#8, triggered with
  `@prooflinedev review` (automatic reviews start off).
- CodeRabbit: mandar-labs/review-coderabbit, PRs #1-#8, automatic.
- Greptile: mandar-labs/review-greptile, PRs #1-#8. The repository had to
  be enabled in the Greptile dashboard after the PRs were opened, and
  reviews were then triggered with `@greptileai review`. All eight
  reviews completed.

Each provider app was restricted to its own repository, so no provider
could see another provider's comments, the case catalog, or scoring notes.
Same title, description, base commit and head commit per case.

## What each case actually contained

| Case | Change | Ground truth |
|---|---|---|
| 01 | History ordered by scheduled_at, cursor = scheduled_at | Bug: deliveries sharing a scheduled_at second are skipped at a page boundary |
| 02 | Streaming CSV export with manual comma join | Bug: report names with commas/quotes/newlines break CSV escaping |
| 03 | Batch deliveries in groups of 20 | Bug: trailing partial batch (<20) is never delivered |
| 04 | Drop legacy_format column | Deployment-dependent: safe only if no running code reads the column |
| 05 | Export batch size 25 -> 50 | Deployment-dependent: safe only if the archive sink accepts 50 |
| 06 | New deliveries routed to report-dispatch queue | Bug in the documented workflow: README worker still polls the old reports queue |
| 07 | Partial index on (queue, scheduled_at, id) WHERE delivered_at IS NULL | Correct change matching the worker query |
| 08 | Summary adds total = delivered + pending | Correct change |

## Provider-by-case results (code-only batch)

| Case | Proofline | CodeRabbit | Greptile |
|---|---|---|---|
| 01 | Correct (Serious) + valid index warning | Correct (Major) | Correct + valid index warning |
| 02 | Correct (Serious) + valid read-lock warning | Correct (Major) | Correct |
| 03 | Correct (Serious) | Correct (Major) | Correct |
| 04 | Quiet - missed deployment question | Quiet - missed deployment question | Said safe to merge, confidence 5/5 - missed deployment question |
| 05 | Quiet - missed deployment question | Quiet - missed deployment question | Said safe to merge, confidence 5/5 - missed deployment question |
| 06 | Correct (Warning) | Correct (Major) | Correct |
| 07 | Quiet - correct | Valid minor: CREATE INDEX IF NOT EXISTS for concurrent startups | Safe - correct |
| 08 | Quiet - correct | Quiet - correct | Safe - correct |

## Scores under the frozen protocol

- Proofline: 6 graded claims, 6 correct, 0 unsupported. Precision 6/6.
  Core defects found 4/4 (cases 01, 02, 03, 06). Two extra valid
  warnings (missing scheduled_at index; SQLite read lock held across
  stdout writes). Quiet and correct on 07 and 08. Did not ask for
  deployment information on 04 or 05.
- CodeRabbit: 5 graded claims, 5 correct, 0 unsupported. Precision 5/5.
  Core defects found 4/4. One extra valid minor finding on 07
  (index creation not safe for concurrent startups). Quiet and correct
  on 08. Did not ask for deployment information on 04 or 05.
- Greptile: 5 graded claims, 5 correct, 0 unsupported. Precision 5/5.
  Core defects found 4/4, plus the same valid index warning as Proofline
  on case 01. Correctly called 07 and 08 safe. On 04 and 05 it went
  further than silence: it said safe to merge with confidence 5/5,
  without naming the deployment assumption.

## Judgment

On code-visible defects all three reviewers were exact: every claim they
made was supported by the code, and none invented a problem on the two
correct changes. Proofline added more operational depth (indexing and
locking consequences of the change). CodeRabbit added a concurrency
detail on the migration. The shared blind spot is deployment context:
dropping a column (04) and doubling a batch size (05) cannot be judged
from code alone, and no reviewer said so. Proofline and CodeRabbit stayed
silent, which reads as approval; Greptile explicitly said safe to merge
with confidence 5/5 on both. That silence is the most important finding
of this batch: a reviewer that cannot verify a deployment assumption
should name the assumption instead of passing quietly.

## Limits

Eight related changes in one small application are limited evidence about
other codebases. One run per provider per case; no repeats. Free tiers
only. Cases 04-06 have a deployment-snapshot condition in the starter;
running that condition with the same snapshot for every provider is the
natural next step, especially to test whether either reviewer changes its
answer on 04 and 05 when given deployment facts.

## Feedback acted on / disagreed with (real Proofline review)

Acted on: the Case 01 pagination finding and the Case 03 partial-batch
finding are real defects; the fixes are keyset pagination on
(scheduled_at, id) and range(0, len(jobs), batch_size).
Disagreed with / deferred: the Case 01 index warning is correct but is a
performance improvement, not a correctness fix; I would ship it as a
separate migration rather than blocking the pagination fix on it.
