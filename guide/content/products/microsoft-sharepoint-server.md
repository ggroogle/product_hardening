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
- **Run SharePoint Server Subscription Edition on every farm server.** Modern Lifecycle Policy; a Public Update (PU) every month.
- **Install each monthly PU, then run the Configuration Wizard.** Each Subscription Edition PU is supported for one year from release: a farm that stops patching falls out of support. Internet-facing: critical or exploited fixes within 48 hours; see [Current threats](current-threats-microsoft.html#collaboration). (E8: patch applications)
- **Upgrade to Version 25H1 or later.** Adds AMSI request body scanning and automatic machine key rotation.
- **Patch highly available farms with zero downtime patching.** Microsoft's ZDP steps, one server at a time out of the load balancer; needs a highly available farm (MinRole optional). See [Patch and config automation](patch-automation.html).
- **Back up the farm before each PU.** `Backup-SPFarm -Directory <folder> -BackupMethod Full`.
- **Pre-approve an emergency change for exploited SharePoint flaws.** Install the PU, run the Configuration Wizard, rotate machine keys, `iisreset`: internet-facing within 48 hours (E8 ML2). See [Server, IIS and .NET patching](patch-server-iis-net.html). (E8: patch applications)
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
- **Re-check AMSI mode and machine key rotation after every PU.** Central Administration **Security > AMSI Configuration** = **Full Mode**; **Machine Key Rotation Job** ran on schedule. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
:::

## Validate

::: checklist
- **Test AMSI after every update.** Send a request with Microsoft's `amsiscantest` string; Microsoft Defender should block it as `Exploit:Script/SharePointEicar.A`.
- **Send Defender alerts from SharePoint servers to your SIEM (Microsoft Sentinel).** Treat AMSI blocks and Defender for Endpoint alerts as possible early exploitation. See [Microsoft Sentinel](microsoft-sentinel.html).
- **Check every farm server runs a supported build.** A server that missed a PU is exposed and outside Microsoft support.
- **Prove every server is on the same, current build.** `Get-SPProduct -Local` on each server; Central Administration **Upgrade and Migration** > **Check product and patch installation status**. See [Vulnerability management as a service](validate-vmaas.html).
- **Test-restore the farm backup to an isolated test farm on a schedule.** `Restore-SPFarm -Directory <folder>` on a test farm at the same build; a backup restores only to the same version. See [Backup, restore and DR testing](validate-backup-dr.html). (E8: regular backups)
:::

::: sources
**Sources:** [Ending Support in 2026](https://learn.microsoft.com/en-us/lifecycle/end-of-support/end-of-support-2026) · [SharePoint Server Subscription Edition - Microsoft Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/sharepoint-server-subscription-edition) · [Updated Product Servicing Policy for SharePoint Server Subscription Edition](https://learn.microsoft.com/en-us/sharepoint/product-servicing-policy/updated-product-servicing-policy-for-sharepoint-server-se) · [Configure AMSI integration with SharePoint Server](https://learn.microsoft.com/en-us/sharepoint/security-for-sharepoint-server/configure-amsi-integration) · [Improved ASP.NET view state security and key management](https://learn.microsoft.com/en-us/sharepoint/security-for-sharepoint-server/improved-asp-net-view-state-security-key-management) · [Customer guidance for SharePoint vulnerability CVE-2025-53770 (MSRC)](https://www.microsoft.com/en-us/msrc/blog/2025/07/customer-guidance-for-sharepoint-vulnerability-cve-2025-53770) · [Plan for least-privileged administration in SharePoint Server](https://learn.microsoft.com/en-us/sharepoint/security-for-sharepoint-server/plan-for-least-privileged-administration)
· [Get-SPProduct](https://learn.microsoft.com/en-us/powershell/module/sharepoint-server/get-spproduct) · [Install a software update (SharePoint Server)](https://learn.microsoft.com/en-us/sharepoint/upgrade-and-update/install-a-software-update) · [Get-SPAlternateURL](https://learn.microsoft.com/en-us/powershell/module/sharepoint-server/get-spalternateurl) · [SharePoint updates](https://learn.microsoft.com/en-us/officeupdates/sharepoint-updates) · [Technical security notifications (MSRC)](https://www.microsoft.com/en-us/msrc/technical-security-notifications) · [Sign up for alerts (ASD)](https://www.cyber.gov.au/sign-up-for-alerts) · [Predefined classifications (Microsoft Security Exposure Management)](https://learn.microsoft.com/en-us/security-exposure-management/predefined-classification-rules-and-levels) · [SharePoint Server zero downtime patching steps](https://learn.microsoft.com/en-us/sharepoint/upgrade-and-update/sharepoint-server-2016-zero-downtime-patching-steps) · [Back up farms in SharePoint Server](https://learn.microsoft.com/en-us/sharepoint/administration/back-up-a-farm) · [Restore farms in SharePoint Server](https://learn.microsoft.com/en-us/sharepoint/administration/restore-a-farm) · [Essential Eight maturity model (ASD)](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model)
:::
