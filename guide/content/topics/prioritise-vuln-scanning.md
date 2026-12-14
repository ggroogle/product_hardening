---
title: Vulnerability scanning and pen testing
pillar: prioritise
order: 2
practices: security
vendors:
service: Vulnerability scanning and pen testing
---

Scan the whole estate for missing patches at the Essential Eight frequencies, rank findings by real-world risk, and test your defences the way an attacker would.

## Own it

::: checklist
- **Write a continuous monitoring plan and vulnerability management procedures.** Find vulnerabilities, analyse their impact, and mitigate based on risk, effectiveness and cost (ISM-1163, ISM-2172).
- **Use testers who are independent of the system they assess.** Internal staff or a third party, but not the team that runs the system.
- **Have each system owner keep a plan of action and milestones.** Every finding gets an owner and a due date (ISM-1564).
:::

## Cadence and triggers

::: checklist
- **Run automated asset discovery at least fortnightly; daily to meet the ISM.** It sets the scan target list (ISM-1807). (E8: patch applications, patch operating systems, ML1)
- **Scan daily: online services, and operating systems of internet-facing servers and network devices.** The ISM adds high-risk applications (ISM-2202). (E8: patch applications, patch operating systems, ML1)
- **Scan weekly: office suites, web browsers and extensions, email clients, PDF software, security products.** (E8: patch applications, ML1)
- **Scan fortnightly: other applications, workstations, and internal servers and network devices.** Operating systems from ML1; other applications from ML2; drivers and firmware at ML3. The ISM sets weekly for all these assets (ISM-2203). (E8: patch applications, patch operating systems)
- **Keep the scanner's vulnerability database current.** ISM-1808; ASD's assessment guide: ideally updated within 24 hours of each scan.
- **Run vulnerability assessments and penetration tests before deployment, before significant changes, and at least every six months.** ISM-2118, ISM-2209 (December 2026).
:::

## Do it

::: checklist
- **Scan from inside and outside the network.** ISM-2201. This shows what an attacker on the internet sees, as well as what is missing internally.
- **Scan network devices with credentials (Microsoft Defender for Endpoint).** **System** > **Settings** > **Device discovery** > **Authenticated scans**: SNMP read-only, every four hours by default. Windows authenticated scan deprecated since 18 December 2025.
- **Check the scan list against your inventory.** Every known online service and application should be in scope. Treat unknown assets as suspicious until confirmed.
- **Rank findings: KEV first, then EPSS, then CVSS in context.** A recent KEV entry is high priority whatever its EPSS score. EPSS is the daily-updated probability of exploitation in the next 30 days. Enrich CVSS Base scores with Threat and Environmental metrics (CVSS-BTE). SSVC sets the pace: Act as soon as possible, Attend sooner than standard timelines, Track within them.
- **Check mitigations the scanner can't see.** A scanner may miss vendor mitigations made as configuration changes; confirm them in the configuration.
- **Scope each pen test around a goal, such as compromising critical systems or data.** Include internet-facing services, cloud tenants and identity systems.
- **Test Microsoft cloud services only in your own tenant.** Microsoft Security Testing Rules of Engagement: no denial-of-service testing, no testing other tenants. Report Microsoft flaws to MSRC.
:::

## Prove it

::: checklist
- **Report scan coverage against the inventory for each scan frequency.** Keep scan logs with date, time and scope. Assessors ask for them.
- **Close findings only after a clean rescan.** A change ticket isn't proof.
- **Get a security assessment report from every test.** Scope, strengths and weaknesses, risks, control effectiveness and recommended fixes (ISM-1563). Retest fixed findings.
- **Track overdue findings against the Essential Eight timeframes.** 48 hours, two weeks or one month, depending on asset class and severity; shorter under the ISM ([timeframes](framework.html#e8)). (E8: patch applications, patch operating systems)
:::

## Product checklists

- [Microsoft Defender for Endpoint](microsoft-defender-endpoint.html#prioritise) — Exploited weaknesses first, then internet-facing devices
- [Azure subscriptions](microsoft-azure.html#prioritise) — Defender for Cloud recommendations by risk level
- [Microsoft Entra ID](microsoft-entra-id.html#prioritise) — Entra recommendations and identity attack paths
- [Rapid Exposure Assessment](prioritise-rapid-exposure.html) — Same-day triage of exploited flaws
- [Essential Eight gap analysis](prioritise-e8-gap.html) — Use scan evidence in maturity assessments

::: sources
**Sources:** [ASD: Information security manual, Guidelines for security assurance (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-security-assurance) · [ASD: Information security manual, Guidelines for system management (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [ASD: Information security manual, Guidelines for cyber security documentation (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-cyber-security-documentation) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/publication/essential-eight-maturity-model) · [ASD: Essential Eight assessment process guide](https://www.cyber.gov.au/publication/essential-eight-assessment-process-guide) · [CISA: Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [CISA: Stakeholder-Specific Vulnerability Categorization (SSVC)](https://www.cisa.gov/stakeholder-specific-vulnerability-categorization-ssvc) · [FIRST: Exploit Prediction Scoring System (EPSS)](https://www.first.org/epss/) · [FIRST: Using EPSS](https://www.first.org/epss/using-epss) · [FIRST: CVSS v4.0 Specification Document](https://www.first.org/cvss/v4-0/specification-document) · [Set up authenticated network scans in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/network-devices) · [Microsoft Security Testing Rules of Engagement](https://www.microsoft.com/en-us/msrc/pentest-rules-of-engagement)
:::
