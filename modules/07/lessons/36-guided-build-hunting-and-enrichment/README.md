# 36. Guided build: Hunting and enrichment

[Course index](../../../../README.md)

## Learning objective

Complete a bounded hunt that tests the concerning pattern against a realistic benign lookalike.

## Materials

- [Bounded hunt fixture and record](resources/01-Bounded-hunt-fixture-and-record.txt) — Runnable synthetic Kusto fixture, candidate check, and filled hunt record. The portal route, inline tables, aggregation, joins, and result handling follow Microsoft documentation. ([learn.microsoft.com](https://learn.microsoft.com/en-us/azure/sentinel/microsoft-sentinel-defender-portal?utm_source=openai))

## Check your understanding

The hunt weighs both concerning and benign explanations.

## Next lesson

Next, challenge the hunt with changed or conflicting context.

## Reviewed offline exercise and solution

Use the [fixture-review setup, L36 answer key and corrections](../../../../practice/fixture-review/README.md). From the repository root run `python3 -B practice/fixture-review/review.py` and `python3 -B tests/test_fixture_review.py`. These read static fictional data; they do not run the archived portal commands or execute KQL. Record product-dependent checks as NOT RUN.
