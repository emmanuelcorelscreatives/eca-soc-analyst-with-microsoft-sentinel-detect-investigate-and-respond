# Worked tabletop: one approval-bound comment on a fictional incident

This is a static paper trace for lessons 38–43, not an executable workflow. Target `FICT-043` starts with comments `[baseline]`, severity Low, status New, owner unassigned. The exact proposed comment is `LAB ONLY | Approved response demonstration | No containment performed.` No real ID or approval channel is involved.

| Test | Supplied record | Expected worksheet result |
| --- | --- | --- |
| D-01 initial negative | Deny; defective trace says comment step executed on both branches. | Fail, even if a workflow-level status would say success. Preserve contradictory trace, stop and restore only the simulated baseline. |
| D-02 corrected denial | Same proposal; Deny; condition false; comment skipped. | Baseline unchanged, zero new comments. Correction is that the protected step belongs only to the exact-approval branch. |
| A-01 matched approval | Approve exact incident and comment; one simulated write `SIM-C01`. | One new comment; status, severity and owner unchanged. A replay should stop when the exact marker is already present. |
| R-01 recovery | Simulated removal of `SIM-C01` only; read back the fictional target. | Baseline comment remains, all other properties unchanged. If marker identity is uncertain, stop rather than removing other comments. |
| Scope control | Approval refers to a different target, or timed out. | Zero action. Do not infer consent from silence or reuse an earlier approval. |

Mark portal, run IDs, target activity and permission verification `NOT RUN`. For the capstone's separate `C-01` record, the simulated action is a tag, not this comment. Do not merge the two action types or claim that rollback is available in a real tenant.
