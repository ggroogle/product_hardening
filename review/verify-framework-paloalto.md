# Verification of the framework controls on the Palo Alto pages (2026-12-15)

Scope: the 81 new controls listed in the scratchpad `framework-added/paloalto-*.md` files, checked against live docs.paloaltonetworks.com, cortex-docs.paloaltonetworks.com and security.paloaltonetworks.com. Only new lines and the sources lines were edited. I didn't run build.py.

**Result:** 81 checked, 17 fixed, 1 removed. Every capability link resolves to a file in `guide/content/topics/`. `::: sources` is still the last block on every page. No CVE numbers appear in control text.

## Shared checks (all pages)

- **Advisory product filters.** I fetched https://security.paloaltonetworks.com/ and confirmed these filter values exist: PAN-OS, Panorama, GlobalProtect App, User-ID Agent, Prisma Access, Prisma Access Agent, Prisma SD-WAN, Prisma SD-WAN ION, Cortex XDR, Cortex XDR Agent, Cortex XDR Broker VM, Cortex XSIAM, Cortex Cloud and Strata Cloud Manager. The page also has the RSS feed (`rss.xml`) and a Subscribe link.
- **Customer Support Portal list of devices with internet-exposed management (uncertain item).** Confirmed by https://security.paloaltonetworks.com/CVE-2024-0012:
  - Path: `Products → Assets → All Assets → Remediation Required`
  - Devices are "tagged with PAN-SA-2024-0015 with a last seen timestamp in UTC".
  - "This list may not be complete."
  - The section heading is "Required Configuration for Exposure". "Required Configuration" in the controls is an acceptable short form.
- **PAN-OS advisories have Prisma Access rows.** Confirmed by https://security.paloaltonetworks.com/CVE-2026-0342 (rows for Prisma Access 12.1, 11.2 and 10.2).
- **Timeframes.** The E8 timeframes match the `framework.md` table:
  - 48 hours: internet-facing network devices.
  - 2 weeks (48 hours at ML3): security products.
  - "Same day" comes from framework.md loop step 2, not from E8.
  - Cortex Cloud's grace period uses "your recorded target".

## paloalto-ngfw.md (15 checked, 3 fixed, 1 removed)

Verified as written:
- **Managed Devices Summary columns and Status indicators** (Device State, HA Status, Shared Policy, Template, Last Commit State): https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-managed-devices-summary/managed-firewall-information
- **NGFW List** (includes Panorama; filters for model, software version and serial number; License Details show expiry; AIOps for NGFW Free or Premium): https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/ngfw-devices
- **`Insights > PAN-OS CVEs`** (impacted devices by enabled features, Generate Upgrade Recommendations, SCM Essentials or AIOps for NGFW Premium or SCM Pro): https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/pan-os-cve
- **PAN-OS Known Vulnerability incident** in `Incidents > Incidents`: https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/security-posture/assess-vulnerabilities
- **Staged upgrades:**
  - Panorama and Log Collectors before firewalls; Validate, Deploy and Install; the export config bundle path: https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/upgrade-the-firewall-pan-os-from-panorama/upgrade-firewalls-when-panorama-is-internet-connected
  - SCM Software Update Grouping Rules and Schedules: https://docs.paloaltonetworks.com/ngfw/getting-started/manage-your-ngfws/upgrade-cloud-managed-ngfws
- **Software patches** (both Panorama and firewall on 12.1.4+; Include Patch; revertible): https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/deploy-updates-to-firewalls-log-collectors-and-wildfire-appliances-using-panorama/install-a-pan-os-software-patch-panorama-managed-devices
- **Downgrade within a maintenance release keeps the config:** https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/downgrade-pan-os/downgrade-a-firewall-to-a-previous-maintenance-release
- **Revert content:** https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/panorama-dynamic-updates-revert-content
- **Compliance Center** (Essential Eight, CloudConnector 3.0.0+, SCM Pro, incidents with remediation): https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/compliance-center
- **Vulnerability Protection exceptions** (Show all signatures, Action): https://docs.paloaltonetworks.com/advanced-threat-prevention/administration/configure-threat-prevention/create-threat-exceptions

