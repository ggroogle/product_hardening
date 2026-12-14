---
title: Server, IIS and .NET patching
pillar: patch
order: 1
practices: hybrid-cloud
vendors: microsoft
service: Server, IIS and .NET patching
---

A monthly cycle and an emergency path for Windows Server, IIS-hosted apps and .NET, on premises and in Azure, inside Essential Eight timeframes.

## Own it

::: checklist
- **Deploy a central patching platform for every server (Azure Update Manager through Azure Arc, or Configuration Manager).** Windows and Linux, in Azure, on premises and in other clouds. Azure VMs: no extra charge. Arc-enabled servers: charged per server per month, unless covered by Defender for Servers Plan 2, Software Assurance or Windows Server pay-as-you-go through Arc, or Arc-enabled ESUs; Hotpatch for Windows Server 2025 through Arc is at no extra cost. Configuration Manager where servers can't reach Azure; WSUS only as an update source. Enrol 100% of servers and measure it. ISM-0298: a centralised and managed approach that confirms patches applied. (E8: patch operating systems)
- **Name one owner for server patching and one for each IIS-hosted app.** Server owner runs rings, windows and the emergency path; app owners sign off tests. ASD: define responsibilities for everyone involved in patching.
- **Keep an inventory of every server, its build, its .NET runtimes and whether it faces the internet.** ASD: an inventory of applications and operating systems. ISM: automated asset discovery at least daily (ISM-1807). (E8: patch operating systems)
:::

## Cadence and triggers

