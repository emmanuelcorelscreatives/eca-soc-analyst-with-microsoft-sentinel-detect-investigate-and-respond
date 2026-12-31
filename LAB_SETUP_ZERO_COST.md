# Zero-Cost Lab Setup Guide ($0 Out of Pocket)

This course is engineered so every learner can complete all 93 lessons for **$0 out of pocket** using official free trials, synthetic data, and strict cost guardrails.

> **Do NOT start any Azure or Microsoft 365 trial during Lessons 1–4.** Complete Lessons 1–4 offline first so zero trial days are wasted on preparation.

---

## 1. Free Trial Stack (Start Together on Day 1 — Lesson 5)

| Service | Free Allowance | Duration | Key Guardrail |
|---|---|---|---|
| **Azure Free Account** | $200 credit + free-tier services | **30 days** (hard deadline) | Keep the Azure spending limit **ON**; never upgrade to Pay-As-You-Go |
| **Microsoft Sentinel Free Trial** | Up to 10 GB/day ingestion | 31 days | Single workspace only; never select a commitment tier |
| **Microsoft 365 E5 Free Trial** | 25 licenses (Defender XDR + Entra ID P2) | 1 month | Immediately turn **OFF recurring billing** in M365 Admin Center → Billing → Your products |
| **GitHub Copilot Free** | Free tier in VS Code | Ongoing | Use with the Sentinel MCP server in Stage 8 & Stage 10 |

**Critical rule:** Start the Azure subscription and Microsoft 365 E5 trial inside the **same Microsoft Entra tenant**, because Microsoft Sentinel onboarding to the Microsoft Defender portal requires a shared Entra tenant.

---

## 2. Recommended 30-Day Window Schedule

- **Before Day 1 (Offline):** Complete Lessons 1–4, clone this repository, open it in VS Code, and run the synthetic Python & KQL labs locally.
- **Days 1–4:** Lessons 5–15 (Tenant setup, Defender portal onboarding, Stage 2 KQL)
- **Days 5–9:** Lessons 16–28 (Data connectors, AMA, ASIM, Data tiers & Data Lake)
- **Days 10–13:** Lessons 29–41 (Summary rules, Detection engineering, Sigma, Content as Code)
- **Days 14–17:** Lessons 42–55 (Triage, Multi-stage incident investigation, Case management)
- **Days 18–19:** Lessons 56–61 (Threat intelligence & UEBA)
- **Days 20–23:** Lessons 62–73 (PEAK/TaHiTI hunting, Sentinel graph, Notebooks, MCP server)
- **Days 24–25:** Lessons 74–80 (Automation rules & Logic Apps playbooks)
- **Days 26–27:** Lessons 81–88 (SOC metrics, GitHub Copilot + MCP, Multi-workspace & cost scale)
- **Days 28–29:** Lessons 89–93 (5-part end-to-end SOC capstone)
- **Day 30:** Export your KQL packs, rules, and notebooks, then delete the lab resource group.

---

## 3. Mandatory Cost Guardrails

1. **Azure Spending Limit ON:** Never remove the spending limit on the free-trial subscription, and never deploy third-party Marketplace offers that bill outside Azure credits.
2. **$20 Monthly Budget + Forecast Alert:** Create on Day 1 in Azure Cost Management with email alerts at 25% ($5), 50% ($10), 75% ($15), and 100% ($20). Remember budgets notify only (they do not stop resources) and cost reporting lags 8–24 hours.
3. **1 GB Daily Ingestion Cap:** Set on the Log Analytics workspace (applies to Analytics and Basic tables).
4. **Deallocate Lab VMs:** Stop (deallocate) the small Windows and Linux AMA lab VMs immediately after each lab session so compute credits are never burned overnight.
5. **Synthetic Data Only:** Use only synthetic users, RFC 5737 test IPs (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`), and made-up hostnames from Northstar Meridian Logistics (`northstarmeridian.example`).
