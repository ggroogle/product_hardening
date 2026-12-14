---
title: Exchange Server (on-premises)
vendor: microsoft
practice: collaboration
order: 40
---

On-premises Exchange Server, including servers kept only for hybrid or recipient management. ASD's ACSC, CISA, NSA and Canada's Cyber Centre say to treat it as "under imminent threat".

::: warning
**Replace Exchange 2016 and 2019.** Support ended 14 Oct 2025; the ESU programme's final updates shipped Oct 2026 and no more will follow. Exchange Server Subscription Edition (SE) is the only supported version.
:::

## Discover

::: checklist
- **Inventory every Exchange server with its exact build, including management-only servers.** `Get-ExchangeServer | ?{$_.AdminDisplayVersion -Match "^Version 15"} | .\HealthChecker.ps1`, then `.\HealthChecker.ps1 -BuildHtmlServersReport`; or `Get-Command Exsetup.exe | ForEach-Object {$_.FileVersionInfo}` per server; `Get-ExchangeServer | Format-List Name,Edition,AdminDisplayVersion` doesn't show SUs. See [End-of-life hardware and software review](discover-end-of-life.html).
- **Find every Exchange endpoint reachable from the internet.** Firewall, NAT and reverse proxy rules for Outlook on the web, EAC, EWS, Autodiscover, MAPI and ActiveSync; Defender for Endpoint **internet facing** tag. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Triage every Exchange SU, mitigation and KEV entry the same day.** Exchange Team Blog, Security Update Guide notifications, ASD alerts; latest: [Current threats](current-threats-microsoft.html#exchange-server). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
- **Mark Exchange servers as critical assets (Microsoft Security Exposure Management).** Predefined **Exchange** classification (Medium by default): raise it.
- **Export what each server's build is exposed to.** `HealthChecker.ps1 -VulnerabilityReport` (JSON).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Azure Update Manager through Azure Arc, or Configuration Manager, for Windows, and run Exchange CUs and SUs as their own tracked process (Update Manager: free for Azure VMs; Arc servers billed per server per month unless covered by Arc-enabled ESUs, Defender for Servers Plan 2, Software Assurance, a Windows Server subscription or Windows Server pay-as-you-go).** Microsoft's Exchange tools are the Exchange Update Assistant (step-by-step plan from your CU to the target) and Health Checker (`HealthChecker.ps1 -BuildHtmlServersReport` shows each server's CU, SU and outstanding manual actions). CUs are full builds installed with `Setup.exe /Mode:Upgrade` from an elevated prompt, front-end servers first. Patch Windows too: OS flaws join Exchange attack chains. See [Server, IIS and .NET patching](patch-server-iis-net.html). (E8: patch applications)
- **Patch exploited flaws in hours, not weeks.** Keep the Emergency Mitigation (EM) service on (`Set-OrganizationConfig -MitigationsEnabled $true`; outbound HTTPS to `officeclient.microsoft.com`, excluded from TLS inspection; test with `Test-MitigationServiceConnectivity.ps1`): it checks hourly and applies URL Rewrite, service or app pool mitigations, which don't replace the SU. Pre-approve the emergency change, then install the SU on front-end servers first and DAG members one at a time in maintenance mode, and rerun Health Checker. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Run Exchange Server SE on every Exchange server.** In-place upgrade from 2019 CU14 or CU15 to SE RTM (low risk, per Microsoft). Older versions "should be considered permanently vulnerable": until migrated, keep them off the internet in an isolated segment.
- **Install every CU and SU promptly.** Internet-facing: within 48 hours if critical or an exploit exists, otherwise two weeks. Releases: Exchange Server build numbers page; latest in [Current threats](current-threats-microsoft.html#collaboration). (E8: patch applications)
- **Run Health Checker after every update.** `HealthChecker.ps1`; `-BuildHtmlServersReport` for all servers. Covers build, TLS, AMSI, certificates, known vulnerabilities and Extended Protection prerequisites.
- **Retire the last Exchange server once every mailbox is in Exchange Online.** Manage recipients with the Exchange Management Tools (2019 CU12+). Clean up the hybrid configuration, then shut it down. Don't uninstall: that removes directory information the tools need.
- **Patch DAG members one at a time in maintenance mode.** `StartDagServerMaintenance.ps1`, `Set-ServerComponentState <server> -Component ServerWideOffline -State Inactive -Requester Maintenance`; afterwards `StopDagServerMaintenance.ps1`. See [Patch and config automation](patch-automation.html).
:::

## Harden

### Admin access

::: checklist
- **Allow EAC and remote PowerShell only from admin workstations (Client Access Rules).** Deny `ExchangeAdminCenter` and `RemotePowerShell` except from the admin network; add host firewall rules. Create a top-priority rule keeping your own remote PowerShell access first; the first rule can take up to 24 hours to apply.
- **Manage Exchange with RBAC split permissions, not Domain Admins.** Shared AD and Exchange admins turn an Exchange compromise into domain compromise. See [Active Directory](microsoft-active-directory.html). (E8: restrict administrative privileges)
- **Disable remote PowerShell for non-admins.** `Set-User <identity> -RemotePowerShellEnabled $false`. On for all accounts by default; keep it for admin and service accounts and health mailboxes that need it, or you lock yourself out.
- **Require modern authentication with MFA, then disable Basic auth on the virtual directories.** Hybrid Modern Authentication (Microsoft Entra ID), or modern auth with AD FS (2019 CU13+, SE). (E8: multi-factor authentication)
- **Use the dedicated Exchange hybrid app; clean up the shared service principal.** `ConfigureExchangeHybridApplication.ps1 -FullyConfigureExchangeHybridApplication`, then `-ResetFirstPartyServicePrincipalKeyCredentials`, even without free/busy. Shared-principal hybrid EWS calls blocked since 31 Oct 2025. Free/busy, MailTips or photos: install the Exchange SE update that moves hybrid calls to Microsoft Graph and add Graph permissions; only Exchange SE mailbox servers support these after Oct 2026.
- **Restrict the hybrid app to your Exchange servers' IP addresses (Conditional Access for workload identities, Workload Identities Premium).** Rerunning the Hybrid Configuration Wizard's OAuth option re-uploads the certificate to the shared principal: repeat the clean-up.
:::

### Configuration

::: checklist
- **Keep Extended Protection on for every server.** Enabled at setup from 2019 CU14. Needs identical TLS settings on every server, no SSL offloading (SSL bridging with the same certificate works) and NTLMv2 only (`LmCompatibilityLevel` 5 recommended). Check and fix: `ExchangeExtendedProtectionManagement.ps1`.
- **Keep AMSI on, with Microsoft Defender Antivirus as provider.** Request body scanning on by default from the Aug 2025 SUs. Test with Microsoft's `Test-AMSI` script.
- **Apply the same TLS configuration to every server.** Microsoft's Exchange Server TLS configuration best practices; `SchUseStrongCrypto` and `SystemDefaultTlsVersions` = `1`. Restart after any TLS change.
- **Enable HSTS and Download Domains for Outlook on the web.** HSTS covers Outlook on the web and the admin center. Download Domains: CNAME and certificate name first, then `Set-OwaVirtualDirectory <vdir> -InternalDownloadHostName <host> -ExternalDownloadHostName <host>` and `Set-OrganizationConfig -EnableDownloadDomains $true`, then restart `W3SVC` and `WAS` on each server; keeps attachments away from the session cookie.
- **Leave serialization payload signing and P2 FROM header detection on.** Signing: default since the Nov 2023 SU; needs the same Auth Certificate on every server. P2 FROM detection (spoofed senders): default since the Nov 2024 SU.
- **Allow inbound to Hybrid Agent-published servers only from the Hybrid Agent.** No mailboxes on them; no Extended Protection on their front-end EWS virtual directory.
- **Harden Windows on every Exchange server.** Windows security baselines, ASR rule "Block Webshell creation for Servers", App Control for Business or AppLocker, Microsoft's Exchange antivirus exclusions. See [Windows Server](microsoft-windows-server.html). (E8: application control)
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: run Exchange Health Checker as a scheduled task (Microsoft CSS-Exchange script, free).** Re-checks each server's build, TLS, AMSI, certificates and known vulnerabilities; daily, weekly or monthly: `-ScriptUpdateOnly` first, then the run, then `-BuildHtmlServersReport` for all servers. Run it under a dedicated account in View-Only Organization Management (which also needs local Administrators). See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Re-check Extended Protection and TLS on every server after any change.** `ExchangeExtendedProtectionManagement.ps1 -ShowExtendedProtection`; then Health Checker. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Watch the Windows baseline on every Exchange server (Defender for Cloud OS baseline assessment, Defender for Servers Plan 2 through Azure Arc).** Same assessment as [Windows Server](microsoft-windows-server.html); keep Exchange's documented exclusions and settings as recorded exceptions.
:::

## Validate

::: checklist
- **Check applied and blocked emergency mitigations.** `Get-Mitigations.ps1` or `Get-ExchangeServer | Format-List Name,MitigationsApplied,MitigationsBlocked`. Alert on event 1008, source "MSExchange Mitigation Service" (errors, e.g. can't reach Microsoft).
- **Alert on AMSI detections.** `%ExchangeInstallPath%\Logging\HttpRequestFiltering`, `ScanResult` = `Detected`. Only malicious requests are logged: investigate every entry.
- **Run EDR on every Exchange server (Microsoft Defender for Endpoint).** See [Defender for Endpoint](microsoft-defender-endpoint.html).
- **Review admin changes; send Exchange logs to your SIEM (Microsoft Sentinel).** `Search-AdminAuditLog` for role assignment, Client Access Rule and mitigation setting changes. See [Microsoft Sentinel](microsoft-sentinel.html).
- **Monitor sign-ins by the dedicated hybrid app.** Microsoft Entra sign-in logs > **Service principal sign-ins**; investigate unexpected IP addresses.
- **Prove every server runs the latest SU after the window.** Run Health Checker against all servers, then `.\HealthChecker.ps1 -BuildHtmlServersReport`: each build matches the newest entry on the Exchange Server build numbers page. See [Vulnerability management as a service](validate-vmaas.html).
- **Re-validate the security posture on a schedule (Exchange Health Checker).** Compare each scheduled HTML servers report with the last: every warning closed or recorded with an owner and a date; set and record a target; track the trend.
:::

::: sources
**Sources:** [Microsoft Exchange Server Security Best Practices (NSA, CISA, ASD's ACSC, Cyber Centre)](https://www.cyber.gov.au/sites/default/files/2025-10/Microsoft_Exchange_Server_Security_Best_Practices.pdf) · [Exchange Server build numbers and release dates](https://learn.microsoft.com/en-us/exchange/new-features/build-numbers-and-release-dates) · [Reminder: Exchange 2016 and 2019 ESU Program Ends in October 2026](https://techcommunity.microsoft.com/blog/exchange/reminder-exchange-2016-and-2019-esu-program-ends-in-october-2026/4539033) · [Exchange Emergency Mitigation Service (Exchange EM Service)](https://learn.microsoft.com/en-us/exchange/plan-and-deploy/post-installation-tasks/security-best-practices/exchange-emergency-mitigation-service) · [Exchange Server support for Windows Extended Protection](https://learn.microsoft.com/en-us/exchange/plan-and-deploy/post-installation-tasks/security-best-practices/exchange-extended-protection) · [Exchange Server Download Domains feature](https://learn.microsoft.com/en-us/exchange/plan-and-deploy/post-installation-tasks/security-best-practices/exchange-download-domains) · [AMSI integration with Exchange Server](https://learn.microsoft.com/en-us/exchange/antispam-and-antimalware/amsi-integration-with-exchange) · [Client Access Rules in Exchange 2019](https://learn.microsoft.com/en-us/exchange/clients/client-access-rules/client-access-rules) · [Deploy dedicated Exchange hybrid app](https://learn.microsoft.com/en-us/exchange/hybrid-deployment/deploy-dedicated-hybrid-app) · [Exchange Server Security Changes for Hybrid Deployments](https://techcommunity.microsoft.com/blog/exchange/exchange-server-security-changes-for-hybrid-deployments/4396833) · [Manage recipients in Exchange Hybrid environments using Management tools](https://learn.microsoft.com/en-us/exchange/manage-hybrid-exchange-recipients-with-management-tools) · [HealthChecker](https://microsoft.github.io/CSS-Exchange/Diagnostics/HealthChecker/) · [Control remote PowerShell access to Exchange servers](https://learn.microsoft.com/en-us/powershell/exchange/control-remote-powershell-access-to-exchange-servers)
· [Investigate devices: internet-facing devices](https://learn.microsoft.com/en-us/defender-endpoint/investigate-machines) · [Exchange Team Blog](https://techcommunity.microsoft.com/category/exchange/blog/exchange) · [Technical security notifications (MSRC)](https://www.microsoft.com/en-us/msrc/technical-security-notifications) · [Sign up for alerts (ASD)](https://www.cyber.gov.au/sign-up-for-alerts) · [Predefined classifications (Microsoft Security Exposure Management)](https://learn.microsoft.com/en-us/security-exposure-management/predefined-classification-rules-and-levels) · [Manage database availability groups: performing maintenance on DAG members](https://learn.microsoft.com/en-us/exchange/high-availability/manage-ha/manage-dags) · [Essential Eight maturity model (ASD)](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ExchangeExtendedProtectionManagement](https://microsoft.github.io/CSS-Exchange/Security/ExchangeExtendedProtectionManagement/)
· [Exchange Server update FAQ](https://learn.microsoft.com/en-us/exchange/plan-and-deploy/post-installation-tasks/security-best-practices/exchange-server-update-faq) · [Upgrade Exchange to the latest Cumulative Update](https://learn.microsoft.com/en-us/exchange/plan-and-deploy/install-cumulative-updates) · [Azure Update Manager overview](https://learn.microsoft.com/en-us/azure/update-manager/overview) · [Introduction to software updates (Configuration Manager)](https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction) · [Guidelines for system management (ISM December 2026, ASD)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management)
· [Exchange Health Checker (CSS-Exchange)](https://microsoft.github.io/CSS-Exchange/Diagnostics/HealthChecker/) · [Run Health Checker as a scheduled task (CSS-Exchange)](https://microsoft.github.io/CSS-Exchange/Diagnostics/HealthChecker/RunHCViaSchedTask/) · [Review and remediate OS misconfigurations in Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/apply-security-baseline) · [Azure Update Manager FAQ](https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq)
:::
