# Framework write log: Microsoft infrastructure, EUC and collaboration pages (15 Dec 2026)

Added the 5-step framework (Discover, Prioritise, Patch, Harden, Validate) to 12 pages in `guide/content/products/`. Only lines were added: a script diff against backups showed 0 removed or changed lines in each file. Group order on every page is exactly `## Discover`, `## Prioritise`, `## Patch`, `## Harden`, `## Validate`, and `::: sources` stays last. New sources go on one added line inside the sources block, starting with `· ` (pandoc joins it to the existing paragraph; `build.py` `sources_links()` reads multi-line blocks). `build.py` was not run.

Each new pillar has at least one capability-page link, written as `See [Name](<id>.html).`. The pages linked are discover-end-of-life, discover-attack-surface, discover-azure-posture, discover-m365-review, prioritise-rapid-exposure, prioritise-vuln-scanning, prioritise-copilot-access, patch-automation, patch-server-iis-net, patch-endpoints, harden-baselines, validate-vmaas and validate-backup-dr. None of these pages exist yet (`content/topics/` is empty), so the build will report broken links until they are written. prioritise-e8-gap, harden-legacy-server, harden-segmentation, harden-identity, validate-exposure-tenable and validate-mdr aren't linked.

Timeframes come only from the Essential Eight. 48 hours applies to internet-facing servers and online services when the flaw is critical or a working exploit exists (ML2). Non-internet-facing servers get one month, or 48 hours at ML3. Automated asset discovery runs at least fortnightly (ML1 and ML2). Everything else says "the same day" (the user's framework) or "set and record a target".

## Controls added (new control count per pillar)

| File | Discover | Prioritise | Patch | Harden (drift) | Validate (prove) |
|---|---|---|---|---|---|
| microsoft-windows-server.md | 3 | 3 | +3 | +1 | +2 |
| microsoft-hyper-v.md | 2 | 2 | +2 | +1 | +2 |
| microsoft-sql-server.md | 2 | 3 | +3 | +1 | +2 |
| microsoft-azure.md | 3 | 2 | +3 | +1 | +1 |
| microsoft-windows-11.md | 3 | 2 | +2 | +2 | +1 |
| microsoft-intune.md | 3 | 2 | +3 | +1 | +2 |
| microsoft-virtual-desktops.md | 2 | 2 | +2 | +2 | +1 |
| microsoft-exchange-server.md | 2 | 3 | +2 | +1 | +1 |
| microsoft-exchange-online.md | 3 | 2 | new group, 3 | +2 | +2 |
| microsoft-sharepoint-server.md | 2 | 2 | +3 | +1 | +2 |
| microsoft-sharepoint-online.md | 2 | 2 | new group, 3 | +1 | +2 |
| microsoft-teams.md | 3 | 2 | new group, 3 | +1 | +1 |

Five pages with an existing Patch group got 3 Patch additions, not "one or two", because rings, an emergency path and rollback are separate controls. Trim if needed.

## Per file: controls and evidence

### microsoft-windows-server.md
- **Discover**
  - Arc inventory: `resources | where type == 'microsoft.hybridcompute/machines' | project name, properties.osSku, properties.osVersion, properties.status`. Evidence: https://learn.microsoft.com/en-us/azure/azure-arc/servers/resource-graph-samples
  - Fortnightly asset discovery: https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model
  - Device discovery: **Assets > Devices**, **Onboarding status** = **Can be onboarded**; **System > Settings > Device discovery** > **Standard discovery**. Evidence: https://learn.microsoft.com/en-us/defender-endpoint/device-discovery
  - **internet facing** tag (Windows only): https://learn.microsoft.com/en-us/defender-endpoint/investigate-machines
  - Tags **EOS versions** and **Upcoming EOS versions** (six months ahead): https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-end-of-support-software
- **Prioritise**
  - Security Update Guide: **Sign in** > **Profile** > **Email notifications**; Microsoft account only; **Exploited** and **Publicly disclosed** fields. Evidence: https://www.microsoft.com/en-us/msrc/technical-security-notifications and https://www.microsoft.com/en-us/msrc/faqs-security-update-guide
  - Path wording comes from the 2022 MSRC blog: https://www.microsoft.com/en-us/msrc/blog/2022/08/security-update-guide-notification-system-news-create-your-profile-now
  - Second Tuesday: https://learn.microsoft.com/en-us/windows/deployment/update/release-cycle (not added to the page's sources)
  - KEV subscription: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
  - ASD alerts: https://www.cyber.gov.au/sign-up-for-alerts
  - **Weaknesses** > **Threats** filters **Exploit is available** and **Exploit is verified**: https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-weaknesses
  - **Zero day** tag: https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-zero-day-vulnerabilities
  - **Exposure management > Critical assets**: https://learn.microsoft.com/en-us/security-exposure-management/critical-asset-management
- **Patch**
  - Rings with dynamic scopes; **Customer Managed Schedules**. Evidence: https://learn.microsoft.com/en-us/azure/update-manager/dynamic-scope-overview
  - **Machines > One-time update > Install now** (235 minutes maximum): https://learn.microsoft.com/en-us/azure/update-manager/deploy-updates
  - Pre-event snapshots through Event Grid, with cancellation: https://learn.microsoft.com/en-us/azure/update-manager/pre-post-scripts-overview
- **Harden:** `Windows machines should meet requirements of the Azure compute security baseline`, with Arc included. Evidence: https://learn.microsoft.com/en-us/azure/governance/policy/samples/built-in-policies and https://learn.microsoft.com/en-us/azure/governance/machine-configuration/overview/02-setup-prerequisites
- **Validate**
  - `patchinstallationresources` (30 days), `status` = `Failed`, `pendingPatchCount`, `patchassessmentresources`. Evidence: https://learn.microsoft.com/en-us/azure/update-manager/query-logs
  - Rescan or close in Defender Vulnerability Management: tvm-weaknesses (above).

### microsoft-hyper-v.md
- **Discover**
  - `Get-VM * | Format-Table Name, Version`; vTPM needs 7.0+. Evidence: https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/deploy/upgrade-virtual-machine-version-in-hyper-v-on-windows-or-windows-server
  - Device discovery: as for Windows Server.
- **Prioritise**
  - Predefined **Hyper-V Server** classification (High): https://learn.microsoft.com/en-us/security-exposure-management/predefined-classification-rules-and-levels
  - Link to `current-threats-microsoft.html#hyper-v`. This is the auto-generated id of `### Hyper-V`; check the build resolves it.
- **Patch**
  - `Add-CauClusterRole` and `Invoke-CauRun`; each node goes into maintenance mode and its roles move off. Evidence: https://learn.microsoft.com/en-us/windows-server/failover-clustering/cluster-aware-updating
  - "Not for SQL Server availability group nodes": https://learn.microsoft.com/en-us/sql/database-engine/availability-groups/windows/upgrading-always-on-availability-group-replica-instances
  - One month, or 48 hours at ML3: E8.
- **Harden:** the machine configuration baseline policy (as for Windows Server).
- **Validate**
  - `Get-CauReport -Last -Detailed`: the parameter set `[-Last] [-Detailed]` is documented, but no example on the page uses that exact combination. Evidence: https://learn.microsoft.com/en-us/powershell/module/clusterawareupdating/get-caureport
  - Defender Vulnerability Management rescan.

### microsoft-sql-server.md
- **Discover**
  - Arc installs the SQL extension automatically: https://learn.microsoft.com/en-us/sql/sql-server/azure-arc/deployment-options
  - The portal lists name, version, edition, cores and host OS; `microsoft.azurearcdata/sqlserverinstances` with `properties.version`. Evidence: https://learn.microsoft.com/en-us/sql/sql-server/azure-arc/view-inventory
  - `SERVERPROPERTY('ProductVersion')` and `('ProductUpdateLevel')`: https://learn.microsoft.com/en-us/sql/t-sql/functions/serverproperty-transact-sql
- **Prioritise**
  - **Database Server** classification (Medium); there is no SQL-specific one. Evidence: predefined-classification page.
  - Link to `#sql-server` on current threats.
  - **Scanner** = **SQL Vulnerability Assessment**: https://learn.microsoft.com/en-us/azure/defender-for-cloud/sql-azure-vulnerability-assessment-find
- **Patch**
  - **Updates > Settings > Enable Microsoft updates**: https://learn.microsoft.com/en-us/azure/azure-sql/virtual-machines/azure-update-manager-sql-vm
  - Automated Patching retires 17 Sep 2027: https://learn.microsoft.com/en-us/azure/azure-sql/virtual-machines/windows/automated-patching
  - **SQL Server Configuration > Update**: Important and Critical only; Software Assurance or pay-as-you-go. Evidence: https://learn.microsoft.com/en-us/sql/sql-server/azure-arc/update
  - Availability group order (remote secondaries, local secondaries, fail over, old primary); Cluster-Aware Updating not supported. Evidence: the AG upgrade page above.
- **Harden:** **Add all results as baseline**. Evidence: https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-sql-on-machines-vulnerability-assessment
- **Validate**
  - Build check: the SERVERPROPERTY and view-inventory pages.
  - Test restores, then `DBCC CHECKDB`: https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/back-up-and-restore-of-sql-server-databases. Quote: "After you restore the backup, run DBCC CHECKDB…"

### microsoft-azure.md
- **Discover**
  - `resourcecontainers | where type =~ 'microsoft.resources/subscriptions'`: https://learn.microsoft.com/en-us/azure/governance/resource-graph/reference/supported-tables-resources (the samples-by-table page uses the same filter).
  - Public IP query adapted from the starter sample: https://learn.microsoft.com/en-us/azure/governance/resource-graph/samples/starter
  - **Cloud security explorer** and **Attack path analysis** (Defender CSPM): https://learn.microsoft.com/en-us/azure/defender-for-cloud/how-to-manage-cloud-security-explorer
- **Prioritise**
  - **Risk level** needs Defender CSPM: https://learn.microsoft.com/en-us/azure/defender-for-cloud/risk-prioritization
  - **Service Health > Security advisories**; Owner or Contributor needed to see impacted resources. Evidence: https://learn.microsoft.com/en-us/azure/service-health/security-advisories-elevated-access
  - Security advisories alert: https://learn.microsoft.com/en-us/azure/service-health/alerts-activity-log-service-notifications-portal
- **Patch**
  - Dynamic scopes: the dynamic-scope page.
  - The two `Configure periodic checking for missing system updates…` policy names: https://learn.microsoft.com/en-us/azure/update-manager/periodic-assessment-at-scale
  - **Advisor > Workbooks > Gallery > Service Retirement**: https://learn.microsoft.com/en-us/azure/advisor/advisor-workbook-service-retirement
- **Harden:** **Create Remediation Task** for `deployIfNotExists` and `modify`. Evidence: https://learn.microsoft.com/en-us/azure/governance/policy/how-to/remediate-resources
- **Validate:** the query-logs page.

### microsoft-windows-11.md
- **Discover**
  - **Devices > By platform > Windows**: path taken from https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-update-rings
  - **Managed by** = **Unknown** and **Onboarding status**: https://learn.microsoft.com/en-us/defender-endpoint/machines-view-overview
  - EOS tags: tvm-end-of-support-software.
- **Prioritise**
  - **Health > Windows release health** (Windows Enterprise E3/E5 or Education A3/A5): https://learn.microsoft.com/en-us/windows/deployment/update/check-release-health
  - Threat filters and zero day: tvm-weaknesses and tvm-zero-day-vulnerabilities.
- **Patch**
  - Default **Test** and **Last** rings, up to 15: https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/deploy/windows-autopatch-groups-overview
  - Autopatch **Pause** (up to 8 hours to apply; resume by re-approving): https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-overview
  - Intune **Pause** (35 days) and **Uninstall**: manage-update-rings.
- **Harden**
  - **Per setting status** (Error, Conflict): https://learn.microsoft.com/en-us/intune/device-security/security-baselines/monitor-baselines
  - Secure Score for Devices, with partial Intune support: https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-microsoft-secure-score-devices
- **Validate**
  - **Quality update status report** (**Up to Date**, **Not up to Date**, **Not Ready**): https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/monitor/windows-autopatch-windows-quality-and-feature-update-reports-overview
  - **Reports > Windows Updates > Windows Update Distribution Report**: https://learn.microsoft.com/en-us/intune/device-updates/windows/monitor-quality-updates

### microsoft-intune.md
- **Discover**
  - **Devices > All devices** (standard Intune path; no page fetched).
  - **Managed by** filter: machines-view-overview.
  - **Apps > Monitor > Discovered apps** (App inventory is its intended replacement): https://learn.microsoft.com/en-us/intune/app-management/discovered-apps
- **Prioritise**
  - **Settings > Endpoints > General > Advanced features > Microsoft Intune connection**, **Request remediation**, **Endpoint security > Security tasks**; Intune Plan 1. Evidence: https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-remediation and https://learn.microsoft.com/en-us/intune/device-security/microsoft-defender/remediate-vulnerabilities
  - **Tenant administration > Tenant Status > Service health and message center**: https://learn.microsoft.com/en-us/intune/governance/tenant-status
- **Patch**
  - `Deadline for quality updates` (0–30) and `Grace period` (0–7): https://learn.microsoft.com/en-us/intune/device-updates/windows/ref-update-ring-settings
  - Pause and Uninstall: manage-update-rings.
  - Enterprise App Management (Intune Suite or standalone add-on): https://learn.microsoft.com/en-us/intune/app-management/deployment/enterprise-app-management
- **Harden:** monitor-baselines.
- **Validate:** monitor-quality-updates, the Autopatch reports page, and Security tasks (as above).

### microsoft-virtual-desktops.md
- **Discover**
  - `Get-AzWvdSessionHost` returns `OSVersion`, `AgentVersion`, `UpdateState` and `Status`. Evidence (ISessionHost output type): https://learn.microsoft.com/en-us/dotnet/api/microsoft.azure.powershell.cmdlets.desktopvirtualization.models.isessionhost
  - Cloud PCs through **Devices > All devices**.
- **Prioritise:** tvm-weaknesses.
- **Patch**
  - **Manage session host update > New update** > **Schedule update now**; Pause, Resume, Cancel, Retry; pooled host pools with a session host configuration only. Evidence: https://learn.microsoft.com/en-us/azure/virtual-desktop/session-host-update-configure
  - **Scheduled Agent Updates**: two 2-hour windows, off by default. Evidence: https://learn.microsoft.com/en-us/azure/virtual-desktop/scheduled-agent-updates
- **Harden**
  - Windows 365 Security Baseline: https://learn.microsoft.com/en-us/intune/device-security/security-baselines/overview
  - `Azure Virtual Desktop hostpools should disable public network access`: built-in-policies page.
- **Validate:** `Get-AzWvdSessionHostManagementsUpdateStatus` is on the session-host-update-configure page (checked by curl).

### microsoft-exchange-server.md
- **Discover**
  - `Get-Command Exsetup.exe | ForEach-Object {$_.FileVersionInfo}`, and `Get-ExchangeServer | Format-List Name,Edition,AdminDisplayVersion` doesn't show SUs. Evidence: https://learn.microsoft.com/en-us/exchange/new-features/build-numbers-and-release-dates (already a source)
  - `-BuildHtmlServersReport`: https://microsoft.github.io/CSS-Exchange/Diagnostics/HealthChecker/
  - Internet-facing tag: investigate-machines.
- **Prioritise**
  - Exchange Team Blog: https://techcommunity.microsoft.com/category/exchange/blog/exchange
  - **Exchange** classification (Medium): predefined-classification page.
  - `HealthChecker.ps1 -VulnerabilityReport` (JSON): HealthChecker page.
  - Link to `#exchange-server` (already used on the site).
- **Patch**
  - `StartDagServerMaintenance.ps1`, `Set-ServerComponentState <server> -Component ServerWideOffline -State Inactive -Requester Maintenance`, `StopDagServerMaintenance.ps1`: https://learn.microsoft.com/en-us/exchange/high-availability/manage-ha/manage-dags
  - 48 hours: E8.
- **Harden:** `ExchangeExtendedProtectionManagement.ps1 -ShowExtendedProtection`: https://microsoft.github.io/CSS-Exchange/Security/ExchangeExtendedProtectionManagement/
- **Validate:** Health Checker and the build numbers page.

### microsoft-exchange-online.md
- **Discover**
  - `Get-AcceptedDomain`: https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/get-accepteddomain
  - `Get-InboundConnector`: https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/get-inboundconnector
  - `Get-OutboundConnector`: https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/get-outboundconnector
  - **Reports > Mail flow > SMTP AUTH clients**: https://learn.microsoft.com/en-us/exchange/monitoring/mail-flow-reports/mfr-smtp-auth-clients-report
  - `Get-CASMailbox` `PopEnabled` and `ImapEnabled`: https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/get-casmailbox (checked by curl; not added to sources)
- **Prioritise**
  - **Health > Message center**, weekly digest, tags **Retirement** and **Admin impact**, Planner sync. Evidence: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/message-center ("Plan for change" is a category, not a tag, so it isn't used.)
  - Secure Score **Recommended actions**: https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score-improvement-actions (not added to sources)
- **Patch:** cross-links only. The SMTP AUTH and EWS dates come from sources already on the page.
- **Harden**
  - `Invoke-SCuBA -ProductNames exo`: https://github.com/cisagov/ScubaGear/blob/main/docs/configuration/parameters.md
  - Configuration analyzer path and tabs: https://learn.microsoft.com/en-us/defender-office-365/configuration-analyzer-for-security-policies
- **Validate**
  - `Get-TransportConfig` and `SmtpClientAuthenticationDisabled`: the existing SMTP AUTH source.
  - Microsoft 365 Backup (pay-as-you-go; restores are free): https://learn.microsoft.com/en-us/microsoft-365/backup/backup-overview

### microsoft-sharepoint-server.md
- **Discover**
  - `Get-SPProduct -Local`: https://learn.microsoft.com/en-us/powershell/module/sharepoint-server/get-spproduct
  - Central Administration **Upgrade and Migration**: https://learn.microsoft.com/en-us/sharepoint/upgrade-and-update/install-a-software-update
  - `Get-SPServer`: https://learn.microsoft.com/en-us/powershell/module/sharepoint-server/get-spserver (exists; not added to sources)
  - `Get-SPAlternateURL -Zone Internet` and `-Zone Extranet`: https://learn.microsoft.com/en-us/powershell/module/sharepoint-server/get-spalternateurl
- **Prioritise**
  - Subscription Edition update history: https://learn.microsoft.com/en-us/officeupdates/sharepoint-updates
  - **SharePoint Server** classification (Medium): predefined-classification page.
  - Link to `#sharepoint-server` on current threats.
- **Patch**
  - Zero downtime patching needs a highly available farm; MinRole is optional. Evidence: https://learn.microsoft.com/en-us/sharepoint/upgrade-and-update/sharepoint-server-2016-zero-downtime-patching-steps
  - `Backup-SPFarm -Directory <folder> -BackupMethod Full`: https://learn.microsoft.com/en-us/sharepoint/administration/back-up-a-farm
  - 48 hours: E8.
- **Harden:** AMSI Configuration and the Machine Key Rotation Job, from existing sources.
- **Validate**
  - **Check upgrade status**: install-a-software-update.
  - `Restore-SPFarm -Directory <folder> -RestoreMethod Overwrite`: https://learn.microsoft.com/en-us/sharepoint/administration/restore-a-farm
  - Restore testing cited to E8 (see Uncertain).

### microsoft-sharepoint-online.md
- **Discover:** `Get-SPOSite -Limit All`; `SharingCapability` and `SensitivityLabel` aren't populated with `-Limit`, so use `-Identity`. Evidence: https://learn.microsoft.com/en-us/powershell/module/sharepoint-online/get-sposite
- **Prioritise:** prioritise-copilot-access link; Message center (as above).
- **Patch**
  - Insiders, Production (default), Deferred; Deferred installs automatically after 60 days. Evidence: https://learn.microsoft.com/en-us/sharepoint/sync-client-update-process
  - Add-ins and Azure ACS retired 2 Apr 2026: https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/retirement-announcement-for-add-ins and https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/retirement-announcement-for-azure-acs
- **Harden:** `Invoke-SCuBA -ProductNames sharepoint` (ScubaGear parameters page).
- **Validate**
  - `Get-SPOTenant | Format-List SharingCapability,OneDriveSharingCapability,DefaultSharingLinkType,RequireAnonymousLinksExpireInDays` (see Uncertain).
  - Microsoft 365 Backup.

### microsoft-teams.md
- **Discover**
  - The Pro Management portal holds the Android device inventory from Jun 2026. Access needs a Teams Rooms Pro, Basic or Standard, or Teams Shared Space licence, or an enrolled device. Evidence: https://learn.microsoft.com/en-us/microsoftteams/rooms/aboutunifieddevicemanagement-pmp1
  - **Analytics & reports > Usage reports** > **View reports** > **Apps usage**: https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/app-usage-report
  - `Get-CsTenantFederationConfiguration`: https://learn.microsoft.com/en-us/powershell/module/microsoftteams/get-cstenantfederationconfiguration
- **Prioritise:** Message center and Secure Score (as for Exchange Online).
- **Patch**
  - Teams updates twice a month; clients more than three months old get a blocking page. Evidence: https://learn.microsoft.com/en-us/microsoftteams/teams-client-update
  - Staging, General and Executive rings (Teams Rooms Pro); Basic and legacy licences use the nightly window. Evidence: https://learn.microsoft.com/en-us/microsoftteams/rooms/update-management
  - **Updates > Update management > Android updates**: https://learn.microsoft.com/en-us/microsoftteams/rooms/androidupdatemanagementinpmp
  - Office 365 connectors retired May 2026: https://devblogs.microsoft.com/microsoft365dev/retirement-of-office-365-connectors-within-microsoft-teams/
- **Harden:** `Invoke-SCuBA -ProductNames teams`.
- **Validate:** updates complete within 60 days (update-management page).

## Uncertain: needs expert review

1. **Existing Teams line now looks outdated (not changed; adding only).** Teams Harden > Teams Rooms says "Change the local admin password on Teams Android devices (Teams admin center configuration profile). Manage their firmware updates there too."
   - Microsoft Learn says Android device management is moving from the Teams admin center to the Pro Management portal.
   - Teams Rooms on Android, panels and SIP devices moved by end of Nov 2026; phones by 15 Dec 2026.
   - The content owner should update that line.
2. **Defender Vulnerability Management licence tier.** I couldn't confirm whether the EOS tags, the **Zero day** tag and the Threats filters are in core Defender Vulnerability Management (Defender for Endpoint Plan 2, Defender for Servers) or need the premium add-on. The pages say "(Defender for Servers)" or "(Defender for Endpoint Plan 2)".
3. **Exposure Management licence.** The licence for Microsoft Security Exposure Management critical assets wasn't confirmed, so I left no tier in the brackets. "Raise it" (Exchange, SharePoint, Hyper-V and database servers) is our advice, not Microsoft's.
4. **No native CISA KEV tag** in Defender Vulnerability Management docs. KEV triage relies on the CISA catalogue email subscription.
5. **Security Update Guide email notifications** need a personal Microsoft account; work or school accounts aren't accepted (MSRC FAQ). The page says "Microsoft account only". The RSS feed (`api.msrc.microsoft.com/update-guide/rss`) works but isn't documented, so it isn't used.
6. **`Get-SPOTenant` property names** are inferred from the `Set-SPOTenant` parameter names, which were confirmed. The Get page doesn't list output properties.
7. **Secure Score:** Learn doesn't document a product filter, so the pages say "each shows its product".
8. **Exchange Team Blog URL** returns 200, but the page renders with JavaScript and its title wasn't confirmed.
9. **SharePoint farm restore testing:** SharePoint docs don't explicitly say to test restores. The control cites E8 regular backups, and the E8 link was added to the sources.
10. **Arc SQL inventory:** Resource Graph shows version only, with no edition or CU property, so update level comes from `SERVERPROPERTY('ProductUpdateLevel')`. The per-rule SQL vulnerability assessment recommendations (**Scanner** filter) are a preview experience; the old single recommendation is deprecated.
11. **Not used, because they weren't verified:**
    - `(Get-SPFarm).BuildVersion` (third-party sources only)
    - the cloud security explorer template name (only in a Learn training module)
    - the Windows 365 "All Cloud PCs" path
    - `Get-VM` `Generation`, `Get-VMSecurity` `TpmEnabled` and `Get-VMFirmware` `SecureBoot` output properties
    - Enterprise App Management in Microsoft 365 E3/E5 (no Learn evidence; the page says Intune Suite or standalone add-on)
12. **Anchors:** `current-threats-microsoft.html#hyper-v`, `#sql-server` and `#sharepoint-server` rely on pandoc auto-ids for `### Hyper-V`, `### SQL Server` and `### SharePoint Server`. Check the build reports no missing anchors.
13. **AVD Azure Policy:** `Azure Virtual Desktop hostpools should disable public network access` is right only where Private Link is used. The control says "(Audit) where you use Private Link".
