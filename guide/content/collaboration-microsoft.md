---
title: Microsoft 365 collaboration
short: Microsoft collaboration
order: 41
eyebrow: Collaboration · Microsoft
description: Hardening checklists for Exchange Server, Exchange Online, SharePoint Server, SharePoint Online and OneDrive, and Microsoft Teams, with a focus on unsupported servers, legacy access, external sharing and toll fraud.
---

Your email, files, chats and meetings hold most of your organisation's sensitive information. On-premises Exchange and SharePoint servers are among the most attacked systems on the internet, and a compromised hybrid Exchange server can give an attacker a path into Microsoft 365. In the cloud, the bigger risks are settings: legacy sign-in, mail forwarding, open sharing links and unrestricted external access.

Who patches what depends on where the service runs. Microsoft patches Exchange Online, SharePoint Online, OneDrive and Teams; your job there is configuration, admin roles and monitoring. You (or your managed service provider) patch Exchange Server and SharePoint Server, and Microsoft now supports only the Subscription Edition of each.

Start with the at-a-glance table, then work through the checklist for each service you run. Controls are mapped to the Essential Eight where they apply. Microsoft Defender for Office 365 protections (anti-phishing, Safe Links and Safe Attachments) are on the [Security operations](cybersecurity-microsoft-secops.html#defender-office) page. For actively exploited flaws and the updates that fix them, see [Current threats](current-threats-microsoft.html#collaboration).

## At a glance {#at-a-glance}

| Environment | Start with |
|---|---|
| [Exchange Server](#exchange-server) (on-premises) | Run Exchange Server SE; 2016 and 2019 get no more updates.<br>Install every security update and keep the Emergency Mitigation service on.<br>Keep Extended Protection and AMSI turned on.<br>Allow the admin center and remote PowerShell only from admin workstations.<br>Use the dedicated hybrid app and clean up the shared service principal. |
| [Exchange Online](#exchange-online) | Turn off SMTP AUTH except where needed, and move apps off EWS.<br>Block automatic forwarding to external recipients.<br>Enforce SPF, DKIM and DMARC `p=reject` on every domain.<br>Turn on external sender tags and Reject Direct Send.<br>Confirm mailbox auditing is on. |
| [SharePoint Server](#sharepoint-server) (on-premises) | Run SharePoint Server SE; 2016 and 2019 support ended 14 July 2026.<br>Install the monthly Public Update.<br>Keep AMSI on, with request body scanning in Full Mode.<br>Rotate machine keys after patching an exploited flaw. |
| [SharePoint Online and OneDrive](#sharepoint-online) | Limit external sharing to existing guests or your organisation.<br>Default sharing links to Specific people with View permission.<br>Limit or block access from unmanaged devices.<br>Find and fix oversharing before you roll out Copilot. |
| [Microsoft Teams](#teams) | Allow external access only for approved domains.<br>Keep anonymous users and dial-in callers in the lobby.<br>Block third-party and custom apps unless approved.<br>Restrict PSTN calling to domestic numbers by default.<br>Secure Teams Rooms resource accounts and local admin passwords. |

## Licensing and add-ons {#add-ons}

Most controls on this page are settings in services you already licence. These capabilities depend on a specific licence.

| Capability | Licence | What it does here |
|---|---|---|
| [Microsoft Entra Conditional Access](add-ons-microsoft.html#entra-id-p1-p2) | Entra ID P1 (included in Microsoft 365 E3, E5 and Business Premium) | Blocks legacy authentication, limits SharePoint and OneDrive on unmanaged devices, and protects Teams Rooms resource accounts. |
| [Microsoft Entra Privileged Identity Management](add-ons-microsoft.html#entra-id-p1-p2) | Entra ID P2 (included in Microsoft 365 E5) or Entra ID Governance | Makes Exchange, SharePoint and Teams admin roles just-in-time, and runs guest access reviews. |
| Exchange Online Protection | Included with Exchange Online | Outbound spam policies that block external forwarding; SPF, DKIM and DMARC checks. |
| [Microsoft Defender for Office 365](add-ons-microsoft.html#defender-plans) | Plan 1 or Plan 2 | Anti-phishing, Safe Links and Safe Attachments, and lets your security team block Teams domains. |
| [Microsoft Purview Audit (Premium)](add-ons-microsoft.html#purview) | Audit (Premium) | Keeps Exchange, SharePoint, OneDrive and Entra audit records for one year by default. |
| [Microsoft Purview sensitivity labels](add-ons-microsoft.html#purview) | See the Microsoft Purview service description | Sets privacy, guest access, external sharing and unmanaged-device access for each site and team. |
| SharePoint Advanced Management | Included when at least one user has a Microsoft Copilot licence; or the SharePoint Advanced Management Plan 1 add-on; or Microsoft 365 E7. Restricted site creation needs the Plan 1 add-on | Restricted content discovery, restricted access control, data access governance reports and site access reviews. |
| Teams Premium | Teams Premium | Enforces lobby settings with meeting templates and sensitivity labels. |
| Teams Rooms Pro | Teams Rooms Pro | Includes Defender for Endpoint for Teams Rooms on Windows. |
| Microsoft Entra Workload ID | Workload Identities Premium | Applies Conditional Access to the dedicated Exchange hybrid app. |

## Exchange Server (on-premises) {#exchange-server}

This checklist covers on-premises Exchange Server, including servers you keep only for hybrid with Exchange Online or for recipient management. ASD's ACSC, CISA, NSA and Canada's Cyber Centre advise treating on-premises Exchange as being "under imminent threat".

::: warning
**Exchange Server 2016 and 2019 are out of support.** Support ended on 14 October 2025, and the paid Extended Security Update programme released its final updates in October 2026. Microsoft has said there will be no further updates for these versions. Exchange Server Subscription Edition (SE) is the only supported on-premises version.
:::

::: sources
**Sources:** [Microsoft Exchange Server Security Best Practices (NSA, CISA, ASD's ACSC, Cyber Centre)](https://www.cyber.gov.au/sites/default/files/2025-10/Microsoft_Exchange_Server_Security_Best_Practices.pdf) · [Exchange Server build numbers and release dates](https://learn.microsoft.com/en-us/exchange/new-features/build-numbers-and-release-dates) · [Reminder: Exchange 2016 and 2019 ESU Program Ends in October 2026](https://techcommunity.microsoft.com/blog/exchange/reminder-exchange-2016-and-2019-esu-program-ends-in-october-2026/4539033) · [Exchange Emergency Mitigation Service (Exchange EM Service)](https://learn.microsoft.com/en-us/exchange/plan-and-deploy/post-installation-tasks/security-best-practices/exchange-emergency-mitigation-service) · [Exchange Server support for Windows Extended Protection](https://learn.microsoft.com/en-us/exchange/plan-and-deploy/post-installation-tasks/security-best-practices/exchange-extended-protection) · [AMSI integration with Exchange Server](https://learn.microsoft.com/en-us/exchange/antispam-and-antimalware/amsi-integration-with-exchange) · [Client Access Rules in Exchange 2019](https://learn.microsoft.com/en-us/exchange/clients/client-access-rules/client-access-rules) · [Deploy dedicated Exchange hybrid app](https://learn.microsoft.com/en-us/exchange/hybrid-deployment/deploy-dedicated-hybrid-app) · [Exchange Server Security Changes for Hybrid Deployments](https://techcommunity.microsoft.com/blog/exchange/exchange-server-security-changes-for-hybrid-deployments/4396833) · [Manage recipients in Exchange Hybrid environments using Management tools](https://learn.microsoft.com/en-us/exchange/manage-hybrid-exchange-recipients-with-management-tools) · [HealthChecker](https://microsoft.github.io/CSS-Exchange/Diagnostics/HealthChecker/) · [Control remote PowerShell access to Exchange servers](https://learn.microsoft.com/en-us/powershell/exchange/control-remote-powershell-access-to-exchange-servers)
:::

### Patch and lifecycle

::: checklist
- **Run Exchange Server Subscription Edition on every Exchange server.** Microsoft describes the in-place upgrade from Exchange 2019 CU14 or CU15 to Exchange SE RTM as low risk. Microsoft says older versions "should be considered permanently vulnerable"; until you migrate, keep them off the internet and isolate them in their own network segment.
- **Install every cumulative update and security update promptly (Essential Eight: patch applications).** Microsoft lists each release on the Exchange Server build numbers page. For internet-facing servers, apply fixes within 48 hours when Microsoft rates a flaw critical or a working exploit exists, and within two weeks otherwise. See the latest Exchange updates in [Current threats](current-threats-microsoft.html#collaboration).
- **Keep the Emergency Mitigation (EM) service turned on.** EM checks Microsoft every hour and applies interim mitigations, such as URL Rewrite rules, for flaws being exploited in the wild. Leave `MitigationsEnabled` set to `True`, allow outbound HTTPS to `officeclient.microsoft.com`, exclude it from TLS inspection, and test with `Test-MitigationServiceConnectivity.ps1`. EM doesn't replace security updates.
- **Run the Exchange Health Checker after every update.** `HealthChecker.ps1` checks build and update status, TLS, AMSI, certificates and known vulnerabilities, and whether Extended Protection prerequisites are met. Use `-BuildHtmlServersReport` for a report covering all servers.
- **Retire your last Exchange server once every mailbox is in Exchange Online.** If you keep a server only to manage recipients, the Exchange Management Tools (Exchange 2019 CU12 or later) can manage them with PowerShell instead. Clean up the hybrid configuration, then shut the server down; Microsoft warns not to uninstall it, because that removes directory information the tools need.
:::

### Lock down administration

::: checklist
- **Allow the Exchange admin center and remote PowerShell only from admin workstations.** Create Client Access Rules that deny the `ExchangeAdminCenter` and `RemotePowerShell` protocols except from your admin network, then add host firewall rules. Create a top-priority rule that keeps your own remote PowerShell access first; the first rule can take up to 24 hours to apply.
- **Manage Exchange with RBAC split permissions, not Domain Admins (Essential Eight: restrict administrative privileges).** When the same accounts manage Active Directory and Exchange, an Exchange compromise often leads to domain compromise. See [Active Directory](cybersecurity-microsoft-identity.html#active-directory).
- **Turn off remote PowerShell for users who don't need it.** Run `Set-User <identity> -RemotePowerShellEnabled $false` for every account that doesn't administer Exchange. All accounts have access by default; keep it for admin and service accounts and health mailboxes that need it, or you can lock yourself out.
- **Require modern authentication with MFA, then turn off Basic authentication (Essential Eight: multi-factor authentication).** Use Hybrid Modern Authentication with Microsoft Entra ID, or modern authentication with AD FS (Exchange 2019 CU13 or later, and SE). Then disable Basic authentication on the Exchange virtual directories.
- **Use the dedicated Exchange hybrid app and clean up the shared service principal.** Since 31 October 2025, Exchange Online has blocked hybrid EWS calls through the shared service principal. Run `ConfigureExchangeHybridApplication.ps1 -FullyConfigureExchangeHybridApplication`, then `-ResetFirstPartyServicePrincipalKeyCredentials` to remove old certificates. Microsoft recommends the clean-up even if you don't use free/busy sharing. If you do need free/busy, MailTips or photo sharing, install the Exchange SE update that switches hybrid calls to Microsoft Graph and add Graph permissions to the app; Microsoft says only Exchange SE mailbox servers support these features after October 2026.
- **Restrict the hybrid app to your Exchange servers' IP addresses (Conditional Access for workload identities, Workload Identities Premium).** Repeat the certificate clean-up if you rerun the Hybrid Configuration Wizard's OAuth option, because it uploads the certificate to the shared service principal again.
:::

### Harden the configuration

::: checklist
- **Keep Extended Protection turned on for every server.** It blocks authentication relay and adversary-in-the-middle attacks, and Exchange 2019 CU14 and later enable it during setup. It needs the same TLS settings on every server, no SSL offloading (SSL bridging with the same certificate works) and NTLMv2 only (`LmCompatibilityLevel` 5 recommended). Use `ExchangeExtendedProtectionManagement.ps1` to check and fix settings.
- **Keep AMSI integration on, with Microsoft Defender Antivirus as the provider.** AMSI scans HTTP requests and blocks malicious ones before Exchange processes them. Request body scanning is on by default from the August 2025 security updates. Prove it works with Microsoft's `Test-AMSI` script.
- **Apply the same TLS configuration to every Exchange server.** Follow Microsoft's Exchange Server TLS configuration best practices and set `SchUseStrongCrypto` and `SystemDefaultTlsVersions` to `1`. Restart the server after any TLS change.
- **Turn on HTTP Strict Transport Security and Download Domains for Outlook on the web.** HSTS forces browsers to use HTTPS for Outlook on the web and the admin center. Download Domains serves attachments from a separate host name, so a malicious attachment can't reach the Outlook on the web session cookie.
- **Leave serialization payload signing and P2 FROM header detection turned on.** Certificate signing of PowerShell serialization payloads has been on by default since the November 2023 security update and needs the same Auth Certificate on every server. P2 FROM detection, on by default since the November 2024 security update, flags spoofed senders.
- **Allow inbound connections to servers published through the Hybrid Agent only from the Hybrid Agent.** Host no mailboxes on those servers, and don't enable Extended Protection on their front-end EWS virtual directory.
- **Harden Windows on every Exchange server (Essential Eight: application control).** Apply Windows security baselines, the Attack Surface Reduction rule "Block Webshell creation for Servers", and App Control for Business or AppLocker. Configure Microsoft's antivirus exclusions for Exchange. See [Windows Server](hybrid-cloud-microsoft.html#windows-server).
:::

### Monitor and detect

::: checklist
- **Check which emergency mitigations are applied and blocked.** Run `Get-Mitigations.ps1` or `Get-ExchangeServer | Format-List Name,MitigationsApplied,MitigationsBlocked`. Alert on event 1008 from source "MSExchange Mitigation Service", which is logged for errors such as the service failing to reach Microsoft.
- **Alert on AMSI detections.** Blocked requests are logged in `%ExchangeInstallPath%\Logging\HttpRequestFiltering` with a `ScanResult` of `Detected`. Only malicious requests are logged, so any entry needs investigating.
- **Run endpoint detection and response on every Exchange server (Microsoft Defender for Endpoint).** EDR catches post-exploitation activity that antivirus can miss. See [Defender for Endpoint](cybersecurity-microsoft-secops.html#defender-endpoint).
- **Review admin changes and send Exchange logs to your SIEM (Microsoft Sentinel).** Use `Search-AdminAuditLog` to find changes to role assignments, Client Access Rules and mitigation settings. See [Microsoft Sentinel](cybersecurity-microsoft-secops.html#sentinel).
- **Monitor sign-ins by the dedicated Exchange hybrid app.** In the Microsoft Entra sign-in logs, review **Service principal sign-ins** for the app and investigate any from unexpected IP addresses.
:::

## Exchange Online {#exchange-online}

This checklist covers Exchange Online mailboxes, mail flow and authentication. Microsoft patches the service; you control the settings. It follows the CISA SCuBA baseline for Exchange Online. Defender for Office 365 policies are covered in [Defender for Office 365](cybersecurity-microsoft-secops.html#defender-office).

::: sources
**Sources:** [CISA M365 Secure Configuration Baseline for Exchange Online](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/exo.md) · [Enable or disable SMTP AUTH in Exchange Online](https://learn.microsoft.com/en-us/exchange/clients-and-mobile-in-exchange-online/authenticated-client-smtp-submission) · [Updated Exchange Online SMTP AUTH Basic Authentication Deprecation Timeline](https://techcommunity.microsoft.com/blog/Exchange/updated-exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835) · [Exchange Online EWS, Your Time is Almost Up](https://techcommunity.microsoft.com/blog/exchange/exchange-online-ews-your-time-is-almost-up/4492361) · [Deprecation of Basic authentication in Exchange Online](https://learn.microsoft.com/en-us/exchange/clients-and-mobile-in-exchange-online/deprecation-of-basic-authentication-exchange-online) · [Control external email forwarding and fix 5.7.520 errors](https://learn.microsoft.com/en-us/defender-office-365/outbound-spam-policies-external-email-forwarding) · [Set up DMARC to validate email in Microsoft 365](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-dmarc-configure) · [How to combat fake emails (ASD)](https://www.cyber.gov.au/business-government/protecting-devices-systems/hardening-systems-applications/email-hardening/how-to-combat-fake-emails) · [Reject Direct Send now Generally Available in Exchange Online](https://techcommunity.microsoft.com/blog/exchange/reject-direct-send-now-generally-available-in-exchange-online/4573787) · [Manage mailbox auditing](https://learn.microsoft.com/en-us/purview/audit-mailboxes) · [Learn about auditing solutions in Microsoft Purview](https://learn.microsoft.com/en-us/purview/audit-solutions-overview)
:::

### Retire legacy access

::: checklist
- **Turn off SMTP AUTH for the organisation and allow it only per mailbox.** Run `Set-TransportConfig -SmtpClientAuthenticationDisabled $true`, then `Set-CASMailbox <mailbox> -SmtpClientAuthenticationDisabled $false` for each device or app that still needs it (CISA SCuBA MS.EXO.5.1). Move those to OAuth: Microsoft plans to turn off Basic authentication for SMTP AUTH by default in existing tenants at the end of December 2026.
- **Move apps off Exchange Web Services before April 2027.** Since October 2026, EWS has been off by default (`EWSEnabled` `False`) in tenants that hadn't chosen to keep it on with an app ID allow list, and Microsoft will disable EWS permanently from 1 April 2027. If you must turn it back on, allow only named app IDs.
- **Block legacy authentication for every user (Microsoft Entra Conditional Access, Entra ID P1).** Microsoft has already removed Basic authentication for most Exchange Online protocols; a Conditional Access policy blocks any legacy client that remains. See [Microsoft Entra ID](cybersecurity-microsoft-identity.html#entra-id).
- **Turn off POP and IMAP for mailboxes that don't need them.** Run `Set-CASMailbox <mailbox> -PopEnabled $false -ImapEnabled $false`, and use `Set-CASMailboxPlan` to set the default for newly licensed mailboxes. Apps that still need them must use OAuth, because Basic authentication for POP and IMAP is already turned off.
:::

### Lock down administration

::: checklist
- **Keep Exchange admin role groups small (Essential Eight: restrict administrative privileges).** Microsoft advises putting only admins whose work affects the whole organisation in Organization Management, and using narrower groups such as Recipient Management for everyone else.
- **Make Exchange admin roles eligible, not permanent (Microsoft Entra Privileged Identity Management, Entra ID P2).** Admins activate the Exchange Administrator role with MFA and a justification only when they need it.
- **Run unattended scripts with certificate-based app-only authentication.** The Exchange Online PowerShell module supports it, so scripts don't need a service account with a stored password.
:::

### Harden the configuration

::: checklist
- **Block automatic forwarding to external recipients (outbound spam filter policy).** Set **Automatic forwarding rules** to **Off - Forwarding is disabled**, not **Automatic - System-controlled**, whose behaviour differs between tenants (CISA SCuBA MS.EXO.1.1). Allow exceptions only for named users with a separate policy.
- **Enforce SPF, DKIM and DMARC `p=reject` on every domain.** Publish SPF records that fail unapproved senders, turn on DKIM signing, then move DMARC from `p=none` through `p=quarantine` to `p=reject` while you watch reports (CISA SCuBA MS.EXO.2 to 4). ASD calls DMARC critical. Publish `v=DMARC1; p=reject;` for parked domains, and for your `*.onmicrosoft.com` domain if you don't send from it.
- **Tag mail from external senders.** Run `Set-ExternalInOutlook -Enabled $true` so Outlook shows an External label on messages from outside your organisation (CISA SCuBA MS.EXO.7.1).
- **Reject unauthenticated Direct Send that uses your domains.** Run `Set-OrganizationConfig -RejectDirectSend $true`, generally available since November 2026. First find printers and apps that use Direct Send, and give each a partner inbound connector, ideally matched on its TLS certificate.
- **Don't share calendar details or contacts with every external domain.** Check that your sharing policies don't share contact folders or calendar details with all domains (CISA SCuBA MS.EXO.6.1 and 6.2).
- **Apply the Defender for Office 365 policies.** Anti-phishing, Safe Links and Safe Attachments are covered in [Defender for Office 365](cybersecurity-microsoft-secops.html#defender-office).
:::

### Monitor and detect

::: checklist
- **Confirm mailbox auditing is on and nobody bypasses it.** `Get-OrganizationConfig | Format-List AuditDisabled` should return `False` (CISA SCuBA MS.EXO.13.1). Check accounts with `Get-MailboxAuditBypassAssociation`, because bypassed users' mailbox actions aren't logged.
- **Keep audit records long enough to investigate (Microsoft Purview Audit).** Audit (Standard) keeps records for 180 days. Audit (Premium) keeps Exchange, SharePoint, OneDrive and Entra records for one year; export to your SIEM if you need longer.
- **Alert on new inbox rules and external forwarding.** Inbox rule changes (`UpdateInboxRules`) are audited by default for owners, delegates and admins. Review the Auto forwarded messages report for users still forwarding externally.
- **Review DMARC aggregate reports.** Send them to a dedicated shared mailbox or Microsoft 365 group, and look for unknown sources sending as your domains.
:::

## SharePoint Server (on-premises) {#sharepoint-server}

This checklist covers on-premises SharePoint Server farms. Attackers have exploited internet-facing SharePoint servers to steal ASP.NET machine keys and keep access after patching, so patching alone isn't always enough. SharePoint in Microsoft 365 wasn't affected by those flaws.

::: warning
**SharePoint Server 2016 and 2019 are out of support.** Support ended on 14 July 2026, so they no longer get security updates. Move to SharePoint Server Subscription Edition or SharePoint in Microsoft 365.
:::

::: sources
**Sources:** [Ending Support in 2026](https://learn.microsoft.com/en-us/lifecycle/end-of-support/end-of-support-2026) · [SharePoint Server Subscription Edition - Microsoft Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/sharepoint-server-subscription-edition) · [Updated Product Servicing Policy for SharePoint Server Subscription Edition](https://learn.microsoft.com/en-us/sharepoint/product-servicing-policy/updated-product-servicing-policy-for-sharepoint-server-se) · [Configure AMSI integration with SharePoint Server](https://learn.microsoft.com/en-us/sharepoint/security-for-sharepoint-server/configure-amsi-integration) · [Improved ASP.NET view state security and key management](https://learn.microsoft.com/en-us/sharepoint/security-for-sharepoint-server/improved-asp-net-view-state-security-key-management) · [Customer guidance for SharePoint vulnerability CVE-2025-53770 (MSRC)](https://www.microsoft.com/en-us/msrc/blog/2025/07/customer-guidance-for-sharepoint-vulnerability-cve-2025-53770) · [Plan for least-privileged administration in SharePoint Server](https://learn.microsoft.com/en-us/sharepoint/security-for-sharepoint-server/plan-for-least-privileged-administration)
:::

### Patch and lifecycle

::: checklist
- **Run SharePoint Server Subscription Edition on every farm server.** It follows Microsoft's Modern Lifecycle Policy and gets a Public Update (PU) every month.
- **Install each monthly Public Update, then run the Configuration Wizard (Essential Eight: patch applications).** Each Subscription Edition PU is supported for one year from release, so a farm that stops patching falls out of support. For internet-facing farms, apply critical or exploited fixes within 48 hours; see [Current threats](current-threats-microsoft.html#collaboration).
- **Upgrade to Version 25H1 or later.** It adds AMSI request body scanning and automatic machine key rotation.
:::

### Lock down administration

::: checklist
- **Run each SharePoint service under its own least-privileged account.** Microsoft's least-privileged guidance gives each service account access only to what it needs. Don't use the farm account, which runs Central Administration and the timer service, for other services.
- **Don't give SharePoint service accounts sysadmin on SQL Server.** Microsoft says no SharePoint service account should hold the sysadmin role or be a local Administrator on the SQL Server host.
- **Keep the Farm Administrators group small (Essential Eight: restrict administrative privileges).** Add only the people who administer the farm, and review membership regularly.
:::

### Harden the configuration

::: checklist
- **Keep AMSI on and set request body scanning to Full Mode.** AMSI blocks malicious web requests before SharePoint processes them, and can't be turned off from the September 2025 PU. On Version 25H1 or later, choose **Full Mode** in Central Administration under **Security > AMSI Configuration** for each web application, as Microsoft recommended during active exploitation. Use Microsoft Defender Antivirus or another AMSI-capable product.
- **Keep SharePoint Server off the internet unless AMSI is on and the farm is patched.** Microsoft advises considering disconnecting servers that can't run AMSI from the internet until they're patched. If they must stay reachable, put them behind a VPN, authenticating proxy or authentication gateway.
- **Rotate ASP.NET machine keys after patching an exploited flaw or any suspected compromise.** Run `Set-SPMachineKey -WebApplication <url>` and `Update-SPMachineKey -WebApplication <url>`, or run the **Machine Key Rotation Job** from Central Administration. Then run `iisreset` on every SharePoint server.
- **Let the Machine Key Rotation Job run on schedule.** On Version 25H1 or later, and on 2016 and 2019 with the September 2025 PU, it rotates keys automatically every Sunday by default.
- **Run endpoint detection and response on every SharePoint server (Microsoft Defender for Endpoint).** Microsoft recommends it to detect and block post-exploitation activity. See [Defender for Endpoint](cybersecurity-microsoft-secops.html#defender-endpoint).
:::

### Monitor and detect

::: checklist
- **Test AMSI after every update.** Send a request containing Microsoft's `amsiscantest` test string; Microsoft Defender should block it as `Exploit:Script/SharePointEicar.A`.
- **Send Defender alerts from SharePoint servers to your SIEM (Microsoft Sentinel).** An AMSI block or Defender for Endpoint alert on a SharePoint server can be an early sign of exploitation. See [Microsoft Sentinel](cybersecurity-microsoft-secops.html#sentinel).
- **Check every farm server runs a supported build.** A server that missed a PU is both exposed and outside Microsoft support.
:::

## SharePoint Online and OneDrive {#sharepoint-online}

This checklist covers organisation-level settings in the SharePoint admin center. Site settings can only be the same as or more restrictive than these, and OneDrive can be more restrictive than SharePoint but not more permissive. It follows the CISA SCuBA baseline for SharePoint Online and OneDrive.

::: sources
**Sources:** [CISA M365 Secure Configuration Baseline for SharePoint Online and OneDrive](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/sharepoint.md) · [Manage sharing settings for SharePoint and OneDrive in Microsoft 365](https://learn.microsoft.com/en-us/sharepoint/turn-external-sharing-on-or-off) · [Control access from unmanaged devices](https://learn.microsoft.com/en-us/sharepoint/control-access-from-unmanaged-devices) · [Allow syncing only on computers joined to specific domains](https://learn.microsoft.com/en-us/sharepoint/allow-syncing-only-on-specific-domains) · [Use sensitivity labels to protect collaborative workspaces (groups and sites)](https://learn.microsoft.com/en-us/purview/sensitivity-labels-teams-groups-sites) · [SharePoint Advanced Management overview](https://learn.microsoft.com/en-us/sharepoint/advanced-management) · [Prerequisites for SharePoint Advanced Management](https://learn.microsoft.com/en-us/sharepoint/sharepoint-advanced-management-prerequisites) · [Secure & Governed Data Foundation for Microsoft Copilot - Foundational Deployment Guidance](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-blueprint-oversharing) · [Migrating from IDCRL authentication to modern authentication in SharePoint](https://devblogs.microsoft.com/microsoft365dev/migrating-from-idcrl-authentication-to-modern-authentication-in-sharepoint/)
:::

### Set the sharing baseline

::: checklist
- **Limit external sharing to Existing guests or Only people in your organization.** Set both the SharePoint and OneDrive levels in **Policies > Sharing** (CISA SCuBA MS.SHAREPOINT.1.1 and 1.2). Open individual sites to **New and existing guests** only when a project needs it.
- **Make Specific people and View the default link type and permission.** Under **File and folder links**, choose **Specific people** and View as the default (CISA SCuBA MS.SHAREPOINT.2.1 and 2.2).
- **If you allow Anyone links, make them expire within 30 days and view only.** Set link expiration and link permissions under the advanced settings for Anyone links (CISA SCuBA MS.SHAREPOINT.3.1 and 3.2). Unmanaged-device policies don't apply to Anyone links, so turn them off for sites that use those policies.
- **Limit external sharing to approved domains or security groups.** Use **Limit external sharing by domain** and **Allow only users in specific security groups to share externally** (CISA SCuBA MS.SHAREPOINT.1.3).
- **Make guest access expire and verification codes reauthenticate.** Set **Guest access to a site or OneDrive will expire automatically after this many days**, and set **People who use a verification code must reauthenticate after this many days** to 30 or less (CISA SCuBA MS.SHAREPOINT.3.3). With Microsoft Entra B2B integration, the Entra one-time passcode setting applies instead.
:::

### Lock down administration

::: checklist
- **Make SharePoint admin roles eligible, not permanent (Microsoft Entra Privileged Identity Management, Entra ID P2).** This covers SharePoint Administrator and SharePoint Advanced Management Administrator, which can also remove permissions from content at scale (Essential Eight: restrict administrative privileges).
- **Control who can invite guests in Microsoft Entra external collaboration settings.** These settings always apply to site sharing, and to file and folder sharing when Entra B2B integration is on. Review them alongside SharePoint's sharing settings.
- **Restrict who can create sites (SharePoint Advanced Management Plan 1 add-on).** Limit OneDrive and SharePoint site creation to security groups, and restrict which non-Microsoft apps can create sites. Microsoft lists restricted site creation as needing the Plan 1 add-on, even when you get other SharePoint Advanced Management features with Copilot.
:::

### Harden the configuration

::: checklist
- **Limit or block access from unmanaged devices (Microsoft Entra Conditional Access, Entra ID P1).** In **Access control > Unmanaged devices**, choose **Allow limited, web-only access** or **Block access**. Limited access means browser only, with no download, print or sync. Devices that aren't hybrid joined or compliant in Intune count as unmanaged.
- **Block apps that don't use modern authentication.** In **Access control**, set **Apps that don't use modern authentication** to **Block access**. Otherwise older apps can bypass your device-based policies. Microsoft has also blocked the legacy IDCRL sign-in method for SharePoint and OneDrive since 1 May 2026, so move any scripts or apps that still use it to OAuth.
- **Allow OneDrive sync only on managed devices.** For domain-joined PCs, turn on **Allow syncing only on computers joined to specific domains** with your Active Directory domain GUIDs. For devices joined only to Microsoft Entra, use a Conditional Access policy that requires a compliant device; see [Intune](end-user-computing-microsoft.html#intune).
- **Apply sensitivity labels to sensitive sites and teams (Microsoft Purview).** Container labels can set privacy, guest access, external sharing and unmanaged-device access for each site. Enable label support for groups and sites in Microsoft Entra first. Labels can let site owners change sharing settings, so only configure options you want owners to control.
- **Reduce oversharing before you roll out Microsoft Copilot (SharePoint Advanced Management).** Use restricted content discovery to keep high-risk sites out of Copilot and organisation-wide search, and restricted access control to limit a site to named groups.
:::

### Monitor and detect

::: checklist
- **Run data access governance reports to find overshared sites (SharePoint Advanced Management).** Permission state, sharing links and "Everyone except external users" reports show where content is broadly exposed. Start site access reviews so site owners fix what they find.
- **Search the audit log for sharing and access activity (Microsoft Purview Audit).** Watch for spikes in Anyone links or external sharing from a single account.
- **Act on sensitivity label mismatch alerts.** SharePoint records **Detected document sensitivity mismatch** when someone uploads a document with a higher-priority label than the site's label.
- **Find and clean up inactive sites (SharePoint Advanced Management).** Inactive site policies notify owners, which reduces forgotten content that Copilot and search can still reach.
:::

## Microsoft Teams {#teams}

This checklist covers Teams organisation settings and policies in the Teams admin center, Teams Phone calling restrictions and Teams Rooms devices. Meeting policies set defaults that organisers can change in **Meeting options**, so enforce sensitive settings with templates or labels where you need to. It follows the CISA SCuBA baseline for Teams.

::: sources
**Sources:** [CISA M365 Secure Configuration Baseline for Teams](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/teams.md) · [Manage external meetings and chat with people and organizations using Microsoft identities](https://learn.microsoft.com/en-us/microsoftteams/trusted-organizations-external-meetings-chat) · [Guest access in Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/guest-access) · [Manage lobby options in Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/who-can-bypass-meeting-lobby) · [Manage your apps in the Microsoft Teams admin center](https://learn.microsoft.com/en-us/microsoftteams/manage-apps) · [Outbound call restrictions - Audio Conferencing & PSTN calls](https://learn.microsoft.com/en-us/microsoftteams/outbound-calling-restriction-policies) · [Microsoft Teams Rooms on Windows and Teams Android device security](https://learn.microsoft.com/en-us/microsoftteams/rooms/security) · [Microsoft Teams PSTN usage report](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/pstn-usage-report)
:::

### Control external access

::: checklist
- **Allow external access only for domains you work with.** In **Users > External access**, set **Teams and Skype for Business users in external organizations** to **Allow only specific external domains** (CISA SCuBA MS.TEAMS.2.1). The default allows every external domain.
- **Stop unmanaged Teams accounts from contacting your users.** Turn off **People in my organization can communicate with unmanaged Teams accounts**, or at least clear **External users with Teams accounts not managed by an organization can contact users in my organization** (CISA SCuBA MS.TEAMS.2.2 and 2.3).
- **Keep federation with Teams trial-only tenants blocked.** `ExternalAccessWithTrialTenants` defaults to `Blocked`; leave it there.
- **Review guests regularly (Microsoft Entra access reviews, Entra ID P2 or Entra ID Governance).** Teams guests are Microsoft Entra B2B accounts, so apply Conditional Access and MFA to them, limit who can invite with the Guest Inviter role, and schedule recurring access reviews.
- **Turn off anonymous meeting join if you don't need it.** Set **Anonymous users can join a meeting** to Off in **Meetings > Meeting settings**. While it's on, people from blocked domains can still join meetings anonymously.
:::

### Lock down administration and apps

::: checklist
- **Make Teams admin roles eligible, not permanent (Microsoft Entra Privileged Identity Management, Entra ID P2).** Use the Teams Administrator role, not Global Administrator, for Teams admin center work (Essential Eight: restrict administrative privileges).
- **Block third-party and custom apps unless you've approved them.** In **Manage apps > Org-wide app settings**, turn off **Third-party apps** and, for custom apps, **Let users install and use available apps by default** (CISA SCuBA MS.TEAMS.5.2 and 5.3). Then make approved apps available to named users or groups with app centric management.
- **Check an app's certification before you allow it.** The app's **Security and Compliance** tab shows Microsoft 365 certification and publisher attestation.
- **Turn off channel email unless you need it.** Set **Users can send emails to a channel email address** to Off (CISA SCuBA MS.TEAMS.4.1).
:::

### Harden meetings and calling

::: checklist
- **Don't let anonymous users or dial-in callers start meetings.** Leave **Anonymous users and dial-in callers can start a meeting** Off, which is the default and Microsoft's recommendation (CISA SCuBA MS.TEAMS.1.2).
- **Make external and anonymous participants wait in the lobby.** Set **Who can bypass the lobby** to **People in my org**, and leave **People dialing in can bypass the lobby** Off (CISA SCuBA MS.TEAMS.1.3 to 1.5). For sensitive meetings, use **Only organizers and co-organizers** and enforce it with a meeting template or sensitivity label (Teams Premium).
- **Stop external participants from controlling shared screens.** Turn off **External participants can give or request control** (CISA SCuBA MS.TEAMS.1.1).
- **Restrict PSTN calls and meeting dial-out to domestic numbers by default (Teams Phone).** Both are allowed to international numbers by default. Assign the `DialoutCPCandPSTNDomestic` policy with `Grant-CsDialoutPolicy -PolicyName DialoutCPCandPSTNDomestic -Global`, then grant international calling only to users who need it. This limits the bill if an account is misused.
:::

### Secure Teams Rooms and devices

::: checklist
- **Protect each Teams Rooms resource account with Conditional Access and Intune compliance (Entra ID P1).** Room accounts can't use interactive MFA, so use Microsoft's supported Conditional Access and compliance policies instead. Microsoft recommends cloud-only resource accounts. See [Intune](end-user-computing-microsoft.html#intune).
- **Change the default Admin password on every Teams Rooms on Windows device.** Manage it with Windows LAPS. Don't give the local Skype account admin rights or change its settings, or the room won't sign in.
- **Change the local admin password on Teams Android devices with a Teams admin center configuration profile.** Manage their firmware updates from the Teams admin center too.
- **Put Teams Rooms devices in an isolated network segment with direct internet access.** They don't need the internal LAN, so a compromised LAN gives attackers less reach. Use a wired connection where you can.
- **Leave Microsoft Defender on and onboard rooms to Defender for Endpoint (Teams Rooms Pro).** Use Defender for reporting, but don't apply protection rules that change device configuration. Let Teams Rooms install Windows updates itself overnight.
:::

### Monitor and detect

::: checklist
- **Review the PSTN usage report for unexpected international calls.** Find it in **Analytics & reports > Usage reports**. Calling Plan records show whether each call was domestic or international, its destination and its charge; export to CSV for your SIEM.
- **Search the audit log for changes to external access, meeting and app settings (Microsoft Purview Audit).** A loosened external access or app setting can be an early sign of a compromised admin account.
- **Let your security team block malicious external domains (Defender for Office 365 Plan 1 or Plan 2).** Turn on **Allow my security team to manage blocked domains** (in public preview) so Security Administrators can block Teams domains from the Tenant Allow/Block List.
:::
