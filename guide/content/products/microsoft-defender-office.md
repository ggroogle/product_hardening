---
title: Microsoft Defender for Office 365 and Exchange Online Protection
vendor: microsoft
practice: security
order: 25
---

Email and collaboration protection in Microsoft 365. Exchange Online Protection (EOP, now "the built-in security features for all cloud mailboxes") gives every tenant anti-malware, anti-spam and anti-spoofing; Defender for Office 365 adds Safe Links, Safe Attachments, impersonation protection and, in Plan 2, investigation and response. Mailbox settings: [Exchange Online checklist](microsoft-exchange-online.html).

## Discover

::: checklist
- **Inventory accepted domains and mail connectors.** `Get-AcceptedDomain`; `Get-InboundConnector`; `Get-OutboundConnector`. See [Exchange, SharePoint and M365 review](discover-m365-review.html).
- **Review mail flow for unexpected routes.** Exchange admin center **Reports** > **Mail flow**.
:::

## Prioritise

::: checklist
- **Check exposure to each new email campaign the same day.** Threat analytics: **Impacted assets** and **Recommended actions** tabs. See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Windows Autopatch through Microsoft Intune (Business Premium, A3+, E3+ or F3) for the Outlook and Microsoft 365 Apps clients users report from.** Microsoft runs the Defender for Office 365 service; Autopatch aims to keep Microsoft 365 Apps on a supported Monthly Enterprise Channel version, plus Edge and Teams. Configuration Manager can deploy Office updates instead. See [Intune and ConfigMgr endpoint patching](patch-endpoints.html).
- **Patch exploited flaws in hours, not weeks.** Microsoft fixes the service; for exploited Outlook or Office flaws, deploy the fixed build under a pre-approved emergency change (a Configuration Manager **As soon as possible** deadline covers Office updates); within the hour block the senders, URLs and files in the Tenant Allow/Block List, turn on the Office ASR rules and apply Microsoft's documented workaround. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **License every user who benefits from Defender for Office 365.** Includes shared mailboxes that benefit, and every SharePoint, OneDrive and Teams user once Safe Attachments covers those services.
- **Re-run ScubaGear against your tenant when CISA updates the SCuBA baselines.** The Security Suite baseline replaced the SCuBA Defender baseline (ScubaGear v2.0.0); check the Exchange Online baseline too. Record why you accept any gap.
- **Move users from the Report Message and Report Phishing add-ins to the built-in Report button.** The add-ins are in maintenance mode and will be deprecated. See [Patch and config automation](patch-automation.html).
:::

## Harden

### Admin access

::: checklist
- **Activate unified RBAC for Email & collaboration (Microsoft Defender portal).** Turn on both **Defender for Office 365** and **Exchange Online permissions**. Exchange Online and Security & Compliance PowerShell still use Exchange roles: review **Organization Management** membership. (E8: restrict administrative privileges)
- **Keep malware and high-confidence phishing releases admin-only.** The default; don't give users quarantine policies that let them release these.
- **No allowed domains, IP allow lists or safe lists in anti-spam policies.** SCuBA: allowed domains shall not be added; IP allow lists and safe lists should not be used. Use time-limited Tenant Allow/Block List entries for genuine false positives.
:::

### Configuration

::: checklist
- **Apply the Standard preset policy to all recipients (EOP; Defender for Office 365 P1 for its Safe Links, Safe Attachments and impersonation settings).** Microsoft's recommended settings; almost none can be changed. Users outside preset and custom policies get only default policies plus Built-in protection (basic Safe Links and Safe Attachments).
- **Apply the Strict preset policy to executives and other high-value targets.** Tag them as priority accounts and leave **Priority account protection** on (Defender for Office 365 P2).
- **Add executives and key partner domains to impersonation protection (Defender for Office 365 P1).** Preset policies: up to 350 users and 50 custom domains; accepted domains are covered automatically.
- **Turn on Safe Attachments for SharePoint, OneDrive and Teams (Defender for Office 365 P1).** **Turn on Defender for Office 365 for SharePoint, OneDrive, and Microsoft Teams**, then `Set-SPOTenant -DisallowInfectedFileDownload $true`.
- **SPF, DKIM and DMARC on every domain, ending at `p=reject`.** `p=none` → `quarantine` → `reject`. Publish `v=DMARC1; p=reject` for parked domains and for `*.onmicrosoft.com` if you don't send from it.
- **Keep Honor DMARC record policy on in anti-phishing policies.** Rejects inbound mail that fails the sender's `p=reject`. For forwarders, use trusted ARC sealers, not overrides.
- **Turn off automatic forwarding to external domains.** Outbound spam policy **Automatic forwarding rules**: **Off - Forwarding is disabled**, not **Automatic - System-controlled**. SCuBA requires it (its steps clear **Allow automatic forwarding** on remote domains).
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Configuration analyzer with the preset security policies (EOP; Defender for Office 365 P1 for Safe Links, Safe Attachments and impersonation).** **Email & collaboration** > **Policies & rules** > **Threat policies** > **Configuration analyzer**: compares anti-spam, anti-malware, anti-phishing, Safe Links and Safe Attachments policies, DKIM and Outlook external sender tagging with Standard and Strict; export gaps to CSV. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Review configuration drift (EOP).** **Configuration analyzer** > **Configuration drift analysis and history** (90 days; needs unified auditing). See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Monitor threat policies with Tenant Governance configuration monitors (Entra ID P1).** Baseline `antiPhishPolicy`, `hostedContentFilterPolicy`, `hostedOutboundSpamFilterPolicy`, `malwareFilterPolicy`, `safeLinksPolicy`, `safeAttachmentPolicy` and `dkimSigningConfig`; monitors run every six hours and list each drifted property. See the [Entra ID checklist](microsoft-entra-id.html).
- **Review allow entries and never-expiring blocks in the Tenant Allow/Block List.** Spoofed sender and IP address blocks never expire; domain, file and URL blocks default to 30 days.
:::

