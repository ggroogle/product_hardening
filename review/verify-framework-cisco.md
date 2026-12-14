# Verification: framework controls on Cisco product pages (2026-12-15)

Scope: the 212 new control lines in the 17 `guide/content/products/cisco-*.md` files (as listed in `scratchpad/framework-added/cisco-*.md`), checked against live vendor pages, the writer's log (`review/write-framework-cisco.md`) and the rest of each page.

**Result: 212 checked, 24 fixed, 5 removed.** Only new lines were changed; a diff against the writer's pre-edit copies still shows 0 pre-existing lines changed or removed in every file. `::: sources` stays last in every file. build.py not run.

## Checks that apply to every page

- **Timeframes.** Every timeframe matches the E8 table in `framework.md#e8`: internet-facing network devices 48 hours; other network devices 1 month (48 hours at ML3); web browsers 2 weeks (48 hours at ML3); exploited flaws "the same day" (framework Prioritise step). Pages with no stated timeframe on "Pre-approve an emergency change" (Nexus Dashboard, UCS, Unified CM, Web appliance) only link to the E8 table. That's acceptable; nothing invented.
- **Capability links.** All 8 linked topic pages exist in `guide/content/topics/`. The link texts are close to the page titles: "Attack surface discovery" for *Attack surface and asset discovery*, "End-of-life tracking" for *End-of-life hardware and software review*, "Rapid exposure response" for *Rapid Exposure Assessment*, "Network firmware and appliance updates" (exact title), "Patch automation" for *Patch and config automation*, "Configuration baselines" for *Microsoft, Cisco and Palo Alto hardening baselines*, "Exposure validation" for *Exposure validation with Tenable*, and "Vulnerability management as a service" (exact title).
- **Shared lines.** My Notifications, the RSS feed and the openVuln API are covered by the Cisco Security Vulnerability Policy and developer.cisco.com/docs/psirt. The CISA KEV line was checked against the catalogue. ACI and NX-OS bundles are confirmed by the [ACI hardening white paper](https://www.cisco.com/c/en/us/td/docs/dcn/whitepapers/cisco-aci-hardening.html): "for Cisco ACI and NX-OS, bundles are released every fourth Wednesday of February and August". These are *security advisory* bundles, so the wording was changed to match (see Nexus below).
- **Style.** One line each, with a bold imperative and then a path or command. No CVE IDs in new lines. No US spellings outside Cisco UI labels and product names. No new Live Protect lines.

## Per file

### cisco-catalyst-standalone (14 checked, 0 fixed)
Verified on the Catalyst Center 3.3 user guide:
- Provision > Inventory: Software Image column (via Edit Table Columns) and Export.
- Tools > Discovery: CDP, LLDP, IP range and CIDR, with Daily or Weekly recurrence.
- Tools > Security Advisories > Scan Network: Now or Later; recurrence None, Daily or Weekly.
- Provision > Software Image Management: "Mark as standard", then Update Devices (distribution checks, activation checks, activation order, Now or Later).
- Compliance types, and Policy > Compliance Overview.

Install-mode commands are verified on [216231](https://cisco.com/c/en/us/support/docs/switches/catalyst-9300-series-switches/216231-upgrade-guide-for-cisco-catalyst-9000-sw.html): `install activate auto-abort-timer <30-1200>`, `install rollback to id 1`, and C = "Activated & Committed".

The writer was unsure about `system:running-config`. It is confirmed: the [config diff page](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/config-mgmt/configuration/xe-16/config-mgmt-xe-16-book/cm-config-diff.html) example is `show archive config differences system:running-config nvram:startup-config`.

### cisco-catalyst-center (14 checked, 1 fixed, 1 removed)
- **Removed** (duplicate): "Alert on Software Image and Critical Security (PSIRT) compliance failures." It repeats the existing Validate line "Report compliance and image check failures" and the new Prioritise line "Watch Critical Security (PSIRT) compliance".
- **Fixed:** moved its capability link to the line before it. Before: `…Software Image compliance.` After: `…Software Image compliance. See [Exposure validation](validate-exposure-tenable.html).`
- **Verified:** Unreachable is a reachability status and Unmanaged is a manageability status. Notifications are turned on in My Profile and Settings › Security Advisories. Compliance checks: "Startup versus Running Configuration", "Network Settings", "Rule-Based", "EoX - End of Life", and Actions > Compliance > Run Compliance. Upgrade readiness prechecks and postchecks. ([compliance chapter](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/m-compliance-audit-for-network-devices.html), [SWIM chapter](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_0100.html))
- Note: the existing line "Use Security Advisories to find exposed devices" overlaps the new "Schedule Security Advisories scans and notifications". I kept the new line because it adds the schedule and notifications.

### cisco-catalyst-meraki (13 checked, 4 fixed)
Evidence: [Managing Firmware Upgrades](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades) gives the path as "Organization > Monitor > Firmware upgrades". [Using the Organization Inventory](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Inventory_and_Devices/Using_the_Organization_Inventory) says the End of Sale and End of Support columns exist only in co-termination and subscription licensing organisations. [Meraki Switching Firmware Upgrades](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Meraki_Switching_Firmware_Upgrades) says staged upgrades skip device-config switches and Rollback/Cancel works on staged groups.
- Discover, End of Support. Before: `(gear icon).` After: `(gear icon; co-termination and subscription licensing).`
- Patch, staged upgrades. Before: `Organization > Firmware Upgrades > Schedule Upgrades` After: `Organization > Monitor > Firmware upgrades > Schedule Upgrades`
- Patch, rollback. Before: `**Roll back a bad upgrade.**` After: `**Cloud Config: roll back a bad staged upgrade.**` The existing line says device config has no automatic rollback, and staged upgrades skip device-config switches.
- Validate. Before: `Organization > Firmware Upgrades.` After: `Organization > Monitor > Firmware upgrades.`

### cisco-meraki (14 checked, 3 fixed, 1 removed)
- **Removed** (duplicate of the existing Configuration line "Schedule firmware upgrades on every network."): "Schedule upgrades across the organisation. Organization > Firmware Upgrades > Schedule Upgrades; filter by Current version."
- **Fixed:** the Patch capability link moved to "Upgrade switch networks in stages", so the Patch group still links its pillar page.
- **Fixed:** Watch firmware status. Before: `Organization > Firmware Upgrades > Overview` After: `Organization > Monitor > Firmware upgrades > Overview`. Warning means EFM within 6 months and Critical means EFM passed, both verified on the same page.
- **Fixed:** End of Support column licensing caveat, as on Catalyst in Meraki.
- **Verified:** Rollback from Overview › Most recent upgrades, within 14 days, previous version only.

### cisco-nexus-standalone (14 checked, 1 fixed)
- **Fixed.** Before: `Scheduled NX-OS bundles:` After: `Scheduled NX-OS advisory bundles:`. Source: ACI hardening white paper.
- **Verified** on [221034](https://www.cisco.com/c/en/us/support/docs/switches/nexus-9000-series-switches/221034-install-upgrade-on-nexus-switches-in-vpc.html): "Start the upgrade with the primary switch". The page uses `show install all impact nxos bootflash:…`, `install all nxos bootflash:…` and `show module`.
- **Verified** on the [10.6(x) rollback chapter](https://www.cisco.com/c/en/us/td/docs/switches/datacenter/nexus9000/sw/106x/config-guides/sys-mgmt/cisco-nexus-9000-series-nx-os-system-management-configuration-guide-release-106x/m-configuring-rollback-10x.html): `checkpoint`, `show diff rollback-patch checkpoint stable running-config` and `rollback running-config checkpoint`.
- **Verified** on ND 4.3.1: Analyze > Advisories, the per-switch Advisories tab, Even odd groups, Stage and validate, the Current version column, a compliance check every 24 hours, and Resync.

### cisco-nexus-dashboard (14 checked, 2 fixed)
- **Fixed** (bundles wording). Before: `Scheduled ACI and NX-OS bundles` After: `Scheduled ACI and NX-OS advisory bundles`
- **Fixed** (APIC snapshot source, the writer's doubt). The bxin.cisco.com host doesn't resolve (DNS failure). The www.cisco.com URL for 222326 redirects to a product page. I replaced the source with the official [Cisco APIC Basic Configuration Guide, Release 6.0(x): Management](https://www.cisco.com/c/en/us/td/docs/dcn/aci/apic/6x/basic-configuration/cisco-apic-basic-configuration-guide-60x/management-60x.html), which says: "Click Config Rollbacks, located under the Admin tab" … "Compare with previous snapshot". Line text before: `compare with a previous snapshot.` After: `Compare with previous snapshot.`
- **Verified** on [identifying-advisories](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/identifying-advisories.html): metadata comes from Intersight, or an air-gapped upload, and its version shows under Admin > System Settings > General. Admin > System Status > Advisories tab.
- **Verified** on [fabric software](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-your-fabric-software.html): the ACI tab Recommended version, Upgrade assist, Serial or Parallel, and pre-update and post-update reports in the Analysis column.
- **Verified:** Configuration Compliance applies to NX-OS fabrics (VXLAN EVPN, Routed, external).

### cisco-ucs (15 checked, 1 fixed, 1 removed)
- **Removed** (duplicate): "Alert on profiles that drift from Deployed. Configure > Profiles." It repeats the existing "Track advisories and drift in Intersight. Fix servers that drift from their policies." and the new Drift line "Investigate any profile not in Deployed state".
- **Fixed.** Before: `…Install Infrastructure Firmware; acknowledge the primary reboot in Pending Activities.` After: `…Install Infrastructure Firmware; turn evacuation off and check all paths are up before acknowledging the primary reboot in Pending Activities.` Evidence: [223062](https://www.cisco.com/c/en/us/support/docs/servers-unified-computing/unified-computing-system/223062-video-how-to-upgrade-ucs-manager.html): "Ensure that Fabric Evacuation is disabled and verify that all paths are up" before Reboot Now.
- **Verified** in the [Intersight hardening guide](https://www.cisco.com/c/en/us/products/collateral/cloud-systems-management/intersight/compute-intersight-hardening-guide-wp.html):
  - Operate > Servers > Upgrade Firmware: "Bulk firmware upgrade operations are supported only on similar servers".
  - Infrastructure Service: fabric interconnect … Upgrade Firmware.
  - Server detailed view > Actions > System > Rediscover.
  - Infrastructure Service > Policies > Create Policy.
  - Configure > Profiles > UCS Server Profiles, Not Deployed.
  - "changes to local settings are blocked when a policy is applied".
- **Verified:** the bullhorn, advisory types and Acknowledge on the acknowledge-advisories page. Cisco marks that page as an AI-generated summary.

### cisco-firewall (14 checked, 0 fixed)
- **Verified** on [upgrade-threat-defense](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/upgrade/management-center/100/upgrade-management-center-10-0/upgrade-threat-defense.html):
  - Administration > Upgrades & updates > Product Upgrades.
  - Prepare for upgrade.
  - "You have 30 days to revert most … upgrades".
  - "the standby upgrades first"; "always upgrading a standby unit or data node".
- **Verified** on [planning](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/upgrade/management-center/100/upgrade-management-center-10-0/planning.html): "should run the same or newer version", "Upgrade the Firewall Management Center first", and back up "to a secure remote location" before and after.
- **Verified** in the FMC hardening guide 10.0: Compare Policies (saved policy versus running configuration), and Administration > Configuration > Change Management.
- **Deployment History (writer's doubt).** It isn't in the on-prem 10.0 hardening guide. Cisco's own docs describe "Deploy > Deployment History icon > More > Generate Report" as available since 7.2: the cloud-delivered FMC page and securitydocs.cisco.com FTD-on-FMC docs. I kept it, but see the human checks below.
- ASA `show running-config http|ssh|telnet` and `show version` are standard ASA commands. I found no cisco.com page quoting them; low risk.

### cisco-remote-access-vpn (13 checked, 1 fixed, 1 removed)
- **Removed** (duplicate of the existing "Keep Cisco Secure Client current on every endpoint. Update it with the headend."): "Push Secure Client updates from the headend. ASA (ASDM): … AnyConnect Client Software; FTD: … File Object. Keep AutoUpdate on…". I also removed the Secure Client 5.1 Deploy source, which only that line used.
- **Fixed:** the Patch capability link moved to "FTD HA pairs: upgrade the standby first" (verified on the upgrade guide).
- ASA `show running-config webvpn`, `show running-config crypto ikev2`, `show vpn-sessiondb anyconnect`, `show running-config tunnel-group` and `show running-config group-policy` are standard ASA CLI. No cisco.com page was fetched for them; low risk. Deployment History: same note as firewall.

### cisco-email-gateway (11 checked, 1 fixed)
- **Fixed.** Before: `Disconnect from the cluster, \`upgrade\` each machine, then reconnect with \`clusterconfig\`.` After: ``\`upgrade\` offers to disconnect the cluster (answer Y); upgrade every machine, then reconnect them with \`clusterconfig\`.`` Evidence: [118266](https://www.cisco.com/c/en/us/support/docs/security/email-security-appliance/118266-technote-esa-00.html): the disconnect happens through `upgrade`, not `clusterconfig`. The machines "must all use the exact same AsyncOS version and build".
- **Verified** on [118547](https://cisco.com/c/en/us/support/docs/security/email-security-appliance/118547-technote-esa-00.html): `status` with Online status, `displayalerts`, and `tail mail_logs`. `saveconfig` and `showconfig` are in the 16.0.2 CLI reference (source listed).

### cisco-web-appliance (11 checked, 1 fixed)
- **Fixed** (it partly duplicated the existing "Keep URL, reputation and malware engines updating"; automatic updates are on by default). Before: `**Turn on upgrade notifications and automatic updates.** System Administration > Upgrade and Update Settings > Edit Update Settings.` After: `**Turn on AsyncOS upgrade notifications.** System Administration > Upgrade and Update Settings > Edit Update Settings: Upgrade Notifications.` Evidence: [System Settings](https://www.cisco.com/c/en/us/td/docs/security/wsa/wsa-16-0/user-guide/swa-userguide-16-0/m-system-settings.html): "display a notification … when a new upgrade to AsyncOS is available"; automatic updates are "enabled" by default.
- **Verified:** Upgrade Options "Download only" and "Save the current configuration to the configuration directory before upgrading". System Administration > Configuration Summary.

### cisco-unified-cm (11 checked, 1 fixed)
- **Fixed** (grammar). Before: `Confirm admin pages or SIP ports isn't reachable` After: `Confirm admin pages and SIP ports aren't reachable`
- **Verified:** Services > Connected UC › UC Management card › Inventory shows product and version per node ([nzt6c0b](https://help.webex.com/en-us/nzt6c0b/Set-Up-Webex-Cloud-Connected-UC-for-On-Premises-Devices)). Readme 15SU4a: "beginning with the publisher" and revert "in the same order in which you performed the upgrade". Bulk Administration > Import/Export > Export ([200596](https://www.cisco.com/c/en/us/support/docs/unified-communications/bulk-administration-tool/200596-Bulk-Configure-Changes-with-Import-Expor.html)).
- Not verified on cisco.com HTML: `utils system switch-version` and `show version active`. They appear on a third-party mirror of the Release 15 CLI guide and in the cisco.com Unity Connection OS admin guide. Low risk.

### cisco-dedicated-instance (9 checked, 1 fixed)
- **Fixed** (writer's doubt: Bulk Administration on DI). Nothing Cisco publishes says DI customer admins can use BAT. Before: `Unified CM: Bulk Administration > Import/Export > Export.` After: `Unified CM Administration, cross-launched from Services > Calling > Dedicated Instance > Manage; ask Cisco or your partner which export tools your role can use.` The cross-launch path is on [n2hzeox](https://help.webex.com/en-us/article/n2hzeox). I removed the now-unused BAT source.

### cisco-calling-edge (10 checked, 1 fixed)
- **Fixed** (the writer's path came from a search snippet). Before: `Webex Calling: Services > PSTN & Routing > Gateway configurations > Trunk.` After: `Webex Calling: Services > Calling > Call Routing > Trunk (certificate-based trunks: Services > PSTN & Routing > Gateway configurations > Trunk).` Evidence: [n0xb944](https://help.webex.com/n0xb944/Configure-trunks,-route-groups,-and-dial-plans-for-Webex-Calling).
- **Verified** on the [X15.5 maintenance chapter](https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/expressway/admin_guide/X15-5/exwy_b_cisco-expressway-administrator-guide-x155/exwy_m_maintenance.html):
  - "UPGRADE THE PRIMARY PEER FIRST and then … subordinate peers ONE AT A TIME".
  - "upgrading the Expressway-E cluster first, followed by the Expressway-C".
  - Maintenance > Backup and restore, then Maintenance mode, then Maintenance > Upgrade.
  - "System > Clustering … cluster database status reports as Active".
  - The Overview and Upgrade pages show the version.

### cisco-webex-calling (12 checked, 2 fixed)
- **Fixed:** trunk path, same as calling edge.
- **Fixed** (Stable delay isn't a pilot channel). Before: `**Phones: Stable channel for production; Stable delay or Preview for pilots.**` After: `**Phones: Stable channel for production; Preview on a few pilot phones.** Stable delay holds a previous Stable release while you investigate an issue.` Evidence: [db4xxl](https://help.webex.com/en-us/article/db4xxl/MPP-Software-upgrade-channels): Preview is for "a small number of devices"; Stable delay is "while investigating an issue identified in the Stable channel". Bulk changes take up to 1000 devices via Edit.
- **Verified:** Latest channel deferral "up to 4 weeks" ([wlgw73](https://help.webex.com/en-us/article/wlgw73/Product-Update-Controls-for-Webex)). [ne3khsm](https://help.webex.com/ne3khsm/Webex-App-support-policy): "a new minimum version every four months"; "VDI mode will not provide warnings or lock out users".

### cisco-video-devices (12 checked, 4 fixed, 1 removed)
- **Removed** (duplicate of the existing "Weekly: check device health in Control Hub. Out-of-date devices…"): "Investigate devices stuck on an old release. Devices list, saved searches."
- **Fixed** (link moved and path corrected). Before: `…upgrade channel columns; device details > Software.` After: `…upgrade channel columns; Devices > Software tab. See [Exposure validation](validate-exposure-tenable.html).` The Devices page article has no device-details Software widget for RoomOS; it has a Software tab.
- **Fixed** (CSV export sits in the bulk Edit panel). Before: `Export device information to CSV.` After: `select devices > Edit > Export device information to CSV.` Source: [z3elky](https://help.webex.com/z3elky/Devices-page-in-Control-Hub).
- **Fixed** (Advanced Software Upgrade controls the release per channel; Trial "can be used as an additional testing channel"; Cisco doesn't name Verification as a test channel). Before: `test on Trial or Verification, pin the Stable channel.` After: `put pilot devices on the Trial channel, then pin the tested release to the Stable channel.` Source: [idba5c](https://help.webex.com/en-us/article/idba5c/RoomOS-software-upgrades).
- **Fixed** (it's the release that expires). Before: `Create rule. Pins last up to six months.` After: `Create rule (Software version expiry). Releases expire six months after release; the channel then reverts to automatic upgrades.`
- **Verified:** `Webex CloudUpgrades Mode: On` and the feature being off by default ([cy2l2z](https://help.webex.com/en-us/cy2l2z/Webex-Edge-for-Devices)). Control Hub templates.

### cisco-contact-center (11 checked, 0 fixed)
- **Verified** on [nhovcy4](https://help.webex.com/en-us/article/nhovcy4/Webex-Contact-Center-Flow-Designer): "Contact Center > Customer Experience > Flows"; the "Export a flow" and "Apply version labels to a flow" sections; 'Dev', 'Test', 'Live' and 'Latest' version labels; "no version control feature" (so comparing exported flows is the right method). The browser timeframes match E8.

## Needs a human check
1. **FMC Deployment History on on-prem 10.0** (firewall and RAVPN Drift lines). Confirmed only in cloud-delivered FMC and securitydocs.cisco.com FTD docs (since 7.2). Check it in the on-prem 10.x Device Configuration Guide or on a live FMC.
2. **Dedicated Instance exports.** Ask Cisco or the partner whether DI customer admins can use Bulk Administration or the Route Plan Report through cross-launch; if so, the line can name it again.
3. **Unified CM BAT export of service parameters.** 200596 doesn't list the exportable items; check the Export Data list on a live cluster.
4. **Meraki menu labels.** "Organization > Configuration templates" (Meraki Drift line) and the mix of the "Organization > Configure > Inventory" and "Organization > Monitor > Firmware upgrades" paths follow the current docs. Check them against the live Dashboard UI.
5. **Webex CC entry point labels.** The way an entry point selects a version label is inferred from the Flow Designer table of contents and variables; confirm in Control Hub.
6. **The ASA/NX-OS/UCM CLI commands named above** are standard but weren't seen on a cisco.com page this session.
7. **The Intersight acknowledge-advisories page** is a Cisco AI-generated summary; consider swapping it for the Intersight Help Center advisories page.
