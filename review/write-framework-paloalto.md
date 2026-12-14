# Framework pillars added to the Palo Alto product pages (2026-12-15)

Scope: the 7 Palo Alto product files in `guide/content/products/`. For each file I added `## Discover` and `## Prioritise` before `## Patch`, process-at-scale controls at the end of `## Patch`, a `### Drift checks` block at the end of `## Harden`, and "prove it" controls at the end of `## Validate`. New source URLs are appended to the end of each file's `::: sources` line. I didn't run build.py.

**Checks run:**
- Every original line is still present and in the same order. A script compared each file against the snapshot taken before editing. The only changed line is the `**Sources:**` line, which was extended, not rewritten.
- Group order is Discover, Prioritise, Patch, Harden, Validate on all 7 pages. `::: sources` is still the last block.
- Each new pillar on every page links at least one capability page.
- `git diff` against HEAD also shows the earlier uncommitted regrouping (Admin access/Hardening/Monitoring to Harden/Validate). That change was already in the working tree; I didn't make it.

**Shared evidence** (used on several pages):

| Claim | Evidence |
|---|---|
| Advisory RSS feed `https://security.paloaltonetworks.com/rss.xml`; "Subscribe" link to Customer Support Portal preferences | https://security.paloaltonetworks.com/ (fetched; RSS returned 200, application/xml) |
| Advisory product filter names: PAN-OS, Panorama, GlobalProtect App, User-ID Agent, Prisma Access, Prisma Access Agent, Prisma SD-WAN ION, Prisma SD-WAN, Cortex XDR Agent, Cortex XDR, Cortex XDR Broker VM, Cortex XSIAM, Cortex Cloud, Strata Cloud Manager | Product filter values in the HTML of https://security.paloaltonetworks.com/ |
| Customer Support Portal `Products > Assets > All Assets > Remediation Required`, tag PAN-SA-2024-0015, last-seen timestamp, "may not be complete"; advisories have a "Required Configuration" section; "Ensure that all the listed Threat IDs are set to block mode" | https://security.paloaltonetworks.com/CVE-2024-0012 |
| `Insights > PAN-OS CVEs`: covers "all firewalls and Panorama onboarded to your tenant", impacted devices based on enabled features, Generate Upgrade Recommendations; licence: SCM Essentials, AIOps for NGFW Premium or SCM Pro | https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/pan-os-cve |
| PAN-OS Known Vulnerability incident in `Incidents > Incidents` | https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/security-posture/assess-vulnerabilities |
| NGFW List includes Panorama; filters for model, software version, serial number; License > Details shows expiry; AIOps for NGFW Free or Premium | https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/ngfw-devices |
| `Panorama > Managed Devices > Summary` columns: Device State, HA Status, Shared Policy, Template, Last Commit State, Software Version, Apps and Threat, GlobalProtect Client, Last Master Key Push | https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-managed-devices-summary/managed-firewall-information |
| Compliance Center: `Insights > Posture > Compliance Center`; Essential Eight in the framework marketplace; NGFW and Prisma Access; Panorama needs CloudConnector plugin 3.0.0+, which sends config on each local commit; SCM config processed every 3 minutes; SCM Pro; failed checks raise incidents with remediation | https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/compliance-center |
| Best Practices dashboard: daily reports, share as PDF and schedule delivery to your inbox; covers Panorama, NGFW and Panorama-managed Prisma Access | https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/overview/built-in-best-practices |
| Vulnerability Protection exceptions: `Objects > Security Profiles > Vulnerability Protection` > Exceptions > Show all signatures > Action | https://docs.paloaltonetworks.com/advanced-threat-prevention/administration/configure-threat-prevention/create-threat-exceptions |
| PAN-OS Shield: 12.2.2+, off by default, read-only profile under `Objects > PAN-OS Shield > Vulnerability Protection` | https://docs.paloaltonetworks.com/ngfw/administration/security-settings/panos-shield |
| E8 timeframes (48 hours for internet-facing network devices; security products 2 weeks, 48 hours at ML3) | `guide/content/framework.md` table (ASD Essential Eight maturity model) |
| "Same day" triage of advisories and KEV | `guide/content/framework.md` loop step 2 and the brief |

