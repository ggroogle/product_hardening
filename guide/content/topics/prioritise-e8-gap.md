---
title: Essential Eight gap analysis
pillar: prioritise
order: 3
practices: security
vendors:
service: Essential Eight gap analysis
---

Measure where you stand against the Essential Eight using ASD's assessment process, then run a dated, owned plan to reach your target maturity level.

## Own it

::: checklist
- **Name an executive who sets the target level and accepts residual risk.** Exceptions need acceptance by an appropriate authority.
- **Make each system owner responsible for the plan of action and milestones.** Produced after every assessment (ISM-1564).
- **Use an assessor who is independent of the systems being assessed.** Internal staff or a third party, but not the people who run the system (ISM).
:::

## Cadence and triggers

::: checklist
- **Choose a target maturity level based on how attractive a target you are and what a breach would cost.** Consider your need for confidentiality of data and for availability and integrity of systems.
- **Reach the same level on all eight strategies before you move up.** Don't assess against ML2 until ML1 has been demonstrated, or ML3 before ML2.
- **Re-approve every exception at least once a year.** Exceptions shouldn't be approved for more than one year.
- **Report each system's security status to its authorising officer at least annually.** ISM-1587. Set and record a re-assessment date after each major change.
:::

## Do it

::: checklist
- **Follow ASD's four stages.** Plan and prepare; set the scope and approach; assess the controls; write the security assessment report.
- **Document the scope and justify every exclusion.** Agree the target level and sample sizes with the system owner first.
- **Start from ASD's example test plans and report template.** Test plans for ML1 (August 2024), ML2 and ML3 (November 2023); report template (November 2023).
- **Test with scripts and tools, not interviews.** ASD's Essential Eight Maturity Verification Tool (E8MVT) and a vulnerability scanner, across a representative sample of workstations (including laptops), servers and network devices.
- **Score every control with ASD's outcomes.** Effective, Alternate control, Ineffective, No visibility, Not implemented, Not applicable, Not assessed. One Ineffective control means that level isn't met for the strategy.
- **Don't accept risk in place of a whole strategy.** Without compensating controls, the strategy counts as not implemented.
- **Document each exception in full.** Scope, justification, compensating controls and their review date, risk before and after, and who accepted the residual risk.
- **Log every gap in a register with an owner, a due date and any compensating control.** Include every Ineffective, No visibility and Not implemented control. For due dates, set and record a target for each gap.
:::

## Prove it

::: checklist
- **Use excellent or good evidence wherever you can.** Excellent: a simulated test, such as running a test application against application control. Good: settings checked in the live console. Fair: reports or screenshots. Poor: a policy or an interview.
- **Keep the evidence with its date, scope and tool output.** Agree how evidence is collected and protected during planning.
- **Get a security assessment report.** Scope, strengths and weaknesses, risks, control effectiveness and recommended fixes (ISM-1563). Record limitations such as sample sizes.
- **Close gaps only after a retest.** Use the same test method that found the gap, and track closures against the due dates in the register.
:::

## Product checklists

- [Windows 11](microsoft-windows-11.html#harden) — Application control, macros and Office hardening
- [Microsoft Intune](microsoft-intune.html#harden) — Admin roles, privilege management, compliance and security baselines
- [Microsoft Entra ID](microsoft-entra-id.html#harden) — Phishing-resistant MFA and admin privileges
- [On-premises Active Directory Domain Services](microsoft-active-directory.html#harden) — Restrict administrative privileges on-premises
- [Vulnerability scanning and pen testing](prioritise-vuln-scanning.html) — Scan evidence for the patching strategies

::: sources
**Sources:** [ASD: Essential Eight maturity model](https://www.cyber.gov.au/publication/essential-eight-maturity-model) · [ASD: Essential Eight assessment process guide](https://www.cyber.gov.au/publication/essential-eight-assessment-process-guide) · [ASD: Information security manual, Guidelines for cyber security documentation (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-cyber-security-documentation) · [ASD: Information security manual, Guidelines for cyber security roles (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-cyber-security-roles) · [ASD: Information security manual, Guidelines for security assurance (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-security-assurance)
:::
