# 18. Guided build: KQL investigation foundations

[Course index](../../../../README.md)

## Learning objective

Produce reproducible authentication and endpoint timeline queries linked to original events.

## Materials

- [Authentication timeline](resources/01-Authentication-timeline.txt) — A self-contained, copyable Kusto query using an inline fixture, fixed inputs, projected source references, and stable ordering. ([learn.microsoft.com](https://learn.microsoft.com/en-us/azure/data-explorer/kusto/query/datatableoperator?utm_source=openai))
- [Endpoint timeline](resources/02-Endpoint-timeline.txt) — A second self-contained query for the same event window, with a separate host scope and an observation cutoff that can be checked by changing one value. ([learn.microsoft.com](https://learn.microsoft.com/en-us/kusto/query/syntax-conventions?view=microsoft-fabric&utm_source=openai))
- [Timeline reproduction record](resources/03-Timeline-reproduction-record.txt) — A compact record of inputs, results, and source-row lookups to keep beside the two complete queries. The observation cutoff is distinct from event time. ([learn.microsoft.com](https://learn.microsoft.com/en-us/kusto/query/ingestion-time-function?view=azure-data-explorer&utm_source=openai))

## Check your understanding

Both case timelines can be reproduced and traced to source rows.

## Next lesson

Next, test those timelines against empty or late data.

## Reviewed offline exercise and solution

Use the [fixture-review setup, L18 answer key and corrections](../../../../practice/fixture-review/README.md). From the repository root run `python3 -B practice/fixture-review/review.py` and `python3 -B tests/test_fixture_review.py`. These read static fictional data; they do not run the archived portal commands or execute KQL. Record product-dependent checks as NOT RUN.
