# Verify: framework controls, Microsoft infra, EUC and collaboration

Date: 2026-12-15. Scope: the new Discover, Prioritise, Patch, Harden and Validate lines the writer added to 12 Microsoft product pages (see `write-framework-microsoft-infra-euc-collab.md`). Pre-existing lines were not edited. build.py was not run.

**Totals:** 123 controls checked, 10 fixed, 0 removed.

Checks on every line: cmdlet and parameters, portal path, feature name, licence, timeframe source, product fit, style (bold imperative, one line, licence in brackets, no CVEs, Australian English), capability-page link, duplicates.

## Cross-cutting findings

- **Capability pages exist.** All 13 linked `guide/content/topics/` pages exist. (The writer's log said the folder was empty; it isn't.) Link text roughly matches each title.
- **"Rapid exposure response" link text** points to the page titled "Rapid Exposure Assessment". The same link text is used on every product page, including the Cisco pages and out-of-scope Microsoft pages, so it's a house convention and I left it. **Human:** decide whether to rename the link text site-wide or retitle the topic.
- **Essential Eight timeframes** were checked against the live maturity model (https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model):
  - Asset discovery at least fortnightly.
  - Internet-facing servers: 48 hours if critical or a working exploit exists, otherwise two weeks.
  - Workstations and non-internet-facing servers: one month, or 48 hours at ML3 if critical or exploited.
  - Every E8 timeframe in the new lines matches.
- **"Same day" triage wording** (Security Update Guide and Message center lines) is not an E8 timeframe. It follows the STYLE.md framework example ("Match each new advisory to the inventory the same day"). **Human:** confirm that this house target is acceptable, or change it to "set and record a target".
- **Licences** checked against https://learn.microsoft.com/en-us/defender-vulnerability-management/defender-vulnerability-management-capabilities:
  - Device discovery, vulnerability assessment (weaknesses, exposed devices, exploit filters) and software inventory, including end-of-support tags, are core in Defender for Endpoint P2 and Defender for Servers P1/P2. No extra licence label is needed.

## microsoft-windows-server.md (12 checked, 1 fixed)

- **Harden, Azure compute security baseline.** Azure VMs need the machine configuration extension and a managed identity first; Arc servers include it in the agent.
  - Before: "…at management group scope; Arc-enabled servers are included. Review…"
  - After: "…at management group scope; Arc-enabled servers are included; Azure VMs first need `Deploy prerequisites to enable Guest Configuration policies on virtual machines`. Review…"
  - Evidence: https://learn.microsoft.com/en-us/azure/governance/machine-configuration/overview/02-setup-prerequisites
- **Verified, no change:**
  - Device discovery (Standard discovery); "internet facing" tag (Windows only); Exposure Management classifications.
  - Azure Update Manager: Install now (max 235 minutes), dynamic scopes (Customer Managed Schedules), pre-events, Resource Graph logs (30 days of installs, 7 days of assessments).
  - MSRC Security Update Guide "Exploited" and "Publicly disclosed" fields.
