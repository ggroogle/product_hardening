# Fact-check: collaboration-microsoft.md

Checked 2026-12-12 against live Microsoft Learn, Exchange Team blog, MSRC, cyber.gov.au and CISA ScubaGear pages. About 140 specific claims checked. 12 edits made (10 text corrections or clarifications, 2 source links added). No headings, anchors, front matter or internal links changed.

## Changes

1. **Exchange Server > Patch and lifecycle, "Run Exchange Server Subscription Edition"**
   - Old: "...in-place upgrade from Exchange 2019 CU14 or CU15 to Exchange SE as low risk."
   - New: "...to Exchange SE RTM as low risk."
   - Reason: Microsoft's "low risk" article covers 2019 CU14/CU15 to SE **RTM**. Exchange SE CU1 shipped on 10 December 2026, and I found nothing from Microsoft that applies the "low risk" statement to CU1.
   - Evidence: https://techcommunity.microsoft.com/blog/exchange/reminder-exchange-2016-and-2019-esu-program-ends-in-october-2026/4539033 (links "Why 'in-place upgrade'... is low risk": "Exchange 2019 CU14/CU15 to Exchange SE RTM ... low risk"); https://learn.microsoft.com/en-us/exchange/new-features/build-numbers-and-release-dates (SE CU1, 10 Dec 2026)

2. **Exchange Server > Lock down administration, "Turn off remote PowerShell"**
   - Old: "Run `Set-User <identity> -RemotePowerShellEnabled $false` for every account that doesn't administer Exchange."
   - New: same, plus "All accounts have access by default; keep it for admin and service accounts and health mailboxes that need it, or you can lock yourself out."
   - Reason: The cmdlet and parameter are correct (verified, as the writer asked). Microsoft warns that bulk-disabling can lock out admins, service accounts and health monitoring mailboxes. Added the source to the Sources line.
   - Evidence: https://learn.microsoft.com/en-us/powershell/exchange/control-remote-powershell-access-to-exchange-servers

3. **Exchange Server > Lock down administration, "Use the dedicated Exchange hybrid app"** (added omission)
   - Added: "If you do need free/busy, MailTips or photo sharing, install the Exchange SE update that switches hybrid calls to Microsoft Graph and add Graph permissions to the app; Microsoft says only Exchange SE mailbox servers support these features after October 2026."
   - Reason: This is the second hybrid deadline, and it has already passed. A reader on 2019 with rich coexistence would otherwise miss it.
   - Evidence: https://techcommunity.microsoft.com/blog/exchange/exchange-server-security-changes-for-hybrid-deployments/4396833 ("switch your hybrid to using Graph API ... before October 2026"; "after October 2026, only Exchange SE on-premises mailbox servers..."); https://learn.microsoft.com/en-us/exchange/hybrid-deployment/deploy-dedicated-hybrid-app (Graph workflow needs SE May 2026 HU)

4. **Exchange Online > Retire legacy access, EWS bullet**
   - Old: "...in tenants that hadn't set an app ID allow list,"
   - New: "...in tenants that hadn't chosen to keep it on with an app ID allow list,"
   - Reason: The automatic change affected tenants where `EWSEnabled` was still Null. Tenants were excluded only if they had **both** set `EWSEnabled=True` and configured an allow list. Just having a list wasn't enough.
   - Evidence: https://techcommunity.microsoft.com/blog/exchange/exchange-online-ews-your-time-is-almost-up/4492361

5. **Exchange Online > Retire legacy access, POP and IMAP bullet**
   - Old: "...set the default for new mailboxes. Microsoft recommends moving away from these protocols."
   - New: "...set the default for newly licensed mailboxes. Apps that still need them must use OAuth, because Basic authentication for POP and IMAP is already turned off."
   - Reason: The cited source doesn't say Microsoft recommends moving away from POP and IMAP. It says Basic auth was removed and apps must use OAuth 2.0 or Graph. `Set-CASMailboxPlan -PopEnabled/-ImapEnabled` is valid (verified, as the writer asked). CAS mailbox plans apply when a user is licensed.
   - Evidence: https://learn.microsoft.com/en-us/exchange/clients-and-mobile-in-exchange-online/deprecation-of-basic-authentication-exchange-online; https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/set-casmailboxplan

