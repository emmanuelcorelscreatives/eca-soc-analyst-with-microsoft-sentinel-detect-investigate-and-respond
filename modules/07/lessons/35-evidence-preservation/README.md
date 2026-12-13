# 35. Evidence preservation

[Course index](../../../../README.md)

## Learning objective

Prepare a minimal hunt evidence export with source, query and handling provenance.

## Materials

- [HUNT-035-selection.kql](resources/01-HUNT-035-selection.kql.txt) — Ready-to-run synthetic selection query. The inline fixture and supported query operators provide a repeatable extraction exercise. ([learn.microsoft.com](https://learn.microsoft.com/en-us/azure/data-explorer/kusto/query/datatableoperator?pivots=azuredataexplorer&utm_source=openai))
- [HUNT-035-manifest.txt](resources/02-HUNT-035-manifest.txt) — Fill-in evidence manifest for the demonstrated CSV export. Log Analytics provides the CSV export choice; the manifest distinguishes the inline fixture from the workspace where its query ran. ([learn.microsoft.com](https://learn.microsoft.com/en-za/azure/azure-monitor/logs/log-analytics-tutorial?utm_source=openai))
- [Evidence-package read-back](resources/03-Evidence-package-read-back.txt) — Short final check before a restricted handoff; workspace access and access to an exported copy are separate handling decisions. ([learn.microsoft.com](https://learn.microsoft.com/en-us/azure/sentinel/resource-context-rbac?utm_source=openai))

## Check your understanding

The selected evidence can be reviewed without losing provenance.

## Next lesson

Next, run the complete hunt with its benign lookalike.

## Reviewed offline exercise and solution

Use the [fixture-review setup, L35 answer key and corrections](../../../../practice/fixture-review/README.md). From the repository root run `python3 -B practice/fixture-review/review.py` and `python3 -B tests/test_fixture_review.py`. These read static fictional data; they do not run the archived portal commands or execute KQL. Record product-dependent checks as NOT RUN.
