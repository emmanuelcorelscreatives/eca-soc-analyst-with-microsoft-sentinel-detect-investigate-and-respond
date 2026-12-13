# 11. Quality checks

[Course index](../../../../README.md)

## Learning objective

Detect missing, duplicate and delayed fixture events against an expected inventory.

## Materials

- [quality-checks.kql](resources/01-quality-checks.kql.txt) — Complete in-memory KQL query for the fixture inventory, snapshot, count, and timing checks. Its table construction, outer comparison, conditional counts, null handling, and timestamp arithmetic use documented KQL behavior. ([learn.microsoft.com](https://learn.microsoft.com/en-us/azure/data-explorer/kusto/query/datatableoperator?utm_source=openai))
- [quality-record.txt](resources/02-quality-record.txt) — A completed record for the constructed example that preserves the gap and duplicate instead of altering the observed rows.

## Check your understanding

You have explicit tests for data completeness and timing.

## Next lesson

Next, load the controlled dataset and run those tests.

## Reviewed offline exercise and solution

Use the [fixture-review setup, L11 answer key and corrections](../../../../practice/fixture-review/README.md). From the repository root run `python3 -B practice/fixture-review/review.py` and `python3 -B tests/test_fixture_review.py`. These read static fictional data; they do not run the archived portal commands or execute KQL. Record product-dependent checks as NOT RUN.