Fixes:
1. **HA upgrade order (uncertain item 1).**
   - Before: "Manual: clear Preemptive, suspend and upgrade one peer, make it functional, then the other." and "Strata Cloud Manager schedule, enabled by Support".
   - After: "Manual: clear Preemptive, suspend and upgrade the active (primary) peer, unsuspend it, then upgrade the other." and "feature flag enabled by Support".
   - Evidence:
     - Manual order: the HA pair page says "you must suspend (fail over) and upgrade the active (primary) peer first": https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/upgrade-the-firewall-pan-os/upgrade-an-ha-firewall-pair
     - Orchestration goes passive first and is "available PAN-OS 12.1.2 and later" (same page and https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/manage-software-and-content-updates).
     - SCM: "This feature is behind a feature flag… contact Palo Alto Networks Support": https://docs.paloaltonetworks.com/ngfw/getting-started/manage-your-ngfws/upgrade-cloud-managed-ngfws/ha-upgrade-orchestration
2. **PAN-OS Shield.**
   - Before: "PAN-OS 12.2.2+: PAN-OS Shield on (`Objects > PAN-OS Shield > Vulnerability Protection`)."
   - After: "PAN-OS 12.2.2+ with GlobalProtect: PAN-OS Shield enabled (off by default)."
   - Evidence: the doc says it "provides vulnerability protection for firewalls with GlobalProtect gateway or portal" and is disabled by default. The quoted path is where the read-only profile sits, not where you turn the feature on. https://docs.paloaltonetworks.com/ngfw/administration/security-settings/panos-shield
3. **Compliance Center line.** It now carries the `harden-baselines` link, because the line that held it was removed (see Removed).

Removed:
- **"Email the daily Best Practices report to the firewall team (Strata Cloud Manager)."**
  - Reason: it duplicates the existing Validate control "Run the Best Practice Assessment regularly (Strata Cloud Manager)". The menu path is also unconfirmed (see Prisma Access).
  - Its orphaned "Built-In Best Practices" source was removed from the sources line.

## paloalto-panorama.md (13 checked, 3 fixed)

Verified as written:
- **Log Collectors: `show system info`:** https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/deploy-updates-to-firewalls-log-collectors-and-wildfire-appliances-using-panorama/deploy-an-update-to-log-collectors-when-panorama-is-internet-connected
- **Panorama HA: passive peer first, then suspend the primary:** https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/install-content-and-software-updates-for-panorama/install-updates-for-panorama-with-ha-configuration
- **Dynamic Updates > Schedules** (Download and Install, Select Devices): https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/schedule-dynamic-content-updates
- **Revert content** (filter by Device Groups and HA Status; "Group HA pairs").

Fixes:
1. **Panorama HA suspend path.**
   - Before: `Operational Commands > Panorama High Availability > Suspend local Panorama`
   - After: `Panorama > High Availability` > Operational Commands > Suspend local Panorama
   - Evidence: the Panorama HA upgrade page above ("Operational Commands section under High Availability").
2. **Content threshold wording.**
   - Before: "Security-first: download-and-install with a 6 to 12 hour threshold…"
   - After: "Security-first: a 6 to 12 hour installation threshold, staggered by device group or location."
   - Evidence: the Panorama Schedules dialog has no threshold field. Palo Alto says Panorama can "push staggered schedules and installation thresholds": https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/software-and-content-updates/best-practices-for-app-and-threat-content-updates/best-practices-security-first
3. **Device History removed from the Validate line.**
   - Before: "…every firewall and HA peer; Device History for the record. Panorama and Log Collectors too."
   - After: "…every firewall and HA peer. Panorama and Log Collectors too (`show system info`)."
   - Evidence: "Device History" isn't on the Managed Devices Summary help page (managed-firewall-information), and a search found no such feature.

## paloalto-globalprotect.md (10 checked, 1 fixed)

