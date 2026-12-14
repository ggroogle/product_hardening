---
title: Exchange Online
vendor: microsoft
practice: collaboration
order: 41
---

Exchange Online mailboxes, mail flow and authentication. Microsoft patches the service; you own the settings. Follows the CISA SCuBA baseline for Exchange Online.

## Discover

::: checklist
- **Inventory every accepted domain and connector.** `Get-AcceptedDomain`; `Get-InboundConnector`; `Get-OutboundConnector`. See [Exchange, SharePoint and M365 review](discover-m365-review.html).
- **Find what still uses SMTP AUTH, POP and IMAP.** **Reports > Mail flow > SMTP AUTH clients** (Basic or modern auth, TLS version); `Get-CASMailbox -ResultSize Unlimited | Where-Object {$_.PopEnabled -or $_.ImapEnabled}`.
- **Include every on-premises Exchange server kept for hybrid or recipient management.** See [Exchange Server](microsoft-exchange-server.html).
:::

## Prioritise

::: checklist
- **Review Message center weekly; give every Exchange change an owner and date.** Microsoft 365 admin center **Health > Message center**; weekly digest; tags **Retirement** and **Admin impact**; sync to Planner. See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
- **Work Exchange Online actions in Microsoft Secure Score.** security.microsoft.com/securescore > **Recommended actions**; each shows its product.
:::

## Patch

::: checklist
- **Patch hybrid Exchange servers on the Exchange Server schedule.** See [Exchange Server](microsoft-exchange-server.html) and [Server, IIS and .NET patching](patch-server-iis-net.html). (E8: patch applications)
- **Keep Outlook on a supported Microsoft 365 Apps channel.** See [Windows 11](microsoft-windows-11.html) and [Intune and ConfigMgr endpoint patching](patch-endpoints.html). (E8: patch applications)
- **Move each app off a retiring protocol before Microsoft's date.** Message center **Retirement** posts; current: SMTP AUTH Basic auth (end Dec 2026) and EWS (1 Apr 2027), in Legacy access below.
:::

## Harden

### Legacy access

::: checklist
- **Disable SMTP AUTH org-wide; allow it per mailbox.** `Set-TransportConfig -SmtpClientAuthenticationDisabled $true`; exceptions: `Set-CASMailbox <mailbox> -SmtpClientAuthenticationDisabled $false` (SCuBA MS.EXO.5.1). Move exceptions to OAuth: Basic auth for SMTP AUTH is due to go off by default in existing tenants at end of Dec 2026.
- **Move apps off Exchange Web Services before 1 Apr 2027.** Off by default since Oct 2026 (`EWSEnabled` `False`) unless the tenant kept it on with an app ID allow list; permanently disabled from 1 Apr 2027. If you re-enable it, allow only named app IDs.
- **Block legacy authentication for every user (Microsoft Entra Conditional Access, Entra ID P1).** Catches any legacy client left after Microsoft's Basic auth removal. See [Microsoft Entra ID](microsoft-entra-id.html).
- **Disable POP and IMAP where not needed.** `Set-CASMailbox <mailbox> -PopEnabled $false -ImapEnabled $false`; default for newly licensed mailboxes: `Set-CASMailboxPlan`. Apps that still need them must use OAuth (Basic auth for POP and IMAP is already off).
:::

### Admin access

::: checklist
- **Keep Exchange admin role groups small.** Organization Management only for admins whose work affects the whole organisation; narrower groups (e.g. Recipient Management) for everyone else. (E8: restrict administrative privileges)
- **Make Exchange admin roles eligible, not permanent (Microsoft Entra Privileged Identity Management, Entra ID P2).** Activate Exchange Administrator with MFA and a justification.
- **Run unattended scripts with certificate-based app-only authentication (Exchange Online PowerShell module).** No service account with a stored password.
:::

### Configuration

