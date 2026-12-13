# 19. Challenge and review: KQL investigation foundations

[Course index](../../../../README.md)

## Learning objective

Revise a timeline query so an empty result or late event is handled and explained correctly.

## Materials

- [Synthetic authentication and endpoint timelines](resources/01-Synthetic-authentication-and-endpoint-timelines.txt) — Two self-contained KQL queries with traceable fixture events. Run each separately; change only the specified bound for each challenge.
- [Empty-result and late-event review note](resources/02-Empty-result-and-late-event-review-note.txt) — Preserve each changed input, expected and observed source IDs, and the reason for the revision.

## Check your understanding

Your query outputs remain interpretable when data is absent or late.

## Next lesson

Next, turn an observed behavior into a detection hypothesis.

## Reviewed offline exercise and solution

Use the [fixture-review setup, L19 answer key and corrections](../../../../practice/fixture-review/README.md). From the repository root run `python3 -B practice/fixture-review/review.py` and `python3 -B tests/test_fixture_review.py`. These read static fictional data; they do not run the archived portal commands or execute KQL. Record product-dependent checks as NOT RUN.
