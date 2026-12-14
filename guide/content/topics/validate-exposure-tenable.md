---
title: Exposure validation
pillar: validate
order: 2
practices: security
vendors:
service: Exposure validation with Tenable
---

Scan continuously from inside and outside, rescan to prove each fix landed, audit configurations against your baseline and trend exposure. Works with any scanner.

## Own it

::: checklist
- **Name a scanning owner; keep testers independent.** Operators may run routine scans; vulnerability assessments and penetration tests need people independent of the system (ISM).
- **Scan everything in the asset inventory.** Feed discovered assets into scan scope; reconcile discovery results with asset registers (ISM-2171). Discovery: [Attack surface and asset discovery](discover-attack-surface.html).
- **Use a scanner with an up-to-date vulnerability database (Tenable One Vulnerability Management).** ISM-1808. (E8: patch applications; patch operating systems)
:::

## Cadence and triggers

::: checklist
- **Daily: online services, internet-facing servers and internet-facing network devices.** ML1 and up. The ISM (December 2026) adds high-risk applications (ISM-2202). (E8: patch applications; patch operating systems)
- **Weekly: office suites, browsers and extensions, email clients, PDF software and security products.** ML1 and up. The ISM (December 2026) scans every other asset weekly too (ISM-2203). (E8: patch applications)
- **Fortnightly: other applications, and operating systems of workstations, internal servers and internal network devices.** Operating systems ML1 and up, other applications ML2 and up; ML3 adds drivers and firmware. (E8: patch applications; patch operating systems)
- **Scan on demand when a new exploited flaw lands.** Targeted identification fast enough to meet the response timeframe (ISM-2204). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
- **Vulnerability assessment and penetration test before go-live, after significant change and at least every six months.** ISM-2118, ISM-2209 (December 2026).
:::

## Do it

::: checklist
- **Scan from inside and outside the network.** ISM-2201. Find internet-facing assets from DNS records, IP addresses and ASNs (Tenable One Attack Surface Management).
- **Use credentials or agents for local checks.** A local finding closes only after another successful authenticated scan (Tenable One Vulnerability Management). Agents cover laptops off the network, reporting over the internet without VPN (Tenable Agent).
- **Audit configurations against your baseline (compliance audits).** Add compliance checks to the scan; each needs specific credentials. CIS and DISA audit files, or upload a custom audit for your own baseline. Baseline: [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Map credible attack paths to critical servers, admin infrastructure and high-value data daily.** Automated; covers vulnerabilities, configurations, credentials, privileges, trust relationships and reachability (ISM-2205, ISM-2206).
- **Group findings by solution; raise one ticket per fix (Tenable Exposure Management).** `Inventory > Findings`, filter by VPR, pick a solution that fixes many findings, `Take Action` > `Create Jira Ticket` or `Create SNOW ticket`; due date from your SLA.
- **Rescan to prove each fix landed (remediation scan).** `Launch Remediation Scan` from the asset's Findings tab; checks only the affected plugins; confirm the state is Fixed. Verify inside the fix timeframe (ISM-2195, ISM-2198).
- **Reopen the ticket when the finding stays Active.** Note what remains, e.g. a service not restarted. ISM: verification confirms restarts and other steps were done.
:::

## Prove it

::: checklist
- **Close tickets on scan evidence, not on the fixer's word.** State Fixed after a rescan; Active means not fixed.
- **Treat Resurfaced findings as failed fixes.** Fixed earlier, detected again: find the cause, e.g. a rollback that reintroduced the flaw.
- **Report scan coverage and authentication success.** Assets scanned against the inventory; hosts where authentication failed can't close local findings.
- **Trend exposure and SLA efficiency (Tenable Exposure Management Exposure View; Tenable One Advanced or ratio-based Tenable One).** Cyber Exposure Score trend over 1, 3, 6 or 12 months; SLA efficiency = findings inside SLA ÷ findings inside and outside SLA, counting active findings and those fixed in time; only VPR-rated findings count. Set and record a reporting cadence.
:::

## Product checklists

- [Vulnerability management as a service](validate-vmaas.html) — SLAs, exceptions and metrics for what scans find
- [Vulnerability scanning and pen testing](prioritise-vuln-scanning.html) — Scan frequencies, risk ranking and penetration tests
- [Microsoft Defender for Endpoint](microsoft-defender-endpoint.html#validate) — Device discovery finds assets missing from scans
- [Microsoft Defender XDR portal and RBAC](microsoft-defender-xdr.html#validate) — Secure Score owners and critical asset tags
- [Microsoft Entra ID](microsoft-entra-id.html#validate) — SCuBA baseline assessment with ScubaGear
- [Cortex Cloud (formerly Prisma Cloud)](paloalto-cortex-cloud.html#validate) — Cloud compliance results, drift and ticket sync

::: sources
**Sources:** [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD ISM: Guidelines for security assurance (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-security-assurance) · [ASD ISM: Guidelines for system management (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Tenable: Vulnerability Mitigation](https://docs.tenable.com/vulnerability-management/Content/getting-started/VulnerabilityMitigation.htm) · [Tenable: Launch a Remediation Scan](https://docs.tenable.com/vulnerability-management/Content/Scans/launch-remediation-scan.htm) · [Tenable: Vulnerability States](https://docs.tenable.com/vulnerability-management/Content/Explore/Findings/VulnerabilityStates.htm) · [Tenable: Manage the Remediation Lifecycle](https://docs.tenable.com/exposure-management/Content/getting-started/manage-remediation-lifecycle.htm) · [Tenable: Compliance in scans](https://docs.tenable.com/vulnerability-management/Content/Scans/Compliance.htm) · [Tenable: Audit documentation](https://www.tenable.com/audits/documentation) · [Tenable: Agents](https://docs.tenable.com/vulnerability-management/Content/Settings/Sensors/Agents.htm) · [Tenable: Get Started with Tenable One Attack Surface Management](https://docs.tenable.com/attack-surface-management/Content/Topics/Welcome/GettingStarted.htm) · [Tenable: Exposure View](https://docs.tenable.com/exposure-management/Content/exposure-view/exposure-view.htm)
:::
