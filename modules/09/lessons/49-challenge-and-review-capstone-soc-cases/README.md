# 49. Challenge and review: Capstone SOC cases

[Course index](../../../../README.md)

## Learning objective

Resolve or document a reproducibility failure in the final submission.

## Materials

- [Controlled reviewer replay](resources/01-Controlled-reviewer-replay.txt) — Create a synthetic evidence slice with one broken manifest reference, inspect it, repair the reference if supported, and rerun the same check.
- [Final reviewer decision record](resources/02-Final-reviewer-decision-record.txt) — Capture the actual failure, justified correction or remaining limit, rubric assessment, and handover decision.

## Check your understanding

A reviewer can follow the evidence, repeat essential checks and see what remains unknown.

## Next lesson

Next, submit your independent final project and hand it over with its operating and recovery guidance.

## Offline reviewer replay (Python alternative)

Copy the entire [practice folder](practice/) to scratch. Run `python3 verify.py` there; save the initial exit 1 / `Missing: exports/auth-events.csv`. Then run `python3 verify.py --inspect-candidate`. Expected: exit 0 and three ordered IDs (`AUTH-101`, `AUTH-102`, `AUTH-103`) whose saved bytes match the existing digest. For this trusted bundled candidate only, preserve the original manifest and edit just its `file` field to `evidence/auth-events.csv` in the scratch working copy. Rerun `python3 verify.py` twice. Expect the same exit 0 both times. If candidate identity fails, stop and record the block; do not edit telemetry or rewrite the digest. The exercise only establishes a local reference repair, not independently authenticated evidence, full rubric completion, or Sentinel operation. Use the original decision worksheet to capture your observations and limits.