---

## paloalto-ngfw.md

**Discover (4)**
- Live inventory from `Panorama > Managed Devices > Summary`, reconciled against CSP `Products > Assets > All Assets`. Links discover-end-of-life. Evidence: managed-firewall-information and CVE-2024-0012.
- Cloud view in the SCM NGFW List (AIOps for NGFW Free or Premium). Evidence: ngfw-devices.
- CSP Remediation Required list (PAN-SA-2024-0015). Evidence: CVE-2024-0012.
- Record internet-facing services (Interface Mgmt profile, GlobalProtect, Authentication Portal, Response Pages). Links discover-attack-surface. These items come from the page's existing Harden lines.

**Prioritise (3)**
- Subscribe through RSS or CSP email. Evidence: advisories site.
- Same-day match against Required Configuration, with a decision and owner. Links prioritise-rapid-exposure and current-threats `#cybersecurity`.
- `Insights > PAN-OS CVEs` and the PAN-OS Known Vulnerability incident. Evidence: pan-os-cve and assess-vulnerabilities.

**Patch (4 added)**
- Staged upgrades: `Panorama > Device Deployment > Software` (Validate, Deploy, Install). Panorama and Log Collectors go before firewalls. Cloud-managed firewalls use Software Update Grouping Rules and Schedules under `Configuration > NGFW and Prisma Access Setup > Software Update`. Links patch-network-firmware. Evidence:
  - https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/upgrade-the-firewall-pan-os-from-panorama/upgrade-firewalls-when-panorama-is-internet-connected
  - https://docs.paloaltonetworks.com/ngfw/getting-started/manage-your-ngfws/upgrade-cloud-managed-ngfws
- HA one peer at a time. HA Upgrade Orchestration is in the Panorama Install dialog (PAN-OS 12.1.2+) and the SCM schedule (feature flag enabled by Support), and upgrades the passive or active-secondary peer first. The manual steps are Preemptive off, suspend, then make functional. Evidence:
  - https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/manage-software-and-content-updates
  - https://docs.paloaltonetworks.com/ngfw/getting-started/manage-your-ngfws/upgrade-cloud-managed-ngfws/ha-upgrade-orchestration
  - https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/upgrade-the-firewall-pan-os/upgrade-an-ha-firewall-pair
- Emergency change (E8: 48 hours). PAN-OS 12.1.4+ software patches through `Panorama > Device Deployment > Software` with Include Patch; they can be reverted. Evidence: https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/deploy-updates-to-firewalls-log-collectors-and-wildfire-appliances-using-panorama/install-a-pan-os-software-patch-panorama-managed-devices
- Rollback plan:
  - Export the config bundle from `Panorama > Setup > Operations > Export Panorama and devices config bundle` (upgrade-from-Panorama page).
  - A downgrade within a feature release doesn't need the config restored: https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/downgrade-pan-os/downgrade-a-firewall-to-a-previous-maintenance-release
  - Revert content from `Panorama > Device Deployment > Dynamic Updates`: https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/panorama-dynamic-updates-revert-content

**Harden, Drift checks (2)**
- Daily Best Practices report by email. Links harden-baselines. Evidence: built-in-best-practices.
- Compliance Center, Essential Eight framework (SCM Pro; CloudConnector 3.0.0+). Evidence: compliance-center.

**Validate (2 added)**
- Prove the fix: Software Version in Managed Devices Summary, no impacted devices in PAN-OS CVEs, external rescan. Links validate-exposure-tenable.
- Threat IDs active: content version, block action in Exceptions, profile on the rule, Threat log hits, PAN-OS Shield on 12.2.2+. Evidence: CVE-2024-0012, create-threat-exceptions, panos-shield.

## paloalto-panorama.md