Verified as written:
- **GlobalProtect log fields** Client Version, Client OS, Client OS Version and Host ID: https://docs.paloaltonetworks.com/ngfw/administration/monitoring/use-syslog-for-monitoring/syslog-field-descriptions/globalprotect-log-fields
- **`Device > GlobalProtect Client`, Currently Activated:** https://docs.paloaltonetworks.com/ngfw/help/12-1/globalprotect/device-globalprotect-client/managing-the-globalprotect-agent-software
- **GlobalProtect staggered upgrade (uncertain item 6).** This now holds for firewall-hosted portals too, not only Prisma Access:
  - The PAN-OS 12.1 help page "GlobalProtect Portals Agent App Tab" sits under `Network > GlobalProtect > Portals > Agent`. It documents Allow User to Upgrade GlobalProtect App with the options Disallow, Allow Manually, Allow with Prompt (default), Allow Transparently and Internal.
  - Agent configs are matched top-down by Config Selection Criteria.
  - Sources: https://docs.paloaltonetworks.com/ngfw/help/12-1/globalprotect/network-globalprotect-portals/globalprotect-portals-agent-configuration-tab/globalprotect-portals-agent-app-tab (added to sources) and the stagger page.

Fixes:
1. **PAN-OS Shield.**
   - Before: "PAN-OS 12.2.2+: PAN-OS Shield on."
   - After: "PAN-OS 12.2.2+: PAN-OS Shield enabled (off by default)."
   - Evidence: the panos-shield page.

## paloalto-prisma-access.md (11 checked, 4 fixed)

Verified as written:
- **Version fields** in SCM General Information and in Panorama Service Setup: https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/view-prisma-access-software-versions
- **Notification profile, `Configuration > Prisma Access Upgrades`, and Upgrade Status by Tenants** (Scheduled, Started, In Progress, Re-trying, Success): https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/use-the-prisma-access-app-to-get-upgrade-alerts-and-updates
- **Panorama-managed stagger** (Mobile_User_Template, GlobalProtect_Portal): the stagger page.
- **Compliance Center** covers NGFW and Prisma Access.

Fixes:
1. **Discover: field names (uncertain item 7).**
   - Before: "Client Version and Client OS Version"
   - After: "GlobalProtect Client Version and Endpoint OS Version"
   - Evidence: the Strata Logging Service schema names the fields `endpoint_gp_version` "GLOBALPROTECT CLIENT VERSION" and `endpoint_os_version` "ENDPOINT OS VERSION". https://docs.paloaltonetworks.com/strata-logging-service/log-reference/network-logs/network-globalprotect-log (added to sources)
2. **Validate: same field-name fix** ("GlobalProtect Client Version").
3. **Urgent upgrade control.** It was wrong and partly duplicated existing lines.
   - Before: "Handle urgent upgrade emails as a pre-approved emergency change. Check Upgrade Preferences in `Configuration > Prisma Access Upgrades`; afterwards check allow lists for Mobile Users GlobalProtect IP addresses."
   - After: "Before each dataplane upgrade, confirm your allow lists cover every Mobile Users GlobalProtect address. Retrieve all active gateway and portal IP addresses and add any missing; urgent CVE upgrades run under a pre-approved emergency change."
   - Evidence: Palo Alto says to do the allow-list check *before* the upgrade ("retrieve all active gateway and portal IP addresses before the upgrade… Verify that you have added those addresses to your allow lists"): https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/upgrade-your-prisma-access-dataplane
   - Upgrade Preferences and urgent upgrades were already covered by the existing lines "Set dataplane upgrade preferences…" and "Let urgent security upgrades go ahead".
4. **Best Practices dashboard path (uncertain item 4).**
   - Before: "Best Practices dashboard: share as PDF on a schedule"
   - After: "Best Practices dashboard under `Insights > Posture`: share as PDF and schedule delivery"
   - Evidence:
     - The daily report, PDF and scheduled delivery are from https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/overview/built-in-best-practices
     - The `Insights > Posture` location: SCM's posture dashboards (Compliance Center, Zero Trust Posture Center) sit there. The old Best Practices doc URL https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/best-practices-in-ngfw/best-practices now renders "Insights: Zero Trust Posture Center" (`Insights > Posture > Zero Trust Posture Center`, with a Best Practices section). The other Best Practices dashboard URLs return 404.
   - See human check 1.

## paloalto-prisma-sdwan.md (8 checked, 0 fixed)

