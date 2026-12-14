---
title: Vulnerability management as a service
pillar: validate
order: 3
practices: security
vendors:
service: Vulnerability management as a service
---

Run vulnerability management as a programme: severity SLAs on the Essential Eight clock, named owners, expiring exceptions, and metrics executives act on.

## Own it

::: checklist
- **Write the vulnerability management process and procedures.** Identify, prioritise, mitigate or remediate, then verify (ISM-2172, December 2026).
- **Give every system an owner who fixes its findings.** Each system has a designated owner (ISM-1071) who monitors its security and manages its risks (ISM-1526).
- **Rank on more than CVSS.** Active exploitation, working exploits, vendor severity, preconditions, asset criticality and exposure, existing controls, attack paths and deadlines (ISM-2173, ISM-2174). Exploited flaws: [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog).
:::

## Cadence and triggers

::: checklist
- **SLA: online services and internet-facing servers and network devices: 48 hours if critical or a working exploit exists, otherwise two weeks.** ML1 and up. (E8: patch applications; patch operating systems)
- **SLA: office suites, browsers and extensions, email clients, PDF software and security products: two weeks.** ML1 and up; ML3: 48 hours if critical or a working exploit exists. (E8: patch applications)
- **SLA: workstations, internal servers and network devices, and other applications: one month.** Operating systems ML1 and up, other applications ML2 and up. ML3: 48 hours if critical or a working exploit exists, for these operating systems, drivers and firmware. (E8: patch operating systems; patch applications)
- **Exploited against you: mitigate within one hour, fix within 24 hours, and look for compromise.** ISM-2183, ISM-2184 (December 2026). Response: [MDR and managed SOC](validate-mdr.html).
- **Working exploit: internet-facing or high-risk apps, mitigate in 4 hours and fix in 24; other assets, mitigate in 24 hours and fix in 48.** Internet-facing here means online services and internet-facing servers and network devices. ISM-2185, ISM-2186 (December 2026). Where several timeframes apply, use the shortest (ISM-2176).
- **No known exploit: critical internet-facing or high-risk apps, mitigate in 4 hours and fix in 48; critical elsewhere, fix in 7 days; non-critical, 7 days internet-facing and two weeks elsewhere.** ISM-2187 to ISM-2190 (December 2026).
- **Start the clock when you knew, or should have known.** Events count from awareness (ISM-2178); fix timeframes from when a fix is available (ISM-2180). The Essential Eight counts from release.
:::

## Do it

::: checklist
- **Record every exception with an owner, compensating control, approver and expiry date.** ASD: minimise exceptions and their scope, document and approve them, review them regularly. Set and record a maximum term.
- **Apply an ongoing mitigation when no fix exists.** Within the fix timeframe (ISM-2193); re-verify it periodically (ISM-2196); keep the finding open until a permanent fix is verified (ISM-2200).
- **Let security fixes through change freezes.** ISM: patch processes provide for emergency changes during freezes; a rollback that reintroduces a flaw doesn't extend the deadline.
- **Give a bundled patch the earliest deadline of the flaws it fixes.** Less urgent fixes in the bundle don't extend it (ISM).
- **Count a fix only when a rescan proves it.** Verified inside the timeframe (ISM-2195, ISM-2198). How: [Exposure validation](validate-exposure-tenable.html).
:::

## Prove it

::: checklist
- **Measure SLA compliance and time to remediate by severity, asset class and owner.** Share of findings inside SLA, e.g. SLA efficiency in Exposure View (Tenable Exposure Management). Report overdue findings by owner.
- **Measure the exploited-flaw exposure window.** Time from KEV listing or awareness to verified mitigation, per asset; target the timeframes above.
- **Report expiring and expired exceptions.** ASD: review exceptions and their compensating controls regularly.
- **Brief the board or executive committee regularly.** SLA compliance, exploited-flaw exposure, overdue exceptions and trend. Boards seek regular reporting (ISM-2000); the CISO sets metrics (ISM-0724) and reports to the board (ISM-0718) and the audit, risk and compliance committee (ISM-1918). Set and record a cadence.
- **Review the programme after each missed SLA on an exploited flaw.** The CISO regularly reviews and updates the security program (ISM-1617).
:::

## Product checklists

- [Rapid Exposure Assessment](prioritise-rapid-exposure.html) — Same-day triage of new exploited flaws
- [Essential Eight gap analysis](prioritise-e8-gap.html) — Maturity assessment and an owned, dated gap register
- [Patch and config automation](patch-automation.html) — Exceptions, dashboards and time-to-patch reporting
- [End-of-life hardware and software review](discover-end-of-life.html) — Unsupported products that can't meet any SLA
- [Exposure validation](validate-exposure-tenable.html) — Rescans that prove each fix landed
- [Microsoft Defender XDR portal and RBAC](microsoft-defender-xdr.html#validate) — Secure Score actions with owners

::: sources
**Sources:** [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD ISM: Guidelines for system management (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [ASD ISM: Guidelines for cyber security roles (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-cyber-security-roles) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [Tenable: Exposure View](https://docs.tenable.com/exposure-management/Content/exposure-view/exposure-view.htm)
:::
