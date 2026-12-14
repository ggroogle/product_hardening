---
title: Exchange, SharePoint and M365 review
pillar: discover
order: 4
practices: collaboration
vendors: microsoft
service: Exchange, SharePoint and M365 review
---

Measure each Microsoft 365 tenant against CISA SCuBA baselines and Secure Score, find oversharing, forwarding and legacy sign-ins, and find exposed on-premises Exchange and SharePoint.

## Own it

::: checklist
- **Name owners for the tenant, Exchange, SharePoint and OneDrive, and Teams.** Secure Score: Security Administrator, Exchange Administrator and SharePoint Administrator can act on it; give reviewers `Exposure Management (read)` in Defender Unified RBAC.
- **List every tenant you own, with its owner.** Record each in the outsourced cloud service register (ISM-1637); CISA BOD 25-01 had US federal agencies refresh their tenant list every year.
:::

## Cadence and triggers

::: checklist
- **Run ScubaGear on a fixed cycle and after major tenant changes.** CISA BOD 25-01 requires US federal agencies to report results continuously or quarterly; set and record your own target.
- **Run the site permissions snapshot quarterly and the sharing activity reports monthly (SharePoint data access governance).** Microsoft's recommended rhythm.
- **Check Secure Score after every tenant change.** Syncs daily; Entra recommendations refresh weekly and Teams monthly, or when the configuration changes.
- **Investigate new external forwarders and forwarding domains as they appear (Exchange Online mail flow insights).** `New domains being forwarded email`, `New users forwarding email`.
:::

## Do it

::: checklist
- **Assess the tenant against SCuBA baselines (CISA ScubaGear).** `Install-Module -Name ScubaGear`, `Install-ScubaDependencies`, `Invoke-SCuBA -ProductNames *`. Covers Entra ID, Security Suite (Defender), Exchange Online, Power BI, Power Platform, SharePoint and Teams; HTML, JSON and CSV output.
- **Work through Microsoft Secure Score recommended actions (Microsoft Defender portal).** `security.microsoft.com/securescore`; covers Entra ID, Exchange Online, SharePoint Online, Teams and Defender for Office 365. Record accepted risks and third-party mitigations.
- **Find mail auto-forwarded outside the organisation (Exchange admin center, Auto forwarded messages report).** By type: mail flow rules, inbox rules, SMTP forwarding; summary covers 90 days; export to CSV.
- **Find oversharing (SharePoint admin center > Reports > Data access governance).** Site permissions across your organization; Sharing links (Anyone, People in your organisation, Specific people); Shared with 'Everyone except external users'. Full reports need SharePoint Advanced Management; E5 gets activity reports only.
- **Find legacy authentication sign-ins (Microsoft Entra sign-in logs).** `Entra ID > Monitoring & health > Sign-in logs`, filter `Client App` on the legacy protocols, interactive and non-interactive; or the `Sign-ins using legacy authentication` workbook.
- **List apps with consent to tenant data (Microsoft Entra enterprise apps).** `Entra ID > Enterprise apps > All applications > Permissions`: `Admin consent` and `User consent` tabs.
- **Find on-premises Exchange and SharePoint servers reachable from the internet.** Defender for Endpoint `internet facing` tag; Defender EASM hosts. Unsupported versions: [Current threats](current-threats-microsoft.html#collaboration).
- **Check every Exchange server in one pass (Exchange Server Health Checker).** `.\HealthChecker.ps1 -Server EXCH1,EXCH2,EXCH3`; `-VulnerabilityReport` exports vulnerability findings for all servers to JSON. Per-update checks: [Exchange Server](microsoft-exchange-server.html#patch).
:::

## Prove it

::: checklist
- **Keep every ScubaGear report and compare runs (`Invoke-SCuBADiff`).** Each failed SCuBA policy has a fix date or an accepted risk.
- **Track Secure Score history and compare with similar organisations (Microsoft Secure Score).** Explain every drop.
- **Show no external forwarding without an approved business reason.** Auto forwarded messages report, exported each review.
- **Show no legacy authentication sign-ins, then block it.** Sign-in logs filtered on `Client App` are empty for the period.
:::

## Product checklists

- [Exchange Online](microsoft-exchange-online.html#discover) — Domains, connectors, and SMTP AUTH, POP and IMAP use
- [SharePoint Online and OneDrive](microsoft-sharepoint-online.html#discover) — Site inventory with owners, sharing settings and labels
- [Microsoft Teams](microsoft-teams.html#discover) — Devices, apps in use and federation settings
- [Microsoft Entra ID](microsoft-entra-id.html#discover) — App permissions, privileged roles and Conditional Access gaps
- [Microsoft Defender for Office 365](microsoft-defender-office.html#discover) — Accepted domains, connectors and mail flow routes
- [Exchange Server (on-premises)](microsoft-exchange-server.html#discover) — Server builds and internet-facing endpoints
- [SharePoint Server (on-premises)](microsoft-sharepoint-server.html#discover) — Farm patch levels and published web applications
- [Copilot data access review](prioritise-copilot-access.html) — Fix oversharing before Copilot finds it

::: sources
**Sources:** [CISA ScubaGear](https://github.com/cisagov/ScubaGear) · [CISA BOD 25-01](https://www.cisa.gov/news-events/directives/bod-25-01-implementing-secure-practices-cloud-services) · [Microsoft Secure Score](https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score) · [Auto forwarded messages report](https://learn.microsoft.com/en-us/exchange/monitoring/mail-flow-reports/mfr-auto-forwarded-messages-report) · [Data access governance reports for SharePoint sites](https://learn.microsoft.com/en-us/sharepoint/data-access-governance-reports) · [Block legacy authentication with Conditional Access](https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-block-legacy-authentication) · [Review permissions granted to enterprise applications](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/manage-application-permissions) · [Investigate devices: internet-facing devices](https://learn.microsoft.com/en-us/defender-endpoint/investigate-machines) · [Defender EASM overview](https://learn.microsoft.com/en-us/azure/external-attack-surface-management/overview) · [Exchange Server Health Checker](https://microsoft.github.io/CSS-Exchange/Diagnostics/HealthChecker/) · [ISM: Guidelines for procurement and outsourcing (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-procurement-and-outsourcing)
:::
