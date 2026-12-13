# 13. Challenge and review: Data onboarding and quality

[Course index](../../../../README.md)

## Learning objective

Identify and correct or document a changed-input discrepancy in dataset counts or timestamps.

## Materials

- [changed-input-reconciliation.kql](resources/01-changed-input-reconciliation.kql.txt) — Self-contained controlled fixture and runnable query endings for checking counts, identifiers, timestamps, safe adjustments, and the remaining gap.
- [changed-input-exceptions.txt](resources/02-changed-input-exceptions.txt) — A filled reconciliation record that preserves both supported adjustments and the unresolved missing event.

## Check your understanding

Expected counts and times reconcile, with exceptions visible.

## Next lesson

Next, select useful events with KQL while keeping their context.

## Reviewed offline exercise and solution

Use the [fixture-review setup, L13 answer key and corrections](../../../../practice/fixture-review/README.md). From the repository root run `python3 -B practice/fixture-review/review.py` and `python3 -B tests/test_fixture_review.py`. These read static fictional data; they do not run the archived portal commands or execute KQL. Record product-dependent checks as NOT RUN.