- **Human:**
  - The MSRC email notification path (Sign in > Profile > Email notifications) is not on a current Microsoft page. Per the FAQ, notifications accept only personal Microsoft accounts, not work or school addresses (https://www.microsoft.com/en-us/msrc/faqs-security-update-guide).
  - **Pre-existing Hotpatch line (39) is correct.** Learn says Azure Arc-enabled Hotpatch for Windows Server 2025 is now at no extra cost. No edit.

## microsoft-hyper-v.md (9 checked, 0 fixed)

- **Verified:**
  - `Get-VM * | Format-Table Name, Version`; vTPM needs configuration version 7.0 (https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/deploy/upgrade-virtual-machine-version-in-hyper-v-on-windows-or-windows-server).
  - CAU self-updating needs `Add-CauClusterRole`. Each node is put into maintenance mode and its roles are moved off (https://learn.microsoft.com/en-us/windows-server/failover-clustering/cluster-aware-updating).
  - CAU isn't supported for availability groups (SQL upgrade page).
  - Hyper-V Server classification is High.
  - The E8 one-month / 48-hour wording is correct.
- The Harden baseline line targets Arc-connected hosts, so the Azure VM prerequisite note isn't needed.
- **Human:** `Invoke-CauRun` and `Get-CauReport -Last -Detailed` are standard ClusterAwareUpdating cmdlets, but I didn't open their reference pages.

## microsoft-sql-server.md (11 checked, 3 fixed)

- **Discover, Arc inventory.** The portal column list is not on the inventory page.
  - Before: "…with SQL Server; portal lists name, version, edition, cores, host OS. `resources | …`"
  - After: "…with SQL Server; `resources | …`"
  - Evidence: https://learn.microsoft.com/en-us/sql/sql-server/azure-arc/view-inventory
- **Patch, Azure VMs with Azure Update Manager.** CUs install only when the schedule includes the Updates classification.
  - Before: "**Updates** > **Settings** > **Enable Microsoft updates**. Automated Patching retires 17 Sep 2027."
  - After: "**Updates** > **Settings** > **Enable Microsoft updates**; include the **Updates** classification in the schedule for CUs. Automated Patching retires 17 Sep 2027."
  - Evidence: https://learn.microsoft.com/en-us/azure/azure-sql/virtual-machines/azure-update-manager-sql-vm
- **Patch, Arc automatic updates.** "Install updates for other Microsoft products" is a Windows Update or Group Policy setting, not an Azure Update Manager option.
  - Before: "install CUs yourself or allow `Install updates for other Microsoft products` with Azure Update Manager."
  - After: "install CUs yourself, or turn on Microsoft Update (Group Policy **Configure Automatic Updates** > `Install updates for other Microsoft products`) and deploy them with Azure Update Manager."
  - Evidence: https://learn.microsoft.com/en-us/azure/update-manager/configure-wu-agent (added to sources)
- **Verified:**
  - Arc automatic updates: Important and Critical only; SA or pay-as-you-go.
  - Automated Patching retires 17 Sep 2027.
  - AG upgrade order; `SERVERPROPERTY('ProductUpdateLevel')`.
  - SQL vulnerability assessment "Add all results as baseline" and the Scanner filter.
- **Human:** the database-level SQL vulnerability assessment experience is in preview.

## microsoft-azure.md (10 checked, 1 fixed)

- **Patch, Azure Policy names.** Matched the built-in display names exactly.
  - Before: "…on Azure virtual machines" / "…on Azure Arc-enabled servers"
  - After: "…on azure virtual machines" / "…on azure Arc-enabled servers"
  - Evidence: Azure Policy built-in list, https://learn.microsoft.com/en-us/azure/governance/policy/samples/built-in-policies
- **Verified:**
  - Public IP query (starter sample plus `name`): https://learn.microsoft.com/en-us/azure/governance/resource-graph/samples/starter
  - Attack path analysis, security explorer and risk prioritisation are Defender CSPM only: https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-cloud-security-posture-management
  - Risk levels.
  - Security advisories alert, and Owner or Contributor needed for impacted resources.
  - Advisor Service Retirement workbook.
  - Remediation tasks for deployIfNotExists and modify.
  - Resource Graph patch tables.

## microsoft-windows-11.md (10 checked, 0 fixed)

- **Verified:**
  - Windows release health licences.
  - Autopatch groups: Test and Last rings, up to 15 rings.
  - Quality update pause and resume.
  - Quality update status report.
  - Intune deadline (0–30) and grace period (0–7).
  - Device inventory "Managed by"; EOS tags.

## microsoft-intune.md (11 checked, 0 fixed)

- **Verified:**
  - Discovered apps.
  - Security tasks (Intune P1 plus MDE connection).
  - Tenant status: Service health and message center.
  - Enterprise App Management auto-update (Intune Suite or standalone).
  - Pause for 35 days; Uninstall.
  - Windows Update Distribution Report.
  - Baseline per-setting status.
- **Human, near-duplicates:**
  - Harden line 62 vs pre-existing line 61 ("Deploy the Intune security baselines and resolve conflicts").
  - Validate line 73 vs pre-existing line 70 ("Watch the compliance dashboard and Autopatch update reports").
  - The new lines add specific paths, so I kept them. Decide whether to merge.
- **Human:** pre-existing Hotpatch line 32 was not rechecked.

## microsoft-virtual-desktops.md (9 checked, 0 fixed)

- **Verified:**
  - Session host update: pooled host pools with a session host configuration; Pause, Resume, Cancel, Retry.
  - Scheduled Agent Updates: two windows of two hours each.
  - `ISessionHost` properties.
  - Built-in policy for host pool public network access.
  - Windows 365 Security Baseline.
- **Human:** `Get-AzWvdSessionHostManagementsUpdateStatus` ships in a preview Az.DesktopVirtualization module.

## microsoft-exchange-server.md (9 checked, 2 fixed)

- **Discover, inventory with Health Checker.** `-BuildHtmlServersReport` only builds HTML from existing Health Checker XML results; it doesn't collect them.
  - Before: "`HealthChecker.ps1 -BuildHtmlServersReport`, or `Get-Command Exsetup.exe…`"
  - After: "`Get-ExchangeServer | ?{$_.AdminDisplayVersion -Match \"^Version 15\"} | .\HealthChecker.ps1`, then `.\HealthChecker.ps1 -BuildHtmlServersReport`; or `Get-Command Exsetup.exe…`"
  - Evidence: https://microsoft.github.io/CSS-Exchange/Diagnostics/HealthChecker/
- **Validate, latest SU.** Same issue.
  - Before: "`HealthChecker.ps1 -BuildHtmlServersReport`: each build matches…"
  - After: "Run Health Checker against all servers, then `.\HealthChecker.ps1 -BuildHtmlServersReport`: each build matches…"
  - Evidence: as above.
- **Verified:**
  - `-VulnerabilityReport`.
  - `-ShowExtendedProtection`.
  - DAG maintenance scripts and `Set-ServerComponentState … ServerWideOffline`.
  - Build numbers page (latest: Exchange SE CU1 Dec26SU, 10 Dec 2026).
  - Exchange classification is Medium.
- **Human:**
  - Validate line 75 overlaps pre-existing line 35 ("Run Health Checker after every update"). Line 75 adds the comparison against the build numbers page; decide whether to merge.
  - Pre-existing line 35 has the same `-BuildHtmlServersReport` wording, which suggests it collects data. Not edited (pre-existing).

## microsoft-exchange-online.md (12 checked, 1 fixed)

- **Harden, Configuration analyzer.** Exact tab names, plus the audit log prerequisite for drift.
  - Before: "**Standard**, **Strict** and **Configuration drift analysis** tabs."
  - After: "**Standard recommendations**, **Strict recommendations** and **Configuration drift analysis and history** tabs (drift needs audit logging on)."
  - Evidence: https://learn.microsoft.com/en-us/defender-office-365/configuration-analyzer-for-security-policies
- **Verified:**
  - SMTP AUTH clients report (auth type and TLS version).
  - Message center tags, digest and Planner sync.
  - ScubaGear `exo`.
  - Microsoft 365 Backup ("Restores are free").
  - Secure Score **Recommended actions** tab; "At a glance" shows the product (https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score-improvement-actions).
  - The Patch line dates (SMTP AUTH Basic auth end Dec 2026; EWS 1 Apr 2027) match the pre-existing Legacy access lines.

## microsoft-sharepoint-server.md (10 checked, 2 fixed)

- **Validate, same build.** "Check upgrade status" is the upgrade-session page; Microsoft names the product and patch status page as the primary tool.
  - Before: "Central Administration **Upgrade and Migration** > **Check upgrade status**."
  - After: "Central Administration **Upgrade and Migration** > **Check product and patch installation status**."
  - Evidence: https://learn.microsoft.com/en-us/sharepoint/upgrade-and-update/install-a-software-update
- **Validate, restore test.** `-RestoreMethod Overwrite` is not documented for restoring to a different, isolated farm, and it risks overwriting. Softened to what is documented.
  - Before: "**Restore the farm to an isolated test farm on a schedule.** `Restore-SPFarm -Directory <folder> -RestoreMethod Overwrite`."
  - After: "**Test-restore the farm backup to an isolated test farm on a schedule.** `Restore-SPFarm -Directory <folder>` on a test farm at the same build; a backup restores only to the same version."
  - Evidence: https://learn.microsoft.com/en-us/sharepoint/administration/restore-a-farm
- **Verified:**
  - `Get-SPProduct -Local`.
  - Zero downtime patching (needs an HA farm; 2016, 2019 and SE).
  - `Backup-SPFarm -BackupMethod`.
  - SharePoint Server classification is Medium.
- **Human:**
  - Validate line 66 overlaps pre-existing line 65 ("Check every farm server runs a supported build").
  - A restore needs a matching farm topology and service accounts; a SharePoint admin should confirm the test-restore method (new farm vs `-RestoreMethod New`).

## microsoft-sharepoint-online.md (10 checked, 0 fixed)

- **Verified:**
  - `Get-SPOSite`: with `-Limit` or `-Filter`, `SharingCapability` and `SensitivityLabel` aren't populated; use `-Identity` (https://learn.microsoft.com/en-us/powershell/module/sharepoint-online/get-sposite).
  - OneDrive rings: Insiders, Production, Deferred. Deferred installs automatically if not deployed within 60 days (https://learn.microsoft.com/en-us/sharepoint/sync-client-update-process).
  - Add-ins and Azure ACS both retired in SharePoint Online on 2 Apr 2026; use Entra ID (https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/retirement-announcement-for-add-ins, https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/retirement-announcement-for-azure-acs).
  - ScubaGear `sharepoint`.
  - Microsoft 365 Backup.
- **Human:**
  - The `Get-SPOTenant` property names (SharingCapability, OneDriveSharingCapability, DefaultSharingLinkType, RequireAnonymousLinksExpireInDays) match Set-SPOTenant parameters as I know them, but I didn't check them on the reference page.
  - Add-ins replacement could also mention SPFx for UI.

## microsoft-teams.md (10 checked, 0 fixed)

- **Verified:**
  - Android device management moved to the Teams Rooms Pro Management portal from June 2026. PMP access needs Teams Rooms Pro, Basic or Standard, a Teams Shared Space licence, or an enrolled device (https://learn.microsoft.com/en-us/microsoftteams/rooms/aboutunifieddevicemanagement-pmp1).
  - Update rings: Staging, General, Executive. Updates must complete within 60 days. Basic and legacy licences update in the nightly window (https://learn.microsoft.com/en-us/microsoftteams/rooms/update-management).
  - Android path **Updates > Update management > Android updates** (https://learn.microsoft.com/en-us/microsoftteams/rooms/androidupdatemanagementinpmp).
  - The Teams client updates twice a month; clients more than three months old get a blocking page (https://learn.microsoft.com/en-us/microsoftteams/teams-client-update).
  - Office 365 connectors: retirement rollout 18–22 May 2026, then they no longer function; replace with Workflows (https://devblogs.microsoft.com/microsoft365dev/retirement-of-office-365-connectors-within-microsoft-teams/).
  - Apps usage report path (https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/app-usage-report).
  - ScubaGear `teams`.
- **Human: the pre-existing line 68 is out of date. Confirmed; not edited.**
  - Line 68 reads: "Change the local admin password on Teams Android devices (Teams admin center configuration profile). Manage their firmware updates there too."
  - Per the PMP transition page, device settings and configuration profiles move to PMP **Settings templates**, and TAC configuration profiles can be imported.
  - Firmware and app updates for Android devices are now managed only in PMP; auto-updates through TAC have stopped.
  - TAC device administration is being deprecated: MTR-A, panels and SIP by end of November 2026, and phones by 15 Dec 2026 (public cloud).
  - Suggested rewrite: "Change the local admin password on Teams Android devices (Teams Rooms Pro Management portal settings template); update their firmware there too."
  - Before rewording, confirm the admin password setting is in PMP settings templates (https://learn.microsoft.com/en-us/microsoftteams/rooms/pro-portal-settings).
