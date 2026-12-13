# Bounded synthetic response record
R01 in evidence/03-response.csv: approval denied for adding a tag to synthetic case C-01; result is no action. R02: simulated approval for the same lab-only tag; result recorded as simulated lab tag added. Neither row identifies or changes a live Sentinel incident.
Decision boundary: an approval applies only to the specified synthetic lab case and proposed tag. A denial ends the attempt. Record any new attempt separately; do not silently repeat an action. For a lab-tag reversal, follow RECOVERY.md. Do not reuse these simulated approvals for a live target.
