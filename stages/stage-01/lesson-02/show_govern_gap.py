#!/usr/bin/env python3
"""Lesson 2 Lab: failure-first check. Remove the Govern task (SOC-01) and show
that the CSF 2.0 coverage audit reports the missing Govern function."""
from incident_lifecycle_map import audit_lifecycle_coverage, load_tasks

tasks = load_tasks()
without_govern = [t for t in tasks if t["task_id"] != "SOC-01"]
report = audit_lifecycle_coverage(without_govern)

print("=== Govern Gap Check — SOC-01 removed ===")
print(f"Tasks audited:      {report['total_tasks']} (of {len(tasks)})")
print(f"csf2_complete:      {report['csf2_complete']}")
print(f"missing_functions:  {report['missing_functions']}")
