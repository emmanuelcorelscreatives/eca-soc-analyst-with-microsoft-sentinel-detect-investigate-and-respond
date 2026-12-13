# 48. Guided build: Capstone SOC cases

[Course index](../../../../README.md)

## Learning objective

Assemble an internally consistent final package of detection logic, case reports and response documentation.

## Materials

- [Synthetic capstone package files](practice/corrected-package-files.txt) — Complete file contents for the demonstrated local package. Save each FILE block at the named relative path inside a folder named soc-capstone; save the separate verifier resource at its stated path.
- [Local package verifier](practice/soc-capstone/verify_pack.py) — Save as verify_pack.py in the soc-capstone folder. Computes fixture candidates from original CSV files, checks report references and the paired settings, and intentionally fails before the documented correction.
- [Product grounding for package review](resources/03-Product-grounding-for-package-review.txt) — Background for the product-specific review points; not part of the spoken lesson or the synthetic evidence.

## Check your understanding

The final package connects the workflow, evidence and decisions.

## Next lesson

Next, test whether a reviewer can reproduce it and understand its limits.

## Run the offline challenge

Copy the entire [starter package](practice/soc-capstone/START-HERE.md) directory to scratch. In that copy run `python3 verify_pack.py`. Expect exit 1: candidate and retained cases are both `C-01, C-02`, while the expected retained set is only `C-01`. Save this first output. Leave CSVs and reports intact. Change only `maintenance_exclusion` in `detection/settings.json` and `ApplyMaintenanceException` in `detection/test.kql` from `false` to `true`. Run the same command twice without edits between runs. Expect exit 0 each time, candidates `C-01, C-02`, retained `C-01`. See the [worked package](solutions/soc-capstone/START-HERE.md) after trying it. Fill the handover from your output; the verifier runs the local fixture model, not the KQL or an analytics rule.

## Package assembly and verification contract

Save every `FILE:` block from the package handout at its named relative path in one scratch folder, and save the separate verifier as `verify_pack.py` in that folder. Do not include handout headings, `FILE:` markers or the trailing plan-date note inside saved files. The handout and starter directory describe the same starter; the solution directory remains separate. Both starter exception switches stay `false` until the documented correction. The verifier reads local CSV, report and query text and checks their agreement; it does not execute KQL, create a Sentinel rule or validate a hosted configuration. Hosted query execution and any product-specific acceptance evidence remain separate.
