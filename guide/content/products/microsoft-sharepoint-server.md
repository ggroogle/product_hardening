---
title: SharePoint Server (on-premises)
vendor: microsoft
practice: collaboration
order: 42
---

On-premises SharePoint Server farms. Attackers have stolen ASP.NET machine keys from internet-facing servers to keep access after patching; SharePoint in Microsoft 365 wasn't affected.

::: warning
**Replace SharePoint Server 2016 and 2019.** Support ended 14 Jul 2026; no more security updates. Move to SharePoint Server Subscription Edition or SharePoint in Microsoft 365.
:::

## Discover

::: checklist
- **Inventory every farm, server and installed patch level.** `Get-SPServer`; `Get-SPProduct -Local` on each server; Central Administration **Upgrade and Migration**. See [End-of-life hardware and software review](discover-end-of-life.html).
- **Find web applications published outside your network.** `Get-SPAlternateURL -Zone Internet` and `-Zone Extranet`; match against firewall and reverse proxy rules. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Triage each PU and KEV entry the same day.** SharePoint updates page (Subscription Edition update history), Security Update Guide notifications, ASD alerts; latest: [Current threats](current-threats-microsoft.html#sharepoint-server). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
- **Mark SharePoint servers as critical assets (Microsoft Security Exposure Management).** Predefined **SharePoint Server** classification (Medium by default): raise internet-facing farms.
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Azure Update Manager through Azure Arc, or Configuration Manager, to deliver each Public Update, then run the Configuration Wizard on every server (free for Azure VMs; Arc servers billed per server per month unless covered by Arc-enabled ESUs, Defender for Servers Plan 2, Software Assurance, a Windows Server subscription or Windows Server pay-as-you-go).** SharePoint Server supports automatic updates through WSUS, Windows Update and Microsoft Update, but they only copy the binaries: the farm isn't updated until the Configuration Wizard or `psconfig` runs on each server. Track farm-wide status in Central Administration **Upgrade and Migration** (**Patch Deployment State**). See [Server, IIS and .NET patching](patch-server-iis-net.html). (E8: patch applications)
- **Patch exploited flaws in hours, not weeks.** AMSI integration (mandatory from the September 2025 PU; request body scanning on Subscription Edition Version 25H1+, Balanced by default, Full Mode for all endpoints) blocks malicious requests before the fix, so keep Microsoft Defender signatures current. Pre-approve the emergency change, then install the PU through the platform, run the Configuration Wizard, rotate machine keys and `iisreset`. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Run SharePoint Server Subscription Edition on every farm server.** Modern Lifecycle Policy; a Public Update (PU) every month.
- **Install each monthly PU, then run the Configuration Wizard.** Each Subscription Edition PU is supported for one year from release: a farm that stops patching falls out of support. Internet-facing: critical or exploited fixes within 48 hours; see [Current threats](current-threats-microsoft.html#collaboration). (E8: patch applications)
- **Upgrade to Version 25H1 or later.** Adds AMSI request body scanning and automatic machine key rotation.
- **Patch highly available farms with zero downtime patching.** Microsoft's ZDP steps, one server at a time out of the load balancer; needs a highly available farm (MinRole optional). See [Patch and config automation](patch-automation.html).
- **Back up the farm before each PU.** `Backup-SPFarm -Directory <folder> -BackupMethod Full`.
:::

## Harden

### Admin access

::: checklist
- **Run each SharePoint service under its own least-privileged account.** Don't use the farm account (runs Central Administration and the timer service) for other services.
- **Don't give SharePoint service accounts sysadmin on SQL Server.** No sysadmin role and no local Administrator on the SQL Server host.
- **Keep the Farm Administrators group small.** Only people who administer the farm; review membership regularly. (E8: restrict administrative privileges)
:::

### Configuration

::: checklist
- **Keep AMSI on; set request body scanning to Full Mode.** AMSI can't be turned off from the Sep 2025 PU. Version 25H1+: Central Administration > **Security > AMSI Configuration** > **Full Mode** for each web application (Microsoft's advice during active exploitation). Provider: Microsoft Defender Antivirus or another AMSI-capable product.
- **Keep SharePoint Server off the internet unless AMSI is on and the farm is patched.** Microsoft: consider disconnecting servers that can't run AMSI until patched. If they must stay reachable: VPN, authenticating proxy or authentication gateway.
- **Rotate ASP.NET machine keys after patching an exploited flaw or any suspected compromise.** `Set-SPMachineKey -WebApplication <url>` then `Update-SPMachineKey -WebApplication <url>`, or the **Machine Key Rotation Job** in Central Administration; then `iisreset` on every SharePoint server.
- **Let the Machine Key Rotation Job run on schedule.** Rotates keys every Sunday by default on Version 25H1+, and on 2016 and 2019 with the Sep 2025 PU.
- **Run EDR on every SharePoint server (Microsoft Defender for Endpoint).** See [Defender for Endpoint](microsoft-defender-endpoint.html).
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: keep SharePoint Health Analyzer rules enabled and scheduled (built in).** Each rule runs hourly, daily, weekly or monthly (scope: all servers or any server), including **Antimalware Scan Interface (AMSI) protection may not be working**; **Central Administration > Monitoring > Health Analyzer > Review rule definitions**: don't disable security rules, and act on every report. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Re-check AMSI mode and machine key rotation after every PU.** Central Administration **Security > AMSI Configuration** = **Full Mode**; **Machine Key Rotation Job** ran on schedule. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Watch the Windows baseline on every farm server (Defender for Cloud OS baseline assessment, Defender for Servers Plan 2 through Azure Arc).** Same assessment as [Windows Server](microsoft-windows-server.html).
- **Track changes to farm server files, services and registry (Azure Change Tracking and Inventory through Azure Arc).** Included with Windows Server Management enabled by Azure Arc (Software Assurance or pay-as-you-go); needs a Log Analytics workspace. Investigate any change outside a PU or approved change.
:::

## Validate

::: checklist
- **Test AMSI after every update.** Send a request with Microsoft's `amsiscantest` string; Microsoft Defender should block it as `Exploit:Script/SharePointEicar.A`.
- **Send Defender alerts from SharePoint servers to your SIEM (Microsoft Sentinel).** Treat AMSI blocks and Defender for Endpoint alerts as possible early exploitation. See [Microsoft Sentinel](microsoft-sentinel.html).
- **Check every farm server runs a supported build.** A server that missed a PU is exposed and outside Microsoft support.
- **Prove every server is on the same, current build.** `Get-SPProduct -Local` on each server; Central Administration **Upgrade and Migration** > **Check product and patch installation status**. See [Vulnerability management as a service](validate-vmaas.html).
- **Test-restore the farm backup to an isolated test farm on a schedule.** `Restore-SPFarm -Directory <folder>` on a test farm at the same build; a backup restores only to the same version. See [Backup, restore and DR testing](validate-backup-dr.html). (E8: regular backups)
- **Re-validate the security posture on a schedule (SharePoint Health Analyzer, Defender for Cloud).** Open Health Analyzer reports, AMSI test result and each server's OS baseline findings; set and record a target; track the trend.
:::

::: sources
**Sources:** [Ending Support in 2026](https://learn.microsoft.com/en-us/lifecycle/end-of-support/end-of-support-2026) · [SharePoint Server Subscription Edition - Microsoft Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/sharepoint-server-subscription-edition) · [Updated Product Servicing Policy for SharePoint Server Subscription Edition](https://learn.microsoft.com/en-us/sharepoint/product-servicing-policy/updated-product-servicing-policy-for-sharepoint-server-se) · [Configure AMSI integration with SharePoint Server](https://learn.microsoft.com/en-us/sharepoint/security-for-sharepoint-server/configure-amsi-integration) · [Improved ASP.NET view state security and key management](https://learn.microsoft.com/en-us/sharepoint/security-for-sharepoint-server/improved-asp-net-view-state-security-key-management) · [Customer guidance for SharePoint vulnerability CVE-2025-53770 (MSRC)](https://www.microsoft.com/en-us/msrc/blog/2025/07/customer-guidance-for-sharepoint-vulnerability-cve-2025-53770) · [Plan for least-privileged administration in SharePoint Server](https://learn.microsoft.com/en-us/sharepoint/security-for-sharepoint-server/plan-for-least-privileged-administration)
· [Get-SPProduct](https://learn.microsoft.com/en-us/powershell/module/sharepoint-server/get-spproduct) · [Install a software update (SharePoint Server)](https://learn.microsoft.com/en-us/sharepoint/upgrade-and-update/install-a-software-update) · [Get-SPAlternateURL](https://learn.microsoft.com/en-us/powershell/module/sharepoint-server/get-spalternateurl) · [SharePoint updates](https://learn.microsoft.com/en-us/officeupdates/sharepoint-updates) · [Technical security notifications (MSRC)](https://www.microsoft.com/en-us/msrc/technical-security-notifications) · [Sign up for alerts (ASD)](https://www.cyber.gov.au/sign-up-for-alerts) · [Predefined classifications (Microsoft Security Exposure Management)](https://learn.microsoft.com/en-us/security-exposure-management/predefined-classification-rules-and-levels) · [SharePoint Server zero downtime patching steps](https://learn.microsoft.com/en-us/sharepoint/upgrade-and-update/sharepoint-server-2016-zero-downtime-patching-steps) · [Back up farms in SharePoint Server](https://learn.microsoft.com/en-us/sharepoint/administration/back-up-a-farm) · [Restore farms in SharePoint Server](https://learn.microsoft.com/en-us/sharepoint/administration/restore-a-farm) · [Essential Eight maturity model (ASD)](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model)
· [Software updates overview for SharePoint Server](https://learn.microsoft.com/en-us/sharepoint/upgrade-and-update/software-updates-overview) · [Azure Update Manager overview](https://learn.microsoft.com/en-us/azure/update-manager/overview) · [Introduction to software updates (Configuration Manager)](https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction) · [Guidelines for system management (ISM December 2026, ASD)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management)
· [Configure SharePoint Health Analyzer rules](https://learn.microsoft.com/en-us/sharepoint/administration/configure-sharepoint-health-analyzer-rules) · [AMSI protection may not be working (Health Analyzer rule)](https://learn.microsoft.com/en-us/sharepoint/technical-reference/amsi-protection-may-not-be-working) · [Review and remediate OS misconfigurations in Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/apply-security-baseline) · [Windows Server Management enabled by Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/windows-server-management-overview) · [Azure Update Manager FAQ](https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq)
:::
