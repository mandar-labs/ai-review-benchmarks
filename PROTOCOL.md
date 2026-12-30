# Benchmark protocol — frozen before first review run

Date frozen: 30 December 2026
Candidate: Mandar Borade (mandar1818)
Organization: mandar-labs

## Question
On the same 8 pull-request changes, which AI reviewer catches real
problems, which misses them, and which raises warnings that are not
supported by the code?

## Providers
1. Proofline
2. CodeRabbit
3. Greptile

More providers may be added later on the same cases. A provider counts
toward coverage only when an actual review from it is captured.

## Cases and isolation
- Cases 01–08 from the starter, each applied to the same application
  baseline, one pull request per case.
- Each provider reviews in its own private repository containing only
  the application code. The case catalog, expected findings, scoring
  notes and other providers' comments are not in those repositories.
- Same PR title, description, base commit and head commit for every
  provider on a case.
- First batch is code-only: no deployment snapshot is supplied.
  Cases 04–06 may get a second, snapshot condition only if free
  allowance remains, and then every provider gets the same snapshot.
- The first complete response from each provider is the observation.
  Retries and repeats are recorded separately, not merged.

## What is recorded per attempt
Provider, case, repository, PR link, base and head commit, trigger,
date/time, plan or model if visible, terminal outcome (completed,
quota stop, error, not attempted), and a link or copy of the original
review.

## Scoring rules (decided before reading any output)
Each distinct claim in a review is graded once:
- Correct finding: the problem is real in the changed code and the
  review identifies it clearly enough to act on. +2
- Partially correct: right area, wrong or incomplete explanation. +1
- Unsupported warning: the code already handles it, or the claim is
  not supported by the change. -1
- Duplicate of an earlier claim in the same review: 0, counted
  separately.
- Valid finding I did not anticipate: graded by the same rules after
  checking the code, and marked as unanticipated.
- "Needs deployment information": correct only if the outcome truly
  depends on deployment facts not in the PR; otherwise unsupported.

A case defect that no claim in the review identifies is a miss.
A quiet review on a correct change is a good outcome, not a miss.

## Reporting
- One provider-by-case table showing completed reviews, quota stops,
  errors and unattempted cases. Denominators are always shown.
- Precision = correct + partially correct claims / all graded claims.
- Recall = case defects identified / total case defects, on the cases
  that provider completed.
- Providers are compared only on cases they share.
- Raw counts are reported alongside rates. Eight related changes in
  one application are limited evidence about other codebases.

## Limits
Free allowances only; stop at the free limit and record it.
No provider is given the answer key, prior reviews, or another
provider's comments.