6. **SharePoint Server > Harden the configuration, "Keep SharePoint Server off the internet..."**
   - Old: "Microsoft's guidance is to disconnect servers that can't run AMSI until they're patched."
   - New: "Microsoft advises considering disconnecting servers that can't run AMSI from the internet until they're patched."
   - Reason: Overstated. MSRC says "we recommend you **consider** disconnecting your server from the Internet".
   - Evidence: https://www.microsoft.com/en-us/msrc/blog/2025/07/customer-guidance-for-sharepoint-vulnerability-cve-2025-53770

7. **SharePoint Online > Lock down administration, "Restrict who can create sites"**
   - Old: "(SharePoint Advanced Management)" heading, with "(this needs the ... Plan 1 add-on)" attached only to the apps clause.
   - New: licence "(SharePoint Advanced Management Plan 1 add-on)" in the bold heading, and the body says restricted site creation needs Plan 1 even when other SAM features come with Copilot.
   - Reason: Microsoft lists "restricted site creation" as a Plan 1 feature. The old wording implied that only the apps restriction needed Plan 1.
   - Evidence: https://learn.microsoft.com/en-us/sharepoint/sharepoint-advanced-management-prerequisites

8. **Licensing and add-ons table, SharePoint Advanced Management row**
   - Added: "Restricted site creation needs the Plan 1 add-on".
   - Reason and evidence: same as change 7.

9. **SharePoint Online > Harden the configuration, "Block apps that don't use modern authentication"**
   - Added: "Microsoft has also blocked the legacy IDCRL sign-in method for SharePoint and OneDrive since 1 May 2026, so move any scripts or apps that still use it to OAuth." Added the source to the Sources line.
   - Reason: Important current change, and it makes the bullet accurate as of December 2026.
   - Evidence: https://devblogs.microsoft.com/microsoft365dev/migrating-from-idcrl-authentication-to-modern-authentication-in-sharepoint/ (blocked by default 16 Feb 2026, fully enforced 1 May 2026, "cannot be re-enabled")

10. **Teams > Secure Teams Rooms and devices**
    - Old: "Put Teams Rooms and Teams phones in an isolated network segment..."
    - New: "Put Teams Rooms devices in an isolated network segment..."
    - Reason: The cited Microsoft page gives the isolated-segment advice for Teams Rooms only, not Teams phones.
    - Evidence: https://learn.microsoft.com/en-us/microsoftteams/rooms/security

11. **Sources added (2):** "Control remote PowerShell access to Exchange servers" (Exchange Server) and "Migrating from IDCRL authentication to modern authentication in SharePoint" (SharePoint Online). They support changes 2 and 9.

## Claims confirmed (no change)