**Discover (3)**
- Inventory from Managed Devices Summary.
- Log Collectors: `show system info` on each one's CLI. Evidence: https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/deploy-updates-to-firewalls-log-collectors-and-wildfire-appliances-using-panorama/deploy-an-update-to-log-collectors-when-panorama-is-internet-connected
- Reconcile against CSP assets. Links discover-end-of-life.
- SCM telemetry (NGFW List).
- CSP Remediation Required list.

**Prioritise (3)**
- Subscribe (Panorama, PAN-OS and Strata Cloud Manager filters).
- Same-day match, with Panorama as Tier 0. Links prioritise-rapid-exposure and `#cybersecurity`.
- PAN-OS CVEs across the estate.

**Patch (3 added)**
- Upgrade order: Panorama, then Log Collectors, then firewalls. For Panorama HA, upgrade the passive peer first and suspend the primary with `Operational Commands > Panorama High Availability > Suspend local Panorama`. Links patch-automation. Evidence: https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/install-content-and-software-updates-for-panorama/install-updates-for-panorama-with-ha-configuration and the upgrade-firewalls-from-Panorama page ("Upgrade Panorama and its Log Collectors ... before the managed firewalls").
- Stagger content updates with `Panorama > Device Deployment > Dynamic Updates > Schedules` (Download and Install, selected devices). Security-first guidance: 6 to 12 hour threshold, with staggered schedules and thresholds pushed per device group or location. Evidence:
  - https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/schedule-dynamic-content-updates
  - https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/software-and-content-updates/best-practices-for-app-and-threat-content-updates/best-practices-security-first
- Revert content from Panorama. Evidence: revert-content help page (filters by Device Groups and HA Status; Group HA pairs).

**Harden, Drift checks (2)**
- Shared Policy and Template synchronised, Last Commit State. Links harden-baselines. Evidence: managed-firewall-information.
- Compliance Center through the CloudConnector plugin.

**Validate (2 added)**
- Fixed release on every device, with Device History. Links validate-vmaas.
- PAN-OS CVEs shows no impacted devices, and the CSP Remediation Required list is empty.

## paloalto-globalprotect.md

**Discover (3)**
- Portals and gateways from `Network > GlobalProtect > Portals` and `Gateways` (interface, IP, zone). Links discover-attack-surface.
- Record the features advisories key on (SAML, authentication override cookies, Clientless VPN, login page).
- App versions:
  - GlobalProtect log fields Client Version, Client OS, Client OS Version and Host ID: https://docs.paloaltonetworks.com/ngfw/administration/monitoring/use-syslog-for-monitoring/syslog-field-descriptions/globalprotect-log-fields
  - `Device > GlobalProtect Client` Currently Activated: https://docs.paloaltonetworks.com/ngfw/help/12-1/globalprotect/device-globalprotect-client/managing-the-globalprotect-agent-software
  - Managed Devices Summary GlobalProtect Client column.

**Prioritise (2)**
- Subscribe (PAN-OS and GlobalProtect App filters).
- Same-day match against Required Configuration. Links prioritise-rapid-exposure and `#cybersecurity`.

**Patch (2 added)**
- Pilot app upgrades by user group:
  1. Clone DEFAULT.
  2. Add the pilot group in Config Selection Criteria.
  3. Set Allow User to Upgrade GlobalProtect App = Allow Transparently.
  4. Move the pilot config above DEFAULT.
  5. Set DEFAULT = Disallow until the pilot passes.

  Evidence: https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-mobile-users/mobile-users-globalprotect/globalprotect-app-upgrades/stagger-globalprotect-app-updates-panorama
- Emergency change (E8: 48 hours), HA one peer at a time. Links patch-network-firmware and the firewall checklist.

**Harden, Drift checks (1)**
- Portal and gateway settings in Panorama templates, with Template status in sync. Links harden-baselines.

**Validate (2 added)**
- Fixed release, Client Version in the GlobalProtect logs, and a rescan. Links validate-exposure-tenable.
- Threat IDs active, and PAN-OS Shield (12.2.2+).

## paloalto-prisma-access.md

