---
title: Microsoft licensing and add-ons
short: Microsoft licensing
order: 61
eyebrow: Reference · Microsoft
description: Which Microsoft licences unlock the security controls in the Microsoft checklists, how Microsoft Sentinel is billed, how to track progress with Secure Score, and how to secure the security tools themselves.
---

The Microsoft checklists in this guide are written control-first. Each one states the control, then the product and the licence that delivers it, for example "(Microsoft Entra Conditional Access, Entra ID P1)". This page explains those licences in one place, so you can see which controls you already own and which need an add-on.

::: note
**Microsoft licensing changes often.** This page reflects Microsoft's published licensing as at 12 December 2026, including the Microsoft 365 E3 and E5 changes of July 2026 (new prices from 1 July 2026, with the new features rolled out by 1 August 2026). Confirm what your agreement includes with Microsoft or your licensing partner before you buy or remove anything.
:::

## Capabilities and minimum licences {#licensing}

| Capability used in the checklists | Minimum licence | Included in |
|---|---|---|
| MFA for everyone through security defaults | Microsoft Entra ID Free | Every tenant |
| [Conditional Access](#entra-id-p1-p2) | Entra ID P1 | Microsoft 365 E3, E5, E7, F1, F3; Microsoft 365 Business Premium; Enterprise Mobility + Security E3 and E5 |
| [Risk-based Conditional Access (Microsoft Entra ID Protection)](#entra-id-p1-p2) | Entra ID P2 | Microsoft 365 E5, E7; Microsoft Defender Suite; Enterprise Mobility + Security E5 |
| [Privileged Identity Management (PIM)](#entra-id-p1-p2) | Entra ID P2 or Microsoft Entra ID Governance | As for Entra ID P2, plus Microsoft Entra Suite |
| Access reviews | Microsoft Entra ID Governance (some capabilities work with Entra ID P2) | Microsoft Entra Suite, Microsoft 365 E7 |
| Microsoft Entra Connect Sync | Free | Every tenant |
| [Microsoft Defender for Endpoint Plan 1](#defender-plans): attack surface reduction rules, next-generation antivirus, device control, firewall, network protection, application control | Defender for Endpoint P1 | Microsoft 365 E3 |
| [Microsoft Defender for Endpoint Plan 2](#defender-plans): adds endpoint detection and response, automated investigation, vulnerability management | Defender for Endpoint P2 | Microsoft 365 E5; Microsoft Defender Suite; Windows 10 and 11 Enterprise E5 |
| [Microsoft Defender for Business](#defender-plans) (endpoint protection for up to 300 users) | Defender for Business | Microsoft 365 Business Premium |
| [Server protection](#defender-plans) | Defender for Servers Plan 1 or 2, Defender for Endpoint for Servers, or Defender for Business servers | Not included in per-user plans |
| [Microsoft Defender for Office 365 Plan 1](#defender-plans): Safe Links, Safe Attachments, anti-phishing, real-time detections | Defender for Office 365 P1 | Microsoft 365 Business Premium; Microsoft 365 E3 and Office 365 E3 (from 1 July 2026); E5 plans |
| [Microsoft Defender for Office 365 Plan 2](#defender-plans): adds Threat Explorer, automated investigation and response, attack simulation training | Defender for Office 365 P2 | Microsoft 365 E5; Office 365 E5; Microsoft Defender Suite |
| [Microsoft Defender for Identity](#defender-plans) | Defender for Identity | Microsoft 365 E5; Microsoft Defender Suite; Enterprise Mobility + Security E5 |
| [Microsoft Defender for Cloud Apps](#defender-plans) | Defender for Cloud Apps | Microsoft 365 E5; Microsoft Defender Suite; Microsoft Purview Suite; Enterprise Mobility + Security E5 |
| Device compliance and configuration (Microsoft Intune) | Intune Plan 1 | Microsoft 365 E3, E5, E7; Microsoft 365 Business Premium |
| Intune Remote Help and Advanced Analytics | Intune Plan 2 or Intune Suite | Microsoft 365 E3 and E5 (rolled out by 1 August 2026) |
| Intune Endpoint Privilege Management, Microsoft Cloud PKI, Enterprise Application Management | Intune Suite | Microsoft 365 E5 (rolled out by 1 August 2026) |
| [Microsoft Purview Audit (Standard)](#purview): 180-day audit log | Included | Microsoft 365 E3; Office 365 E3; Microsoft 365 Business Basic, Standard and Premium |
| [Microsoft Purview Audit (Premium)](#purview): one-year audit log and audit retention policies | Audit (Premium) | Microsoft 365 E5; Office 365 E5; Microsoft Purview Suite; Purview Suite for Business Premium |
| [Microsoft Sentinel](#sentinel) | Azure consumption, not a per-user licence | Billed to an Azure subscription |
| [Microsoft Secure Score and Defender for Cloud secure score](#secure-score) | Included | Microsoft 365 and Azure tenants |

## Microsoft Entra ID P1 and P2 {#entra-id-p1-p2}

Microsoft Entra ID comes in four main options:

- **Entra ID Free:** included with every Microsoft cloud subscription. It provides security defaults, which turn on MFA for every user. It doesn't include Conditional Access.
- **Entra ID P1:** adds Conditional Access, MFA for on-premises applications, self-service password reset with writeback, custom admin roles and Entra Connect Health. Every user who has a custom role assigned needs a P1 licence.
- **Entra ID P2:** adds Microsoft Entra ID Protection, which powers sign-in risk and user risk policies in Conditional Access, and Privileged Identity Management. In PIM, these users need P2 or ID Governance licences: anyone with an eligible or time-bound role assignment, anyone who approves activation requests, and anyone who performs or is included in an access review.
- **Microsoft Entra ID Governance and Microsoft Entra Suite:** ID Governance adds lifecycle workflows and the full access review and entitlement management features. Entra Suite bundles ID Governance, ID Protection, Private Access, Internet Access and premium Verified ID. It requires Entra ID P1 and is included in Microsoft 365 E7.

For small and medium businesses, Microsoft 365 Business Premium includes Entra ID P1. Entra ID P2 is available for those businesses through the Microsoft Defender Suite for Business Premium add-on.

**What happens when a licence lapses:**

- **Conditional Access:** policies aren't deleted or turned off, but you can no longer edit them.
- **PIM:** when P2 or ID Governance expires, eligible role assignments are removed and PIM settings are deleted. Permanent assignments stay. Plan renewals so you don't lose just-in-time admin access.

**Learn more:** [Microsoft Entra licensing](https://learn.microsoft.com/en-us/entra/fundamentals/licensing)

## Microsoft Defender plans {#defender-plans}

**Defender for Endpoint.** Plan 1 provides preventive controls: next-generation antivirus, attack surface reduction rules, device control, endpoint firewall, network protection and application control. Plan 2 adds endpoint detection and response, automated investigation and remediation, core vulnerability management and threat analytics. Microsoft 365 E3 includes Plan 1 and Microsoft 365 E5 includes Plan 2. Neither plan covers servers.

**Servers.** To onboard servers to Defender for Endpoint, you need one of these:

- **Defender for Servers Plan 1 or Plan 2** in Microsoft Defender for Cloud. Plan 2 adds agentless vulnerability and malware scanning, file integrity monitoring, just-in-time VM access and 500 MB a day of free security data ingestion for each server.
- **Defender for Endpoint for Servers**, licensed per server or virtual machine.
- **Defender for Business servers** add-on, for small and medium businesses with Microsoft 365 Business Premium or Defender for Business. It's capped at 60 licences.

**Defender for Business.** Endpoint protection for organisations with up to 300 users. It's included in Microsoft 365 Business Premium and is also sold on its own.

**Defender for Office 365.** Plan 1 provides Safe Links, Safe Attachments (including for SharePoint, OneDrive and Teams), anti-phishing with user and domain impersonation protection, and real-time detections. Plan 2 adds Threat Explorer, threat trackers and campaign views, automated investigation and response, and attack simulation training.

- **Change on 1 July 2026:** Plan 1 is now included in Microsoft 365 E3 and Office 365 E3, so E3 tenants can turn on Safe Links and Safe Attachments without an add-on.
- **Who needs a licence:** every user of a protected mailbox, including shared mailboxes. If Safe Attachments for SharePoint, OneDrive or Teams is on, every user of those services needs one too. When Safe Links protection is on, every user of Microsoft 365 apps or Teams needs one.

**Defender for Identity.** Detects advanced attacks, compromised identities and insider threats across hybrid identity environments, including on-premises Active Directory. It's included in Microsoft 365 E5, Microsoft Defender Suite and Enterprise Mobility + Security E5, and is also sold on its own as Defender for Identity for Users.

**Microsoft Defender Suite.** Formerly Microsoft 365 E5 Security, this add-on brings E5-level Defender capabilities and Entra ID P2 to Microsoft 365 E3 users. It includes Defender for Endpoint Plan 2, Defender for Office 365 Plan 2, Defender for Identity and Defender for Cloud Apps.

**Security Copilot.** Microsoft 365 E5 and E7 include Microsoft Security Copilot, with 400 Security Compute Units a month for every 1,000 paid user licences, up to 10,000. Rollout to E5 customers began on 18 November 2025.

**Learn more:** [Microsoft Defender service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-defender-service-description) · [Defender for Office 365 service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-advanced-threat-protection-service-description) · [Defender for Servers overview](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-servers-overview) · [Microsoft 365 packaging and pricing updates, July 2026](https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates)

## Microsoft Sentinel {#sentinel}

Microsoft Sentinel is billed through Azure by data volume, not per user. You pay for:

- **Analytics tier:** the default for detection data, either pay-as-you-go per GB or a commitment tier starting at 100 GB a day. You can raise a commitment tier at any time, but lower it only once every 31 days. Analytics-tier data is kept free for 90 days, and longer retention is charged.
- **Data lake tier:** low-cost storage for high-volume or long-term data. It's charged for ingestion, processing, storage and queries.

Some data is free to ingest:

- Azure Activity logs
- Office 365 audit logs (SharePoint, Exchange admin and Teams activity)
- Security alerts from Defender XDR, Defender for Endpoint, Defender for Identity, Defender for Office 365, Defender for Cloud Apps, Defender for Cloud and Entra ID Protection

Raw logs from those products, such as Entra ID sign-in logs, are charged. A new workspace gets a 31-day free trial for up to 10 GB a day.

**Moving to the Defender portal.** After 31 March 2027, Sentinel is supported only in the Microsoft Defender portal. Moving there costs nothing extra, including for customers without E5, and your billing meters don't change. Plan the move now. It changes incident handling and some automation rules.

**Learn more:** [Plan costs and understand Microsoft Sentinel pricing and billing](https://learn.microsoft.com/en-us/azure/sentinel/billing) · [Microsoft Sentinel in the Microsoft Defender portal](https://learn.microsoft.com/en-us/azure/sentinel/microsoft-sentinel-defender-portal) · [Transition to the Defender portal](https://learn.microsoft.com/en-us/azure/sentinel/move-to-defender)

## Microsoft Purview {#purview}

**Audit.** The checklists rely on the unified audit log to investigate admin and user activity.

- **Audit (Standard):** turned on by default and keeps records for 180 days. It's included in Microsoft 365 E3, Office 365 E3 and the Microsoft 365 Business plans.
- **Audit (Premium):** keeps Entra ID, Exchange, OneDrive and SharePoint records for one year by default. It adds audit log retention policies, intelligent insights (such as the sensitivity label of mail items that were accessed) and higher-bandwidth access to the Office 365 Management Activity API. It's included in Microsoft 365 E5, Office 365 E5 and Microsoft Purview Suite, and is available to Business Premium through the Purview Suite for Business Premium add-on. Ten-year retention needs an extra per-user add-on.

To keep audit data longer than your licence allows, send it to Microsoft Sentinel. Office 365 audit logs are free to ingest there.

**Data loss prevention and labelling.**

- **Data loss prevention for Exchange Online, SharePoint and OneDrive:** included in Microsoft 365 E3, E5 and Business Premium, and Office 365 E3 and E5.
- **Endpoint data loss prevention:** needs Microsoft 365 E5, Microsoft Purview Suite or Microsoft 365 E5 Information Protection and Governance.
- **Sensitivity labels:** manual labelling is included in Microsoft 365 E3, E5 and Business Premium. Automatic labelling needs Microsoft 365 E5, Office 365 E5, Microsoft Purview Suite or Microsoft 365 E5 Information Protection and Governance.

**Learn more:** [Auditing solutions in Microsoft Purview](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) · [Microsoft Purview service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description)

## Track progress with Secure Score {#secure-score}

Use the secure scores to show progress through these checklists over time. Record a baseline, set a target, and review changes each month.

**Microsoft Secure Score.** This score measures your Microsoft 365 posture. Find it in the Microsoft Defender portal at [security.microsoft.com/securescore](https://security.microsoft.com/securescore).

- **What it covers:** recommendations for Entra ID, Exchange Online, SharePoint Online, Teams, Defender for Endpoint, Defender for Identity, Defender for Office 365, Defender for Cloud Apps and Purview Information Protection.
- **How it scores:** each recommended action is worth up to 10 points, with partial points for partial coverage. For example, protecting half your users with MFA earns half the points.
- **Licences:** it shows the full set of recommendations for the products you have, whatever their edition.
- **Security defaults:** turning them on earns full points for making sure all users can complete MFA, requiring MFA for admin roles, and blocking legacy authentication.
- **Controls covered by other means:** if another control already covers a recommendation, mark it "Resolved through alternative mitigation" or accept the risk, and record why.
- **Comparison:** you can track history and compare your score with similar organisations.
- **Permissions:** Security Administrator, Exchange Administrator and SharePoint Administrator can change Secure Score. Security Reader and Global Reader can only view it. You can also grant access through Defender unified RBAC custom roles with the Exposure Management (read) or (manage) permission.

**Defender for Cloud secure score.** This score measures your Azure, AWS and GCP posture against the Microsoft cloud security benchmark. Foundational cloud security posture management is free. There are two models:

- **Classic secure score:** in the Azure portal, recalculated every eight hours. Track it with the Secure Score Over Time workbook.
- **Cloud Secure Score (risk-based):** in the Defender portal under **Exposure Management > Secure score**. It weights recommendations by each asset's risk factors and criticality.

The two models calculate differently, so don't compare their numbers.

::: note
**A high score isn't a guarantee.** Microsoft says Secure Score shows how far you use its recommended controls, not how likely you are to be breached. Use it to track progress, alongside the Essential Eight maturity model.
:::

**Learn more:** [Microsoft Secure Score](https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score) · [Cloud secure score in Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/secure-score-security-controls)

## Secure the security tools {#secure-the-tools}

Entra ID, Defender, Intune and Sentinel can change sign-in policy, isolate devices, deploy software and read every log. An attacker who controls them controls everything else. Harden them at least as carefully as the systems they protect.

::: checklist
- **Require phishing-resistant MFA for every Entra, Defender, Intune and Sentinel admin (Microsoft Entra Conditional Access, Entra ID P1).** Target the policy at admin roles, not just named accounts, so new admins are covered automatically.
- **Make admin roles eligible, not permanent (Privileged Identity Management, Entra ID P2).** Admins activate a role only when they need it (Essential Eight: restrict administrative privileges). Keep Global Administrator for emergencies only.
- **Keep at least two emergency access accounts.** Make them cloud-only `.onmicrosoft.com` accounts. Protect them with passkeys (FIDO2) or certificate-based authentication, using different methods from your normal admins. Give them Global Administrator as a permanent active assignment, not eligible. Exclude them from Conditional Access policies that block or restrict sign-in, store the credentials securely, and test them at least every 90 days.
- **Alert on every emergency access account sign-in (Microsoft Sentinel or Azure Monitor).** Investigate each use, and check that it was a planned test or a real emergency.
- **Give each team the least role it needs.** In Sentinel, assign Microsoft Sentinel Responder to analysts and Microsoft Sentinel Contributor to engineers, at the resource group that holds the workspace. Use Defender unified RBAC custom roles instead of broad Entra roles.
- **Treat the Entra Connect server as a Tier 0 (control plane) asset.** Restrict who can sign in to it, deny NTLM, turn off hard match takeover, and turn off soft matching if you don't need it. Keep it on a supported version (see [current Microsoft threats](current-threats-microsoft.html#cybersecurity)).
- **Use separate admin accounts on privileged access workstations.** Don't read email or browse the web with an account that can manage these tools.
- **Alert on changes to admin roles, Conditional Access policies and Sentinel analytics rules.** Review all admin role assignments every quarter.
:::

::: sources
**Sources:** [Manage emergency access admin accounts](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access) · [Roles and permissions in the Microsoft Sentinel platform](https://learn.microsoft.com/en-us/azure/sentinel/roles) · [Microsoft Entra Connect: Prerequisites and hardware](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-install-prerequisites) · [Microsoft Entra licensing](https://learn.microsoft.com/en-us/entra/fundamentals/licensing)
:::