### Exchange Server
- Exchange 2016/2019 support ended 14 Oct 2025. The Period 2 ESU ended October 2026, final updates shipped 13 Oct 2026, and there will be no further updates (Reminder blog, build numbers page).
- "should be considered permanently vulnerable" is verbatim on the build numbers page.
- "under imminent threat": NSA/CISA/ASD's ACSC/Canadian Cyber Centre joint guidance, October 2025. Its EOL advice is to keep the server off the internet and consider a dedicated network segment, which matches the bullet.
- The 48-hour / two-week patch timeframes match the E8 ML1 "online services" requirements.
- EM service: checks hourly, `officeclient.microsoft.com` on 443, exclude from SSL inspection, `MitigationsEnabled` defaults True, `Test-MitigationServiceConnectivity.ps1`, `Get-Mitigations.ps1`, `Get-ExchangeServer | fl Name,MitigationsApplied,MitigationsBlocked`, event 1008 from source "MSExchange Mitigation Service" for errors, URL Rewrite mitigations, and "isn't a replacement for Exchange SUs" are all on the EM page.
- HealthChecker has TLS, AMSI, certificate and vulnerability checks and `-BuildHtmlServersReport`. The EP page recommends it for checking EP prerequisites.
- Management Tools from 2019 CU12 or later; "DO NOT uninstall the last server"; clean up hybrid, then shut down.
- Client Access Rules: `ExchangeAdminCenter`/`RemotePowerShell` protocols, a top-priority rule to preserve remote PowerShell, first rule up to 24 hours (2019/SE only). ASD recommends restricting the admin centre and remote PowerShell to admin workstations plus host firewall rules.
- RBAC split permissions instead of Domain Admins ("an Exchange compromise often leads to domain compromise") is in the ASD guidance.
- Modern auth with AD FS from 2019 CU13, HMA, then disable Basic auth: ASD guidance.
- Dedicated hybrid app: shared SP EWS permanently blocked since 31 Oct 2025; `-FullyConfigureExchangeHybridApplication`; `-ResetFirstPartyServicePrincipalKeyCredentials`; rerunning the HCW OAuth option re-uploads the cert; CA for workload identities needs Workload Identities Premium; monitor via Service principal sign-ins. The clean-up is "strongly recommended" for other hybrid customers.
- Extended Protection: on by default from 2019 CU14 setup; consistent TLS; no SSL offloading; SSL bridging with the same cert; `LmCompatibilityLevel` 5 recommended; `ExchangeExtendedProtectionManagement.ps1`; Hybrid Agent servers: no EP on front-end EWS, firewall inbound to Hybrid Agent only, no mailboxes.
- `SchUseStrongCrypto` and `SystemDefaultTlsVersions` = 1; restart after TLS change (EP page, ASD).
- AMSI body scanning is on by default from the August 2025 SU. Detections are logged in `%ExchangeInstallPath%\Logging\HttpRequestFiltering` with `ScanResult` `Detected`, and only malicious requests are logged. Test-AMSI script exists.
- HSTS and Download Domains descriptions; serialization signing on by default since Nov 2023 SU, needing the same Auth Certificate; P2 FROM detection on by default since Nov 2024 SU (ASD guidance).
- ASR rule "Block Webshell creation for Servers", App Control for Business/AppLocker, security baselines, AV exclusions (ASD guidance).
- `Search-AdminAuditLog` for admin actions (EM page).

### Exchange Online
- SMTP AUTH Basic auth will be disabled by default for existing tenants at the end of December 2026, and admins can re-enable it (Exchange Team blog, 27 Jan 2026).
- `Set-TransportConfig -SmtpClientAuthenticationDisabled` and `Set-CASMailbox -SmtpClientAuthenticationDisabled` are valid.
- EWS: blocking started 1 Oct 2026 and the final shutdown is 1 Apr 2027.
- Reject Direct Send: GA on 16 Nov 2026; `Set-OrganizationConfig -RejectDirectSend $true`; partner connector matched on TLS cert recommended.
- Forwarding: "Automatic - System-controlled" behaviour differs by tenant; Off/On values. Auto forwarded messages report exists.
- DMARC: none → quarantine → reject; `v=DMARC1; p=reject;` for parked domains and an unused `*.onmicrosoft.com`; reports to a specific mailbox or M365 Group. ASD: "DMARC is critical".
- Mailbox auditing: `AuditDisabled` False; bypass association; UpdateInboxRules audited by default for Owner, Delegate and Admin.
- Audit (Standard) keeps records for 180 days. Audit (Premium) keeps Entra, Exchange, OneDrive and SharePoint records for one year.
- Exchange Online guidance that only org-wide admins belong in Organization Management.
- SCuBA IDs: MS.EXO.1.1, 2.2/3.1/4.x, 5.1, 6.1, 6.2, 7.1, 13.1 match their policy statements.