**Discover (3)**
- Tenant versions:
  - SCM: `Configuration > NGFW and Prisma Access > Overview > General Information` (Prisma Access Version, PAN-OS, Release Type, Applications & Threat).
  - Panorama: `Panorama > Cloud Services > Configuration > Service Setup` (adds the plugin and active GlobalProtect app versions).

  Evidence: https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/view-prisma-access-software-versions
- App versions from Log Viewer GlobalProtect logs (Client Version). Links discover-end-of-life. Evidence: globalprotect-log-fields.
- External scan scope for portal, gateway and tunnel endpoints. Links discover-attack-surface.

**Prioritise (2)**
- Subscribe (Prisma Access, Prisma Access Agent and GlobalProtect App filters). An SCM notification profile is required for upgrade emails. Evidence: https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/use-the-prisma-access-app-to-get-upgrade-alerts-and-updates
- Check each PAN-OS advisory's Prisma Access row the same day. Links prioritise-rapid-exposure and `#networking`.

**Patch (2 added)**
- Urgent upgrade emails go to a pre-approved emergency change. Check Upgrade Preferences in `Configuration > Prisma Access Upgrades`. Check allow lists for Mobile Users GlobalProtect IP addresses after an urgent upgrade. Evidence: the alerts page and https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/upgrade-your-prisma-access-dataplane (already in sources).
- Panorama-managed: stagger GlobalProtect app updates on `GlobalProtect_Portal` (Mobile_User_Template). Links patch-automation. Evidence: stagger page.

**Harden, Drift checks (2)**
- Compliance Center (covers NGFW and Prisma Access; SCM Pro). Links harden-baselines.
- Daily Best Practices report by email.

**Validate (2 added)**
- `Configuration > Prisma Access Upgrades > Upgrade Status by Tenants` = Success, and General Information shows the fixed PAN-OS. Evidence: alerts page (status values: Scheduled, Started, In Progress, Re-trying, Success).
- Client Version in the logs. Links validate-vmaas.

## paloalto-prisma-sdwan.md

**Discover (2)**
- ION inventory:
  - SCM Insights ION Devices list (Device Info = type and serial, Software, State, Redundancy): https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/monitor-prisma-sd-wan-ion-devices
  - `Configuration > Prisma SD-WAN > ION Devices > Claimed`
  - Links discover-end-of-life.
- Internet-facing ION ports in the external scan scope. Links discover-attack-surface.

**Prioritise (2)**
- Subscribe (Prisma SD-WAN ION and Prisma SD-WAN filters).
- Same-day match, including conditions such as IPv6 enabled (from the existing current-threats networking section). Links prioritise-rapid-exposure and `#networking`.

**Patch (2 added)**
- Bulk Software Upgrades from `ION Devices > Claimed`: at most 50 devices per batch, with Configure Schedule (Download and Upgrade dates). Links patch-network-firmware. Evidence: https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/upgrade-ion-device-software/bulk-device-software-upgrade
- Branch HA: backup first, 40-point priority gap, preemption on. Evidence: https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-branch-high-availability/upgrade-ion-devices-in-ha-configuration

**Harden, Drift checks (1)**
- Download Site Snapshot (YAML) from `Configuration > Prisma SD-WAN > Branch Sites` (or Data Centers). Links harden-baselines. Evidence: https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-sites/sase-bulk-site-configuration-template/download-a-site-snapshot

**Validate (1 added)**
- Device Software Upgrade screen: Current version, status filters (Download Complete, Other), and CLI `dump software status`. Links validate-vmaas. Evidence: https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/upgrade-ion-device-software/view-status-of-device-software-upgrade

## paloalto-cortex-xdr.md