## Validate

::: checklist
- **Send user-reported messages to Microsoft and a SecOps reporting mailbox.** **Monitor reported messages in Outlook** with the built-in **Report** button. Make the mailbox a SecOps mailbox in the advanced delivery policy; exclude it from DLP.
- **Turn on the SCuBA Security Suite email alerts.** Including **Suspicious email sending patterns detected**, **Suspicious Email Forwarding Activity**, **Suspicious Connector Activity** and **A potentially malicious URL click was detected**. Send to a monitored mailbox or your SIEM.
- **Alert on malware in SharePoint, OneDrive and Teams files.** Alert policy on the **Detected malware in file** activity.
- **Review DMARC aggregate reports in a dedicated mailbox.** Look for failing legitimate senders and spoofing of your domains before tightening policy.
- **Run attack simulation training (Defender for Office 365 P2).** Track report rate as well as click rate.
- **Confirm each policy fix closes its Configuration analyzer gap.** Rerun after the change. See [Vulnerability management as a service](validate-vmaas.html).
- **Test the reporting path end to end.** Report a test message with the Report button; confirm it reaches the SecOps mailbox and the Defender portal. See [MDR and managed SOC](validate-mdr.html).
- **Re-validate the security posture on a schedule (Configuration analyzer).** Re-run the **Standard recommendations** and **Strict recommendations** tabs and export each run; set and record a target; track the trend.
:::

::: sources
**Sources:** [Preset security policies](https://learn.microsoft.com/en-us/defender-office-365/preset-security-policies) · [Why do I need Microsoft Defender for Office 365?](https://learn.microsoft.com/en-us/defender-office-365/mdo-about) · [Turn on Safe Attachments for SharePoint, OneDrive, and Microsoft Teams](https://learn.microsoft.com/en-us/defender-office-365/safe-attachments-for-spo-odfb-teams-configure) · [Set up DMARC to validate email in Microsoft 365](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-dmarc-configure) · [Configure user reported message settings](https://learn.microsoft.com/en-us/defender-office-365/submissions-user-reported-messages-custom-mailbox) · [Configure and review priority account protection](https://learn.microsoft.com/en-us/defender-office-365/priority-accounts-turn-on-priority-account-protection) · [CISA M365 Secure Configuration Security Suite Baseline](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/securitysuite.md) · [CISA M365 Secure Configuration Baseline for Exchange Online](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/exo.md)
· [Get-AcceptedDomain](https://learn.microsoft.com/en-us/powershell/module/exchange/get-accepteddomain) · [Get-InboundConnector](https://learn.microsoft.com/en-us/powershell/module/exchange/get-inboundconnector) · [Get-OutboundConnector](https://learn.microsoft.com/en-us/powershell/module/exchange/get-outboundconnector) · [Email security reports](https://learn.microsoft.com/en-us/defender-office-365/reports-email-security) · [Threat analytics in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/threat-analytics) · [Configuration analyzer for security policies](https://learn.microsoft.com/en-us/defender-office-365/configuration-analyzer-for-security-policies) · [Report Message and Report Phishing add-ins](https://learn.microsoft.com/en-us/defender-office-365/submissions-users-report-message-add-in-configure) · [Tenant Allow/Block List](https://learn.microsoft.com/en-us/defender-office-365/tenant-allow-block-list-about)
· [ASD: ISM Guidelines for system management (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [What is Windows Autopatch?](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/overview/windows-autopatch-overview) · [Manually deploy software updates (Configuration Manager)](https://learn.microsoft.com/en-us/intune/configmgr/sum/deploy-use/manually-deploy-software-updates) · [ASR rules reference](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference)
· [Supported Exchange resources for Tenant Configuration Management](https://learn.microsoft.com/en-us/graph/utcm-exchange-resources) · [Configuration management in Tenant Governance](https://learn.microsoft.com/en-us/entra/id-governance/tenant-governance/configuration-management)
:::