All verified as written:
- **Bulk Software Upgrades** (at most 50 devices; Configure Schedule with Download Date and Upgrade Date): https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/upgrade-ion-device-software/bulk-device-software-upgrade
- **HA** (backup first, 40-point minimum gap, preemption on, restore roles): https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-branch-high-availability/upgrade-ion-devices-in-ha-configuration
- **Device Options screen** (Current version; Download Complete and Other filters; `dump software status`): https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/upgrade-ion-device-software/view-status-of-device-software-upgrade
- **Download Site Snapshot (YAML)**, Branch Sites or Data Centers: https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-sites/sase-bulk-site-configuration-template/download-a-site-snapshot
- **SCM ION Devices list columns** (Device Info, Software, State, Redundancy): https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/monitor-prisma-sd-wan-ion-devices
- **"Pilot sites first" (uncertain item 11)** is process advice, not a vendor claim. It's acceptable as written.

## paloalto-cortex-xdr.md (13 checked, 4 fixed)

Verified as written:
- **Endpoint groups** (`Inventory > Endpoints > Groups > +Add Group`; agent version is a dynamic filter; Export group to TSV): https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/set-up-endpoint-protection/define-endpoint-groups
- **Endpoint tags** usable in endpoint groups, policies and actions: https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/manage-endpoint-protection/manage-endpoint-tags
- **Broker VMs path:** https://cortex-docs.paloaltonetworks.com/cortex-xdr/migrate-to-a-new-broker-vm-image/standalone-broker-vm
- **Cortex Gateway Account Admin:** https://cortex-docs.paloaltonetworks.com/gateway-guide/readme
- **Host Insights Vulnerability Assessment** (path, Host Insights licence, Host Inventory Data Collection, "View affected endpoints"): https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/harden-endpoint-security/vulnerability-assessment
- **Upgrade Agent Version** (5,000 per action; a failed upgrade keeps the installed version): https://cortex-docs.paloaltonetworks.com/cortex-xdr/insights-and-tips-cortex-xdr/endpoint-and-cortex-xdr-agent-management/cortex-xdr-agent-upgrade-and-rollout-control
- **Broker VM automatic upgrades recommended:** https://security.paloaltonetworks.com/CVE-2026-0304
- **Prevention profiles** (Export Profile, View policy Rules): https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/manage-endpoint-protection/manage-endpoint-prevention-profiles
- **Tenant update emails** (Management Audit Logs, Tenant Management, Upgrade Completed and Hotfix Completed): https://cortex-docs.paloaltonetworks.com/cortex-xdr/onboard-cortex-xdr/post-deployment-steps/set-up-your-environment/data-and-log-forwarding/forward-logs-and-data-from-cortex-xdr-to-external-services/set-up-email-notifications-for-tenant-updates

Fixes:
1. **Discover: column name (uncertain item 10).**
   - Before: "add the Version, Operational Status and Last upgrade status columns; filter by OS and export."
   - After: "add the Agent Version, Operational Status and Last upgrade status columns; filter by OS."
   - Evidence: the All Endpoints field is "Agent Version". There is no field named "Version". I couldn't verify an export option, so "and export" was dropped. https://cortex-docs.paloaltonetworks.com/cortex-xdr/detect-investigate-and-respond-to-threats/investigate-and-respond-to-cases/investigate-endpoints/manage-endpoints (added to sources)
2. **Upgrade rings (uncertain item).**
   - Before: "Map upgrade rings to endpoint groups. One Agent Settings profile per ring: control group Immediate, production Delayed, sensitive servers on Critical Environment; Agent Upgrade Scheduler days and hours per ring."
   - After: "Map each upgrade ring to an endpoint group. One Agent Settings profile per ring, assigned to its group by policy rule; Agent Auto-Upgrade Scheduling (days and hours) per ring."
   - Reason: Immediate or Delayed, Critical Environment and the phased rings already appear in three existing Patch lines on the page.
   - Evidence: in the profile, the scheduler is labelled "Scheduling" under Agent Auto-Upgrade, and a policy rule assigns the profile to a group. https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/set-up-endpoint-protection/set-up-endpoint-profiles-and-exception-rules/set-up-agent-settings-profiles