**Discover (4)**
- All Endpoints columns: Version, Operational Status, Last upgrade status. Evidence: monitor-agent-upgrade-status (existing page lines also use these).
- Dynamic endpoint groups by agent version (`Inventory > Endpoints > Groups > +Add Group`; Export group to TSV). Links discover-end-of-life. Evidence: https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/set-up-endpoint-protection/define-endpoint-groups
- Tenants in Cortex Gateway (Account Admin) and Broker VMs in `Settings > Configurations > Data Broker > Broker VMs`. Evidence:
  - https://cortex-docs.paloaltonetworks.com/gateway-guide/readme
  - https://cortex-docs.paloaltonetworks.com/cortex-xdr/migrate-to-a-new-broker-vm-image/standalone-broker-vm
- Endpoint tags. Evidence: https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/manage-endpoint-protection/manage-endpoint-tags

**Prioritise (3)**
- Subscribe (Cortex XDR Agent, Cortex XDR, Cortex XDR Broker VM and Cortex XSIAM filters).
- Same-day match. Links prioritise-rapid-exposure and `#cybersecurity`.
- `Inventory > Endpoints > Host Insights > Vulnerability Assessment` (Host Insights licence; Host Inventory Data Collection). Links prioritise-vuln-scanning. Evidence: https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/harden-endpoint-security/vulnerability-assessment

**Patch (3 added)**
- Upgrade rings mapped to endpoint groups through Agent Settings profiles (Immediate, Delayed, Agent Upgrade Scheduler). Links patch-automation. Evidence: the guidelines page already in sources.
- Emergency push with `Endpoint Control > Upgrade Agent Version`, up to 5,000 endpoints per action, tracked in `Investigation and Response > Response > Action Center`. Evidence: https://cortex-docs.paloaltonetworks.com/cortex-xdr/insights-and-tips-cortex-xdr/endpoint-and-cortex-xdr-agent-management/cortex-xdr-agent-upgrade-and-rollout-control and the guidelines page.
- Automatic Broker VM upgrades on. Evidence: https://security.paloaltonetworks.com/CVE-2026-0304

**Harden, Drift checks (1)**
- Export Profile and View policy Rules from `Inventory > Endpoints > Policy Management > Prevention > Profiles`. Links harden-baselines. Evidence: https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/manage-endpoint-protection/manage-endpoint-prevention-profiles

**Validate (2 added)**
- Last upgrade status = Failed and Last upgrade failure reason. A failed upgrade keeps the installed version. Evidence: monitor-agent-upgrade-status and rollout-control.
- Tenant upgrade and hotfix emails:
  - Path: `Settings > Configurations > General > Notifications > + Add Forwarding Configuration`
  - Settings: Management Audit Logs, Type Tenant Management, Subtype Upgrade Completed and Hotfix Completed.
  - Links validate-mdr.
  - Evidence: https://cortex-docs.paloaltonetworks.com/cortex-xdr/onboard-cortex-xdr/post-deployment-steps/set-up-your-environment/data-and-log-forwarding/forward-logs-and-data-from-cortex-xdr-to-external-services/set-up-email-notifications-for-tenant-updates

## paloalto-cortex-cloud.md

**Discover (3)**
- `Inventory > Assets > All Cloud Assets` (cloud accounts per provider). Links discover-azure-posture. Evidence: https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/cloud-inventory-and-environment/all-cloud-assets
- Owners from `owner` and `owned_by` tags or the ServiceNow CMDB. Evidence: https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/cloud-inventory-and-environment/asset-ownership
- Kubernetes Connectors in `Settings > Data Sources & Integrations > Kubernetes > Kubernetes Connectors`. Links discover-end-of-life. Evidence: the onboard-the-kubernetes-connector page already in sources.

**Prioritise (4)**
- Network exposure detection. Evidence: https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/network-exposure-detection/network-exposure-detection
- Issue-creation vulnerability policy scoped to an asset group (`Posture Management > Rules & Policies > Policies > Vulnerability Management` > +Add Policy; order matters). Links prioritise-vuln-scanning. Evidence: https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/vulnerability-management/vulnerability-policies/create-a-vulnerability-policy
- Vulnerability Management dashboard (`Posture Management > Vulnerability Management` > View Full Dashboard). Uses "set and record a target". Evidence: https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/vulnerability-management/vulnerability-management-in-cortex-cloud/vulnerability-management-dashboard
- Subscribe (Cortex Cloud and Cortex XDR Agent filters). Links `#cybersecurity`.

