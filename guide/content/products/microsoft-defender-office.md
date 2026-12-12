---
title: Microsoft Defender for Office 365 and Exchange Online Protection
vendor: microsoft
practice: security
order: 25
---

Email and collaboration protection in Microsoft 365. Exchange Online Protection (EOP, now "the built-in security features for all cloud mailboxes") gives every tenant anti-malware, anti-spam and anti-spoofing; Defender for Office 365 adds Safe Links, Safe Attachments, impersonation protection and, in Plan 2, investigation and response. Mailbox settings: [Exchange Online checklist](microsoft-exchange-online.html).

## Patch

::: checklist
- **License every user who benefits from Defender for Office 365.** Includes shared mailboxes that benefit, and every SharePoint, OneDrive and Teams user once Safe Attachments covers those services.
- **Compare custom policies with Standard and Strict in Configuration analyzer.** Also tracks configuration drift.
- **Re-run ScubaGear against your tenant when CISA updates the SCuBA baselines.** The Security Suite baseline replaced the SCuBA Defender baseline (ScubaGear v2.0.0); check the Exchange Online baseline too. Record why you accept any gap.
:::

## Admin access

::: checklist
- **Activate unified RBAC for Email & collaboration (Microsoft Defender portal).** Turn on both **Defender for Office 365** and **Exchange Online permissions**. Exchange Online and Security & Compliance PowerShell still use Exchange roles: review **Organization Management** membership. (E8: restrict administrative privileges)
- **Keep malware and high-confidence phishing releases admin-only.** The default; don't give users quarantine policies that let them release these.
- **No allowed domains, IP allow lists or safe lists in anti-spam policies.** SCuBA: allowed domains shall not be added; IP allow lists and safe lists should not be used. Use time-limited Tenant Allow/Block List entries for genuine false positives.
:::

## Hardening

::: checklist
- **Apply the Standard preset policy to all recipients (EOP; Defender for Office 365 P1 for its Safe Links, Safe Attachments and impersonation settings).** Microsoft's recommended settings; almost none can be changed. Users outside preset and custom policies get only default policies plus Built-in protection (basic Safe Links and Safe Attachments).
- **Apply the Strict preset policy to executives and other high-value targets.** Tag them as priority accounts and leave **Priority account protection** on (Defender for Office 365 P2).
- **Add executives and key partner domains to impersonation protection (Defender for Office 365 P1).** Preset policies: up to 350 users and 50 custom domains; accepted domains are covered automatically.
- **Turn on Safe Attachments for SharePoint, OneDrive and Teams (Defender for Office 365 P1).** **Turn on Defender for Office 365 for SharePoint, OneDrive, and Microsoft Teams**, then `Set-SPOTenant -DisallowInfectedFileDownload $true`.
- **SPF, DKIM and DMARC on every domain, ending at `p=reject`.** `p=none` → `quarantine` → `reject`. Publish `v=DMARC1; p=reject` for parked domains and for `*.onmicrosoft.com` if you don't send from it.
- **Keep Honor DMARC record policy on in anti-phishing policies.** Rejects inbound mail that fails the sender's `p=reject`. For forwarders, use trusted ARC sealers, not overrides.
- **Turn off automatic forwarding to external domains.** Outbound spam policy **Automatic forwarding rules**: **Off - Forwarding is disabled**, not **Automatic - System-controlled**. SCuBA requires it (its steps clear **Allow automatic forwarding** on remote domains).
:::

## Monitoring

::: checklist
- **Send user-reported messages to Microsoft and a SecOps reporting mailbox.** **Monitor reported messages in Outlook** with the built-in **Report** button. Make the mailbox a SecOps mailbox in the advanced delivery policy; exclude it from DLP.
- **Turn on the SCuBA Security Suite email alerts.** Including **Suspicious email sending patterns detected**, **Suspicious Email Forwarding Activity**, **Suspicious Connector Activity** and **A potentially malicious URL click was detected**. Send to a monitored mailbox or your SIEM.
- **Alert on malware in SharePoint, OneDrive and Teams files.** Alert policy on the **Detected malware in file** activity.
- **Review DMARC aggregate reports in a dedicated mailbox.** Look for failing legitimate senders and spoofing of your domains before tightening policy.
- **Run attack simulation training (Defender for Office 365 P2).** Track report rate as well as click rate.
:::

::: sources
**Sources:** [Preset security policies](https://learn.microsoft.com/en-us/defender-office-365/preset-security-policies) · [Why do I need Microsoft Defender for Office 365?](https://learn.microsoft.com/en-us/defender-office-365/mdo-about) · [Turn on Safe Attachments for SharePoint, OneDrive, and Microsoft Teams](https://learn.microsoft.com/en-us/defender-office-365/safe-attachments-for-spo-odfb-teams-configure) · [Set up DMARC to validate email in Microsoft 365](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-dmarc-configure) · [Configure user reported message settings](https://learn.microsoft.com/en-us/defender-office-365/submissions-user-reported-messages-custom-mailbox) · [Configure and review priority account protection](https://learn.microsoft.com/en-us/defender-office-365/priority-accounts-turn-on-priority-account-protection) · [CISA M365 Secure Configuration Security Suite Baseline](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/securitysuite.md) · [CISA M365 Secure Configuration Baseline for Exchange Online](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/exo.md)
:::