### SharePoint Server
- SharePoint Server 2016/2019 ended support on 14 July 2026, with no ESU programme found. SE follows the Modern Lifecycle Policy and gets monthly PUs, each supported for one year.
- AMSI: request body scanning arrived in Version 25H1; Off/Balanced/Full modes (Balanced is default); Central Administration > Security > AMSI Configuration; mandatory from the September 2025 PU.
- Machine keys: `Set-SPMachineKey`/`Update-SPMachineKey`, then iisreset; Machine Key Rotation Job runs weekly on Sunday (SE 25H1 and 2016/2019 with the Sept 2025 PU).
- MSRC recommended Full Mode, Defender for Endpoint, and machine key rotation. SharePoint Online was not affected.
- `amsiscantest` test string is detected as `Exploit:Script/SharePointEicar.A`.
- No SharePoint service account should have sysadmin, or be local Administrator on the SQL host.

### SharePoint Online and OneDrive
- Policies > Sharing. A site can't be more permissive than the org; OneDrive can't be more permissive than SharePoint. Setting names (limit by domain, security groups, guest expiry, verification-code reauth, Entra B2B override, Specific people / View, Anyone link expiry and view-only) are correct.
- SCuBA MS.SHAREPOINT.1.1–1.3, 2.1, 2.2, 3.1–3.3 match.
- Unmanaged devices: Access control > Unmanaged devices; "Allow limited, web-only access" means no download, print or sync; unmanaged = not hybrid joined or compliant in Intune; Anyone links aren't affected; legacy-app blocking recommended.
- Sync restricted to AD domain GUIDs; for Entra-joined-only devices use Conditional Access.
- Container labels (privacy, external sharing, unmanaged devices, owner-delegation caveat; enable in Entra first); "Detected document sensitivity mismatch" audit event.
- SAM licensing (Copilot licence, Plan 1, or E7); SAM Administrator role can remove permissions at scale; RCD keeps sites out of org-wide search and Copilot; RAC; DAG reports (permission state, sharing links, EEEU); site access reviews; inactive site policies.

### Teams
- External access defaults to all domains; "Allow only specific external domains"; unmanaged Teams account setting names; `ExternalAccessWithTrialTenants` defaults to Blocked; blocked-domain users can still join anonymously.
- "Allow my security team to manage blocked domains" is in public preview and needs Defender for Office 365 P1/P2.
- Lobby: "Anonymous users and dial-in callers can start a meeting" is Off by default and recommended Off; "Who can bypass the lobby"; dial-in bypass is Off by default; templates and labels need Teams Premium; "Anonymous users can join a meeting" is under Meetings > Meeting settings.
- Apps: Org-wide app settings (Third-party apps; custom apps "Let users install and use available apps by default"); app centric management; Security and Compliance tab.
- SCuBA MS.TEAMS.1.1–1.5, 2.1–2.3, 4.1 and 5.2/5.3 match. "Users can send emails to a channel email address" is the correct setting.
- Outbound calling: international allowed by default; `Grant-CsDialoutPolicy -PolicyName DialoutCPCandPSTNDomestic -Global` is valid.
- Teams Rooms: no interactive MFA, so use CA plus Intune compliance; cloud-only resource account recommended; change the default "Admin" password; LAPS; don't edit the Skype account; Android admin password via configuration profile; firmware via TAC; wired network; Pro includes MDE; don't apply Defender protection rules; Windows updates install nightly from 2–3 am.
- PSTN usage report is under Analytics & reports > Usage reports, with domestic/international, destination dialed and cost, and CSV export.

### Licensing table and links
- Entra ID P1 is in M365 E3/E5/Business Premium; P2 is in E5; access reviews need P2 or Entra ID Governance; Workload Identities Premium; Teams Rooms Pro.
- Every sources-block link resolved to a page whose title matches the link text. The cyber.gov.au PDF returns 403 to WebFetch but downloads with a browser user agent, and its content was verified.

## Not changed but worth noting
- SCuBA MS.EXO.1.1 and 7.1 instructions use remote domains and a mail flow rule, while the guide uses the outbound spam policy and `Set-ExternalInOutlook`. Both meet the stated requirement, so the citations are fine.
- The Teams admin center navigation shows as "Users > External access" in Learn but "External collaboration > External access" in the SCuBA instructions. The guide uses the Learn path.
- The PSTN usage report is now labelled "PSTN and SMS (preview) usage" in Learn.