::: checklist
- **Block automatic forwarding to external recipients (outbound spam filter policy).** **Automatic forwarding rules** = **Off - Forwarding is disabled**, not **Automatic - System-controlled** (behaviour varies by tenant). `Set-HostedOutboundSpamFilterPolicy <policy> -AutoForwardingMode Off`. Exceptions: named users in a separate policy. SCuBA MS.EXO.1.1 checks remote domains instead: **Mail flow > Remote domains** > **Default**, clear **Allow automatic forwarding**.
- **Enforce SPF, DKIM and DMARC `p=reject` on every domain.** SPF fails unapproved senders; DKIM signing on; DMARC `p=none` → `p=quarantine` → `p=reject` while watching reports (SCuBA MS.EXO.2 to 4). ASD rates DMARC critical. Parked domains, and `*.onmicrosoft.com` if you don't send from it: `v=DMARC1; p=reject;`.
- **Tag mail from external senders.** `Set-ExternalInOutlook -Enabled $true` (SCuBA MS.EXO.7.1).
- **Reject unauthenticated Direct Send that uses your domains.** `Set-OrganizationConfig -RejectDirectSend $true` (GA since Nov 2026). First give each printer or app using Direct Send a partner inbound connector, ideally matched on its TLS certificate.
- **Don't share calendar details or contacts with all external domains.** Check sharing policies: `Get-SharingPolicy | Format-List Name,Domains,Enabled` (SCuBA MS.EXO.6.1 and 6.2).
- **Apply the Defender for Office 365 policies.** Anti-phishing, Safe Links, Safe Attachments: [Defender for Office 365](microsoft-defender-office.html).
- **Re-run ScubaGear against the Exchange Online baseline on a set schedule and after changes.** `Invoke-SCuBA -ProductNames exo`; set and record a target for each failure. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Check protection policy drift (Configuration analyzer).** **Email & collaboration > Policies & rules > Threat policies > Configuration analyzer**: **Standard recommendations**, **Strict recommendations** and **Configuration drift analysis and history** tabs (drift needs audit logging on).
:::

## Validate

::: checklist
- **Confirm mailbox auditing is on and nobody bypasses it.** `Get-OrganizationConfig | Format-List AuditDisabled` → `False` (SCuBA MS.EXO.13.1). Check `Get-MailboxAuditBypassAssociation`: bypassed users' actions aren't logged.
- **Keep audit records long enough to investigate (Microsoft Purview Audit).** Audit (Standard): 180 days. Audit (Premium): one year for Exchange, SharePoint, OneDrive and Entra. Longer: export to your SIEM.
- **Alert on new inbox rules and external forwarding.** `UpdateInboxRules` is audited by default for owners, delegates and admins. Review the Auto forwarded messages report.
- **Review DMARC aggregate reports.** Send them to a dedicated shared mailbox or Microsoft 365 group; look for unknown sources sending as your domains.
- **Prove Basic auth for SMTP AUTH stays off.** SMTP AUTH clients report shows no Basic auth; `Get-TransportConfig | Format-List SmtpClientAuthenticationDisabled` = `True`. See [Vulnerability management as a service](validate-vmaas.html).
- **Test restoring a mailbox (Microsoft 365 Backup, pay-as-you-go).** Restores are free. See [Backup, restore and DR testing](validate-backup-dr.html).
:::

::: sources
**Sources:** [CISA M365 Secure Configuration Baseline for Exchange Online](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/exo.md) · [Enable or disable SMTP AUTH in Exchange Online](https://learn.microsoft.com/en-us/exchange/clients-and-mobile-in-exchange-online/authenticated-client-smtp-submission) · [Updated Exchange Online SMTP AUTH Basic Authentication Deprecation Timeline](https://techcommunity.microsoft.com/blog/Exchange/updated-exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835) · [Exchange Online EWS, Your Time is Almost Up](https://techcommunity.microsoft.com/blog/exchange/exchange-online-ews-your-time-is-almost-up/4492361) · [Deprecation of Basic authentication in Exchange Online](https://learn.microsoft.com/en-us/exchange/clients-and-mobile-in-exchange-online/deprecation-of-basic-authentication-exchange-online) · [Control external email forwarding and fix 5.7.520 errors](https://learn.microsoft.com/en-us/defender-office-365/outbound-spam-policies-external-email-forwarding) · [Set up DMARC to validate email in Microsoft 365](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-dmarc-configure) · [How to combat fake emails (ASD)](https://www.cyber.gov.au/business-government/protecting-devices-systems/hardening-systems-applications/email-hardening/how-to-combat-fake-emails) · [Reject Direct Send now Generally Available in Exchange Online](https://techcommunity.microsoft.com/blog/exchange/reject-direct-send-now-generally-available-in-exchange-online/4573787) · [Manage mailbox auditing](https://learn.microsoft.com/en-us/purview/audit-mailboxes) · [Learn about auditing solutions in Microsoft Purview](https://learn.microsoft.com/en-us/purview/audit-solutions-overview)
· [Get-AcceptedDomain](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/get-accepteddomain) · [Get-InboundConnector](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/get-inboundconnector) · [Get-OutboundConnector](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/get-outboundconnector) · [SMTP AUTH clients report](https://learn.microsoft.com/en-us/exchange/monitoring/mail-flow-reports/mfr-smtp-auth-clients-report) · [Message center in Microsoft 365](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/message-center) · [Configuration analyzer for protection policies](https://learn.microsoft.com/en-us/defender-office-365/configuration-analyzer-for-security-policies) · [ScubaGear parameters](https://github.com/cisagov/ScubaGear/blob/main/docs/configuration/parameters.md) · [Microsoft 365 Backup overview](https://learn.microsoft.com/en-us/microsoft-365/backup/backup-overview)
:::