**Patch (2 added)**
- Kubernetes Connector Upgrade Strategy: Latest Available Version (GA) or One release before the latest one (N-1), with an Advanced schedule. Links patch-automation. Evidence: onboard-the-kubernetes-connector.
- Prevention policy with a block grace period:
  - Path: `Posture Management > Rules & Policies > Vulnerability Management > Vulnerability Policies - Prevention`
  - Options: Prevent new deployment requests or Fail the build; the grace period is set to "your recorded target".
  - Evidence: https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/vulnerability-management/vulnerability-policies/configure-a-block-grace-period

**Harden, Drift checks (1)**
- Review policy 0, Ignored CVEs, Asset Groups, and Assets. Links harden-baselines. Evidence: https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/vulnerability-management/vulnerability-policies/update-the-ignored-cves-asset-groups-and-assets-policy

**Validate (1 added)**
- Fixed CVEs gone from the Vulnerabilities and Vulnerable Assets pages, and agents at the target release. Links validate-vmaas.

---

## Uncertain or worth a second look

1. **HA upgrade order wording.** The manual HA page says to suspend and upgrade the active (primary) peer first. Orchestration upgrades the passive or active-secondary peer first. I wrote "one peer at a time" and gave both, without naming a manual order. The PAN-OS 12.1.2+ minimum for Panorama HA Upgrade Orchestration comes from the 11.1 HA page's summary. The 12.1 help page confirms the option exists but doesn't state a minimum.
2. **SCM HA Upgrade Orchestration** needs a feature flag that Support enables (per the doc). I wrote "enabled by Support".
3. **PAN-OS software patches.** The doc URL sits under the `pan-os/11-1` path but states PAN-OS 12.1.4+ (hotfix patching 12.1.4-h3+). I wrote 12.1.4+.
4. **Best Practices dashboard menu path.** Not confirmed on any fetched page, so I named the dashboard without a path. The page confirms daily reports and scheduled PDF delivery to an inbox.
5. **NGFW List "licence expiry".** The doc says the License column's Details shows installed licences and expiry dates. "Serial number" comes from the filter list.
6. **Stagger GlobalProtect app updates.** The source page is written for Panorama-managed Prisma Access. On the GlobalProtect page I applied the same portal agent-config mechanism to firewall portals (`Network > GlobalProtect > Portals > <portal> > Agent`). It's the same PAN-OS portal configuration, but that's an inference.
7. **Log Viewer GlobalProtect logs for Prisma Access.** The Client Version field is verified on the PAN-OS GlobalProtect log-fields page. I didn't separately verify that Strata Logging Service shows it under the same name. Prisma Access Agent version tracking was left out because I couldn't verify it.
8. **Cortex Cloud Validate.** Vulnerabilities and Vulnerable Assets pages are named in the ignored-CVEs doc. I didn't find a doc saying that findings clear automatically after a rescan, so the control's wording assumes they do.
9. **Cortex Cloud Kubernetes Connectors list.** The doc confirms where connectors appear, but not that the list shows a version column. The control only says to list them.
10. **Cortex XDR "Version" column.** The name follows the existing page line ("Check the Version column"). The upgrade-status columns are verified.
11. **Prisma SD-WAN.** No sequencing guidance (for example, data centre before branch) was found, so "pilot sites first" is process advice, not a Palo Alto statement.
12. **Capability pages.** The capability pages (`discover-*.html`, `prioritise-*.html` and so on) are being written in parallel and may not exist yet. build.py will report broken links until they do.
13. **"Same day".** The brief and framework.md require same-day triage. It isn't an E8 timeframe. E8's equivalent is the daily scan frequency for internet-facing services.
14. **CVE numbers in source link titles.** No CVE numbers appear in control text. Two new source link titles name an advisory (CVE-2024-0012 and CVE-2026-0304), following the existing pattern in these files' sources blocks.