3. **Emergency push.**
   - Before: "Select endpoints or a group in All Endpoints > … track in `Investigation and Response > Response > Action Center`."
   - After: "Right-click endpoints in All Endpoints > … track in `Investigation & Response > Response > Action Center`."
   - Evidence: https://cortex-docs.paloaltonetworks.com/cortex-xdr/detect-investigate-and-respond-to-threats/investigate-and-respond-to-cases/investigate-endpoints/overview-of-the-action-center (added to sources). The rollout-control page says to right-click endpoints and doesn't mention groups.
4. **Validate.**
   - Before: "filter by Version"
   - After: "filter by Agent Version"
   - Evidence: the manage-endpoints page.

## paloalto-cortex-cloud.md (11 checked, 2 fixed)

Verified as written:
- **`Inventory > Assets > All Cloud Assets`** (cloud accounts per provider).
- **Owners** from the `owner` and `owned_by` tags and the ServiceNow CMDB.
- **Network exposure detection** questions.
- **Vulnerability policy** (+Add Policy, asset group scope, issue severity, generic policies at the bottom).
- **Vulnerability Management dashboard** (View Full Dashboard).
- **Kubernetes Connector Upgrade Strategy** (Latest Available Version (GA); One release before the latest one (N-1); Advanced).
- **Prevention policy path, actions and grace period in days.**
- **Policy 0**, "Ignored CVEs, Asset Groups, and Assets".
- Evidence: the cortex-docs URLs in the writer's log, all re-fetched.

Fixes:
1. **Discover.**
   - Before: "agents and their versions in All Endpoints"
   - After: "agents and their Agent Version in All Endpoints"
   - Evidence: the field name on the manage-endpoints page.
2. **Validate (uncertain item 8).**
   - Before: "Fixed CVEs gone from the asset on the Vulnerabilities and Vulnerable Assets pages after the next scan; agents at the target release (Last upgrade status in All Endpoints)."
   - After: "After the next scan, check the Vulnerabilities and Vulnerable Assets pages no longer list the fixed CVEs on the asset; agents at the target release (Agent Version and Last upgrade status in All Endpoints)."
   - Reason: it's now written as a check to run, not as a claim that findings clear automatically.

## For a human to check

1. **Best Practices dashboard path (Prisma Access Drift checks).** Open Strata Cloud Manager and confirm two things. First, whether Best Practices is a separate dashboard under `Insights > Posture` or a section of the Zero Trust Posture Center. Second, whether that view still offers scheduled PDF delivery. If not, change the line to "`Insights > Posture > Zero Trust Posture Center`, Best Practices section".
2. **Existing lines that now overlap new ones** (I didn't edit existing lines):
   - **NGFW Patch:** "Schedule content updates and subscribe to advisories" duplicates the subscription in the new Prioritise line. Consider dropping its "subscribe" clause.
   - **NGFW Validate:** "Run the Best Practice Assessment regularly". If you want scheduled email delivery, merge it into this line (the new drift line was removed).
   - **GlobalProtect Patch:** "Auto-upgrade the app after a pilot" and the new "Pilot app upgrades by user group" could merge into one line.
   - **Cortex XDR Patch:** the existing "Keep every agent on a supported release" says "Version column". The console field is "Agent Version".
3. **SCM software update path** on NGFW: `Configuration > NGFW and Prisma Access Setup > Software Update`. The doc text lost its separators, so confirm whether it reads "NGFW and Prisma Access > Setup" in the UI.
4. **HA Upgrade Orchestration minimum.** The "PAN-OS 12.1.2+" figure comes from the 11.1 HA page. It's probably the Panorama release, with firewall pairs on 10.2.x or later. Confirm in the 12.1 release notes if precision matters.
5. **Cortex Cloud Kubernetes Connectors path.** The doc gives "Data Sources & Integrations → Kubernetes → Kubernetes Connectors". The `Settings >` prefix follows Cortex XDR and is unconfirmed for Cortex Cloud.
6. **Broker VM automatic upgrades.** The advisory recommends turning them on but doesn't name the setting or say where it is. The control gives no path.
7. **Capability link text** roughly matches the titles. "Exposure scanning" → "Exposure validation with Tenable" and "Azure posture process" (on Cortex Cloud, which also covers AWS and Google Cloud) are the loosest matches.
