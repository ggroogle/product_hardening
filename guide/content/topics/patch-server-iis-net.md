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
- **Name one owner for server patching and one for each IIS-hosted app.** Server owner runs rings, windows and the emergency path; app owners sign off tests. ASD: define responsibilities for everyone involved in patching.
- **Keep an inventory of every server, its build, its .NET runtimes and whether it faces the internet.** Azure Update Manager covers Azure VMs and non-Azure servers through Azure Arc. ASD: an inventory of applications and operating systems. (E8: patch operating systems)
- **Pre-approve an emergency change for critical or exploited flaws, valid during change freezes.** ASD: keep patching through freezes, especially within 48 hours for internet-facing infrastructure. No patch yet: apply the vendor mitigation or block access, then patch.
:::

## Cadence and triggers

::: checklist
- **Run the monthly cycle from Patch Tuesday.** Second Tuesday, typically 10:00 AM US Pacific time (early Wednesday in eastern Australia). .NET updates ship on Patch Tuesday too, though not every month.
- **Internet-facing servers: patch within 48 hours if critical or exploited, otherwise two weeks.** Scan for missing patches daily. Exploited flaws: [Current threats](current-threats-microsoft.html#hybrid-cloud). (E8: patch operating systems)
- **Other servers: patch within one month; scan fortnightly.** ML3: 48 hours if critical or exploited. (E8: patch operating systems)
- **Trigger the emergency path on out-of-band releases.** Always cumulative; deploy off-cycle. Critical ones reach WSUS automatically; non-critical ones are only in the Microsoft Update Catalog. Subscribe to Security Update Guide email notifications (Profile > Email notifications).
- **Move apps off unsupported .NET.** .NET 8 and 9 ended 10 Nov 2026. .NET 10 (LTS) and 11 (STS) run to 14 Nov 2028. .NET Framework 4.6.2 ends 12 Jan 2027; 3.5 SP1 9 Jan 2029. (E8: patch applications)
:::

## Do it

::: checklist
- **Stage rings: test, pilot, then production; internet-facing servers first.** One Azure Update Manager maintenance configuration per ring; dynamic scope by tag. ASD: test in staging, or keep a rollback mechanism.
- **Schedule each ring from Patch Tuesday (Azure Update Manager).** Repeat on the second Tuesday with a day offset (up to +6). Window up to 3 h 55 min. Azure VMs: patch orchestration `Customer Managed Schedules`. At scale: built-in policy `Schedule recurring updates using Azure Update Manager`.
- **Snapshot, drain and cancel on failure with pre and post events.** Pre-events run at least 30 minutes before the window; a failed pre-event doesn't stop the run unless it calls cancellation.
- **Plan restarts around the Hotpatch baseline calendar (Windows Server 2025 through Azure Arc, at no extra cost; Azure Edition VMs).** Quarterly baselines and unplanned zero-day baselines restart; hotpatch months don't. .NET, non-security, driver and firmware updates still restart. No automatic rollback.
- **Keep WSUS only where you must, and plan the exit.** No longer actively developed; removed from Windows Server 2028 (preview); supported on earlier releases for their lifecycle. Azure Update Manager can apply WSUS-published updates.
- **Get .NET updates onto servers.** Microsoft Update services .NET via WSUS and the Update Catalog; Automatic Updates only with `AllowAUOnServerOS` = `1` under `HKLM\SOFTWARE\Microsoft\.NET`. In WSUS, approve both Security and Critical. .NET Framework comes in the Windows update. (E8: patch applications)
- **Update the .NET Hosting Bundle on every IIS server running ASP.NET Core.** It installs the .NET runtime and ASP.NET Core Module. Then restart IIS: `net stop was /y`, `net start w3svc`. (E8: patch applications)
- **Rebuild and redeploy self-contained .NET apps for each runtime fix.** They don't roll forward to patched runtimes; framework-dependent apps use the latest installed patch. (E8: patch applications)
:::

## Prove it

::: checklist
- **Assess every server every 24 hours (Azure Update Manager periodic assessment).** Add a vulnerability scanner: daily for internet-facing servers, fortnightly for others. (E8: patch operating systems)
- **Report compliance and pending restarts per ring (Azure Update Manager workbook).** Overall status, `Updates data overview` (incl. reboot needed), `History of installation runs`; alerts on failures. ASD: patches pending a restart aren't applied.
- **Check runtime versions on IIS servers.** `dotnet --list-runtimes`; ASP.NET Core Module version on `%PROGRAMFILES%\IIS\Asp.Net Core Module\V2\aspnetcorev2.dll`.
- **Measure release-to-install time for every critical or exploited fix.** Internet-facing: 48 hours. Report misses with an owner and a date. Beyond Essential Eight: set and record a target.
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
**Sources:** [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD: Patching applications and operating systems](https://www.cyber.gov.au/publication/patching-applications-and-operating-systems) · [Update release cycle for Windows clients](https://learn.microsoft.com/en-us/windows/deployment/update/release-cycle) · [Azure Update Manager overview](https://learn.microsoft.com/en-us/azure/update-manager/overview) · [Schedule recurring updates in Azure Update Manager](https://learn.microsoft.com/en-us/azure/update-manager/scheduled-patching) · [Dynamic scoping](https://learn.microsoft.com/en-us/azure/update-manager/dynamic-scope-overview) · [Pre and post events in Azure Update Manager](https://learn.microsoft.com/en-us/azure/update-manager/pre-post-scripts-overview) · [Azure Update Manager workbooks](https://learn.microsoft.com/en-us/azure/update-manager/workbooks) · [MSRC technical security notifications](https://www.microsoft.com/en-us/msrc/technical-security-notifications) · [Hotpatch for Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/hotpatch) · [Features removed or no longer developed in Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server) · [.NET support policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core) · [Microsoft .NET Framework lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-framework) · [Install .NET on Windows](https://learn.microsoft.com/en-us/dotnet/core/install/windows) · [Check installed .NET versions](https://learn.microsoft.com/en-us/dotnet/core/install/how-to-detect-installed-versions) · [.NET application publishing overview](https://learn.microsoft.com/en-us/dotnet/core/deploying/) · [ASP.NET Core Hosting Bundle](https://learn.microsoft.com/en-us/aspnet/core/host-and-deploy/iis/hosting-bundle)
:::
