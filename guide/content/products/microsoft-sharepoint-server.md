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

## Patch

::: checklist
- **Run SharePoint Server Subscription Edition on every farm server.** Modern Lifecycle Policy; a Public Update (PU) every month.
- **Install each monthly PU, then run the Configuration Wizard.** Each Subscription Edition PU is supported for one year from release: a farm that stops patching falls out of support. Internet-facing: critical or exploited fixes within 48 hours; see [Current threats](current-threats-microsoft.html#collaboration). (E8: patch applications)
- **Upgrade to Version 25H1 or later.** Adds AMSI request body scanning and automatic machine key rotation.
:::

## Admin access

::: checklist
- **Run each SharePoint service under its own least-privileged account.** Don't use the farm account (runs Central Administration and the timer service) for other services.
- **Don't give SharePoint service accounts sysadmin on SQL Server.** No sysadmin role and no local Administrator on the SQL Server host.
- **Keep the Farm Administrators group small.** Only people who administer the farm; review membership regularly. (E8: restrict administrative privileges)
:::

## Hardening

::: checklist
- **Keep AMSI on; set request body scanning to Full Mode.** AMSI can't be turned off from the Sep 2025 PU. Version 25H1+: Central Administration > **Security > AMSI Configuration** > **Full Mode** for each web application (Microsoft's advice during active exploitation). Provider: Microsoft Defender Antivirus or another AMSI-capable product.
- **Keep SharePoint Server off the internet unless AMSI is on and the farm is patched.** Microsoft: consider disconnecting servers that can't run AMSI until patched. If they must stay reachable: VPN, authenticating proxy or authentication gateway.
- **Rotate ASP.NET machine keys after patching an exploited flaw or any suspected compromise.** `Set-SPMachineKey -WebApplication <url>` then `Update-SPMachineKey -WebApplication <url>`, or the **Machine Key Rotation Job** in Central Administration; then `iisreset` on every SharePoint server.
- **Let the Machine Key Rotation Job run on schedule.** Rotates keys every Sunday by default on Version 25H1+, and on 2016 and 2019 with the Sep 2025 PU.
- **Run EDR on every SharePoint server (Microsoft Defender for Endpoint).** See [Defender for Endpoint](microsoft-defender-endpoint.html).
:::

## Monitoring

::: checklist
- **Test AMSI after every update.** Send a request with Microsoft's `amsiscantest` string; Microsoft Defender should block it as `Exploit:Script/SharePointEicar.A`.
- **Send Defender alerts from SharePoint servers to your SIEM (Microsoft Sentinel).** Treat AMSI blocks and Defender for Endpoint alerts as possible early exploitation. See [Microsoft Sentinel](microsoft-sentinel.html).
- **Check every farm server runs a supported build.** A server that missed a PU is exposed and outside Microsoft support.
:::

::: sources
**Sources:** [Ending Support in 2026](https://learn.microsoft.com/en-us/lifecycle/end-of-support/end-of-support-2026) · [SharePoint Server Subscription Edition - Microsoft Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/sharepoint-server-subscription-edition) · [Updated Product Servicing Policy for SharePoint Server Subscription Edition](https://learn.microsoft.com/en-us/sharepoint/product-servicing-policy/updated-product-servicing-policy-for-sharepoint-server-se) · [Configure AMSI integration with SharePoint Server](https://learn.microsoft.com/en-us/sharepoint/security-for-sharepoint-server/configure-amsi-integration) · [Improved ASP.NET view state security and key management](https://learn.microsoft.com/en-us/sharepoint/security-for-sharepoint-server/improved-asp-net-view-state-security-key-management) · [Customer guidance for SharePoint vulnerability CVE-2025-53770 (MSRC)](https://www.microsoft.com/en-us/msrc/blog/2025/07/customer-guidance-for-sharepoint-vulnerability-cve-2025-53770) · [Plan for least-privileged administration in SharePoint Server](https://learn.microsoft.com/en-us/sharepoint/security-for-sharepoint-server/plan-for-least-privileged-administration)
:::