::: checklist
- **Exploited against you (detected or suspected): mitigate within 1 hour and remediate within 24 hours (ISM).** Working exploit: internet-facing servers 4 hours and 24 hours, other servers 24 and 48. Mitigation clocks start when you knew, or should have known; remediation clocks at the later of that and fix availability (ISM-2178 to ISM-2182). The Essential Eight 48 hours is the minimum baseline. ISM-2183, ISM-2185, ISM-2186 (December 2026). (E8: patch operating systems)
- **Run the monthly cycle from Patch Tuesday.** Second Tuesday, typically 10:00 AM US Pacific time (early Wednesday in eastern Australia). .NET updates ship on Patch Tuesday too, though not every month.
- **Internet-facing servers: patch within 48 hours if critical or exploited, otherwise two weeks.** Scan for missing patches daily. ISM: critical with no known exploit, mitigate within 4 hours and fix within 48 (ISM-2187). Exploited flaws: [Current threats](current-threats-microsoft.html#hybrid-cloud). (E8: patch operating systems)
- **Other servers: patch within one month; scan fortnightly.** ML3: 48 hours if critical or exploited. (E8: patch operating systems)
- **Trigger the emergency path on out-of-band releases.** Always cumulative; deploy off-cycle. Critical ones reach WSUS automatically; non-critical ones are only in the Microsoft Update Catalog. Subscribe to Security Update Guide email notifications (Profile > Email notifications).
- **Move apps off unsupported .NET.** .NET 8 and 9 ended 10 Nov 2026. .NET 10 (LTS) and 11 (STS) run to 14 Nov 2028. .NET Framework 4.6.2 ends 12 Jan 2027; 3.5 SP1 9 Jan 2029. (E8: patch applications)
:::

## Do it

::: checklist
- **Stage rings: test, pilot, then production; internet-facing servers first.** One Azure Update Manager maintenance configuration per ring; dynamic scope by tag. ASD: test in staging, or keep a rollback mechanism.
- **Schedule each ring from Patch Tuesday (Azure Update Manager).** Repeat on the second Tuesday with a day offset (up to +6). Window up to 3 h 55 min. Azure VMs: patch orchestration `Customer Managed Schedules`. At scale: built-in policy `Schedule recurring updates using Azure Update Manager`.
- **Run the emergency path on demand, outside the schedule (Azure Update Manager one-time update).** `One-time update` to the pilot ring, then to every affected server. Configuration Manager: a `Required` deployment with installation deadline `As soon as possible`. Hotpatch servers take security fixes without a restart in hotpatch months. (E8: patch operating systems)
- **Use a pre-approved emergency change for exploited or critical flaws, valid during change freezes.** No wait for the change board. ASD: keep patching through freezes, especially within 48 hours for internet-facing infrastructure.
- **Compress the rings for an exploited flaw: pilot, check, then every affected server inside the ISM remediation timeframe (24 hours if exploited against you).** Pilot one server per role, internet-facing first.
- **Mitigate while the fix rolls out: within the hour if exploited against you.** Apply the vendor mitigation (for example the Exchange Emergency Mitigation service), block exposure at the firewall, NSG or WAF, or isolate the server (Defender for Endpoint `Isolate device`, Windows Server 2012 R2 and later). Verify it works inside the same timeframe (ISM-2197), then check for compromise (ISM-2184).
- **Have rollback ready before you need it.** Scheduled runs: snapshot, drain and cancel on failure with pre and post events (pre-events run at least 30 minutes before the window; a failed pre-event doesn't stop the run unless it calls cancellation). One-time runs have no pre-events: snapshot first. Hotpatch: uninstall the update, then reinstall the last baseline.
- **Plan restarts around the Hotpatch baseline calendar (Windows Server 2025 through Azure Arc, at no extra cost; Azure Edition VMs).** Quarterly baselines and unplanned zero-day baselines restart; hotpatch months don't. .NET, non-security, driver and firmware updates still restart. No automatic rollback.
- **Keep WSUS only where you must, and plan the exit.** No longer actively developed; removed from Windows Server 2028 (preview); supported on earlier releases for their lifecycle. Azure Update Manager can apply WSUS-published updates.
- **Get .NET updates onto servers.** Microsoft Update services .NET via WSUS and the Update Catalog; Automatic Updates only with `AllowAUOnServerOS` = `1` under `HKLM\SOFTWARE\Microsoft\.NET`. In WSUS, approve both Security and Critical. .NET Framework comes in the Windows update. (E8: patch applications)
- **Update the .NET Hosting Bundle on every IIS server running ASP.NET Core.** It installs the .NET runtime and ASP.NET Core Module. Then restart IIS: `net stop was /y`, `net start w3svc`. (E8: patch applications)
- **Rebuild and redeploy self-contained .NET apps for each runtime fix.** They don't roll forward to patched runtimes; framework-dependent apps use the latest installed patch. (E8: patch applications)
:::

## Prove it

::: checklist
- **Track platform coverage: servers enrolled and reporting, as a share of all servers.** Reconcile Azure Update Manager (Azure Resource Graph) and Configuration Manager against daily automated discovery (ISM-1807, ISM-2171). Chase servers not assessed in the last 24 hours and Arc agents `Disconnected` or `Expired`. Target: 100%. (E8: patch operating systems)
- **Assess every server every 24 hours (Azure Update Manager periodic assessment).** Add a vulnerability scanner: daily for internet-facing servers, fortnightly for others. (E8: patch operating systems)
- **Report compliance and pending restarts per ring (Azure Update Manager workbook).** Overall status, `Updates data overview` (incl. reboot needed), `History of installation runs`; alerts on failures. ASD: patches pending a restart aren't applied.
- **Check runtime versions on IIS servers.** `dotnet --list-runtimes`; ASP.NET Core Module version on `%PROGRAMFILES%\IIS\Asp.Net Core Module\V2\aspnetcorev2.dll`.
- **Measure, in hours, time to mitigate and time to remediate every exploited or critical flaw.** Mitigation from when you knew; remediation from when the fix was available, or when you knew if later (ISM-2178 to ISM-2182). ISM: 1 hour and 24 hours if exploited against you; 4 hours and 24 hours for a working exploit on internet-facing servers. Essential Eight 48 hours is the floor. Report misses with an owner and a date.
:::

## Product checklists

- [Windows Server](microsoft-windows-server.html#patch) — Support dates, Update Manager rings, Hotpatch, rollback
- [Azure subscriptions](microsoft-azure.html#patch) — Azure VM patch schedules and guardrails
- [Hyper-V](microsoft-hyper-v.html#patch) — Host patching, integration services, Cluster-Aware Updating
- [SQL Server](microsoft-sql-server.html#patch) — CUs and security updates
- [Exchange Server (on-premises)](microsoft-exchange-server.html#patch) — CUs, SUs and Emergency Mitigation service
- [SharePoint Server (on-premises)](microsoft-sharepoint-server.html#patch) — SharePoint security updates
- [Patch and config automation](patch-automation.html) — Exceptions, dashboards and time-to-patch reporting

::: sources
**Sources:** [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD: Patching applications and operating systems](https://www.cyber.gov.au/publication/patching-applications-and-operating-systems) · [ASD: ISM (December 2026), Guidelines for system management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Azure Update Manager FAQ (pricing, Windows clients)](https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq) · [Update options in Azure Update Manager](https://learn.microsoft.com/en-us/azure/update-manager/updates-maintenance-schedules) · [Azure Arc-enabled servers (agent status)](https://learn.microsoft.com/en-us/azure/azure-arc/servers/overview) · [Manually deploy software updates (Configuration Manager)](https://learn.microsoft.com/en-us/intune/configmgr/sum/deploy-use/manually-deploy-software-updates) · [Defender for Endpoint: isolate devices](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts) · [Exchange Emergency Mitigation Service](https://learn.microsoft.com/en-us/exchange/plan-and-deploy/post-installation-tasks/security-best-practices/exchange-emergency-mitigation-service) · [Update release cycle for Windows clients](https://learn.microsoft.com/en-us/windows/deployment/update/release-cycle) · [Azure Update Manager overview](https://learn.microsoft.com/en-us/azure/update-manager/overview) · [Schedule recurring updates in Azure Update Manager](https://learn.microsoft.com/en-us/azure/update-manager/scheduled-patching) · [Dynamic scoping](https://learn.microsoft.com/en-us/azure/update-manager/dynamic-scope-overview) · [Pre and post events in Azure Update Manager](https://learn.microsoft.com/en-us/azure/update-manager/pre-post-scripts-overview) · [Azure Update Manager workbooks](https://learn.microsoft.com/en-us/azure/update-manager/workbooks) · [MSRC technical security notifications](https://www.microsoft.com/en-us/msrc/technical-security-notifications) · [Hotpatch for Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/hotpatch) · [Features removed or no longer developed in Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server) · [.NET support policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core) · [Microsoft .NET Framework lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-framework) · [Install .NET on Windows](https://learn.microsoft.com/en-us/dotnet/core/install/windows) · [Check installed .NET versions](https://learn.microsoft.com/en-us/dotnet/core/install/how-to-detect-installed-versions) · [.NET application publishing overview](https://learn.microsoft.com/en-us/dotnet/core/deploying/) · [ASP.NET Core Hosting Bundle](https://learn.microsoft.com/en-us/aspnet/core/host-and-deploy/iis/hosting-bundle)
:::
