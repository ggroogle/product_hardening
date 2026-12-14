# Framework controls added to Cisco product pages (2026-12-15)

Scope: all 17 `guide/content/products/cisco-*.md`. Only lines were added; a line-by-line diff against a pre-edit copy shows 0 removed lines in every file. Each page now has `## Discover`, `## Prioritise`, `## Patch`, `## Harden`, `## Validate` in that order. Drift controls sit in a new `### Drift` subsection at the end of Harden. New source links go on a new line (starting `·`) directly under the existing `**Sources:**` line, so `::: sources` is still last. build.py was not run.

Capability links used: discover-attack-surface, discover-end-of-life, prioritise-rapid-exposure, patch-network-firmware, patch-automation, harden-baselines, validate-exposure-tenable, validate-vmaas. Every page links at least one capability page in each pillar. Link texts ("Attack surface discovery", "End-of-life tracking", "Rapid exposure response", "Patch automation", "Configuration baselines", "Exposure validation", "Vulnerability management as a service") are my guesses at the page titles. Align them once those pages exist.

Timeframes: only from the Essential Eight via [framework.html#e8](../guide/content/framework.md): internet-facing network devices 48 h; other network devices 1 month (48 h at ML3); web browsers 2 weeks (48 h at ML3). "The same day" for exploited flaws comes from the framework's Prioritise step. Drift reviews say "on a schedule" (no invented interval).

## Shared evidence (used on most pages)

| Claim | Evidence |
|---|---|
| Cisco My Notifications, advisory RSS feed, openVuln API, Software Checker | https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html |
| openVuln queries by product/version; Software Checker covers ASA, FMC, FTD, FXOS, IOS, IOS XE, NX-OS, NX-OS in ACI mode | https://developer.cisco.com/docs/psirt/ |
| ACI and NX-OS scheduled bundles on the fourth Wednesday of Feb and Aug | https://www.cisco.com/c/en/us/td/docs/dcn/whitepapers/cisco-aci-hardening.html |
| CISA KEV | https://www.cisa.gov/known-exploited-vulnerabilities-catalog |
| E8 timeframes | framework.md table; https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model |

Shared lines: "Subscribe to … advisories" (My Notifications / RSS / openVuln); "Match exploited flaws and CISA KEV entries against the inventory the same day" (links Current threats `#networking`, `#hybrid-cloud`, `#cybersecurity` or `#collaboration`); "Confirm … isn't reachable from the internet" (external scan); "Pre-approve an emergency change for exploited flaws" (E8).

## Per file

### cisco-catalyst-standalone
- Discover (4): Catalyst Center inventory (Provision > Inventory, Software Image column, Export), or `show version` / `show inventory`; Tools > Discovery (CDP, LLDP, IP range, CIDR; Daily/Weekly); `show install summary` plus EoX compliance; external scan.
- Prioritise (3): subscribe; Software Checker or Tools > Security Advisories > Scan Network (Daily/Weekly); KEV same day.
- Patch (+3): SWIM "Mark as standard", Update Devices with distribution/activation checks and Device Activation Order; install-mode rollback (`install add file bootflash:<image>`, `install activate auto-abort-timer <30-1200>`, `install commit`, `install rollback to id <id>`); E8 emergency change.
- Harden/Drift (2): `show archive config differences <baseline-file> system:running-config`; Startup versus Running and Network Profile compliance (Policy > Compliance Overview).
- Validate (+2): Software Image compliance (Outdated) or `show version` / `show install summary` (C = committed); alert on image and Critical Security (PSIRT) compliance.
- Evidence: Catalyst Center 3.3 user guide chapters: Discovery `…/b_cisco_catalyst_center_ug_3_1_x_chapter_010.html`, Inventory `…chapter_011.html`, SWIM `…chapter_0100.html`, Compliance `…m-compliance-audit-for-network-devices.html`, Security Advisories `…chapter_01011.html` (all under https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/). Install commands: https://cisco.com/c/en/us/support/docs/switches/catalyst-9300-series-switches/216231-upgrade-guide-for-cisco-catalyst-9000-sw.html. Config diff: https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/config-mgmt/configuration/xe-16/config-mgmt-xe-16-book/cm-config-diff.html
- Uncertain: the diff page's examples use `running-config` / `startup-config`; the `system:running-config` prefix is standard IOS XE but not shown on that page. Catalyst Center 3.3 calls golden images "standard" (Mark as standard). The existing Patch line still says "golden"; I left it unchanged.

### cisco-catalyst-center
- Discover (4): Tools > Discovery on a schedule; Provision > Inventory export, Unreachable/Unmanaged; EoX - End of Life compliance; external scan.
- Prioritise (4): Scan Network scheduled Daily/Weekly plus notifications in My Profile and Settings; Critical Security (PSIRT) compliance; subscribe for Catalyst Center itself; KEV same day.
- Patch (+3): staged Update Devices (distribution/activation checks, Device Activation Order, activation Later); pilot with prechecks and postchecks before marking standard; E8.
- Drift (1): Startup versus Running, Network Profile, Network Settings and Rule-based compliance; Actions > Compliance > Run Compliance.
- Validate (+2): no device Outdated; alert on image and PSIRT compliance (Policy > Compliance Overview).
- Evidence: the same Catalyst Center 3.3 chapters as above.

### cisco-catalyst-meraki
- Discover (3): Organization > Configure > Inventory (Download), API `GET /organizations/{organizationId}/devices` (model, firmware); End of Support date column; external scan.
- Prioritise (3): subscribe; Software Checker for device config IOS XE; KEV.
- Patch (+3): staged upgrades (Organization > Firmware Upgrades > Schedule Upgrades; Switch > Staged Upgrades; not for template networks; device config Catalyst in its own group); Rollback/Cancel with a scheduled time; E8.
- Drift (2): API `GET /organizations/{organizationId}/configurationChanges` (oldValue/newValue) plus Change log; device config switches `show archive config differences`.
- Validate (+2): API firmware field; alert on firmware off the scheduled version.
- Evidence: inventory https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Inventory_and_Devices/Using_the_Organization_Inventory ; API https://developer.cisco.com/meraki/api-v1/get-organization-devices/ and https://developer.cisco.com/meraki/api-v1/get-organization-configuration-changes/ ; staged upgrades and Catalyst support https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Meraki_Switching_Firmware_Upgrades
- Uncertain: Meraki docs give the menu as "Organization > Firmware Upgrades" in one article and "Organization > Monitor > Firmware upgrades" in another. I used the short form.

### cisco-meraki (new Patch group)
- Discover (3): Inventory plus API (model, firmware, productType); End of Support column; external scan of MX WAN services.
- Prioritise (3): subscribe to Cisco PSIRT for Meraki; firmware status Warning/Critical (end of firmware maintenance) on Firmware Upgrades > Overview; KEV.
- Patch (new, 4): Schedule Upgrades filtered by Current version; staged switch upgrades; Rollback within 14 days to the previous version only; E8 for MX and other internet-facing devices.
- Drift (2): configuration templates; API configurationChanges.
- Validate (+2): API devices firmware plus `GET /organizations/{organizationId}/firmware/upgrades/byDevice`; alert on firmware drift.
- Evidence: https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades (rollback 14 days, Warning/Critical, Schedule Upgrades); https://developer.cisco.com/meraki/api-v1/get-organization-firmware-upgrades-by-device/ ; Organization Menu article (configuration templates, change log); the Meraki hardening release is published on Cisco PSIRT (current-threats-cisco.md).
- Uncertain: the exact menu label for configuration templates (the Organization Menu article lists it under the Monitor section).

### cisco-nexus-standalone
- Discover (4): `show version`, `show module`, `show inventory` or Nexus Dashboard Manage > Inventory; `show feature`; EoL; external scan.
- Prioritise (3): subscribe plus the Feb/Aug bundle schedule; Nexus Dashboard Analyze > Advisories and the per-switch Advisories tab; KEV `#hybrid-cloud`.
- Patch (+3): vPC primary first (`show install all impact nxos bootflash:<image>`, `install all nxos bootflash:<image>`, `show module`); Nexus Dashboard Fabric Software update groups (Even odd, Stage and validate); E8.
- Drift (2): `checkpoint <name>`, `show diff rollback-patch checkpoint <name> running-config`, `rollback running-config checkpoint <name>`; ND Configuration Compliance Out-of-Sync (24 h default, Resync).
- Validate (+2): `show version` or ND Current version column; alert on off-baseline releases.
- Evidence: https://www.cisco.com/c/en/us/support/docs/switches/nexus-9000-series-switches/221034-install-upgrade-on-nexus-switches-in-vpc.html ; https://www.cisco.com/c/en/us/td/docs/switches/datacenter/nexus9000/sw/106x/config-guides/sys-mgmt/cisco-nexus-9000-series-nx-os-system-management-configuration-guide-release-106x/m-configuring-rollback-10x.html ; ND 4.3.1 articles identifying-advisories, managing-your-fabric-software, configuration-compliance (https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/).
- Uncertain: `show inventory` on NX-OS is standard but I didn't check it on a live page this session.

### cisco-nexus-dashboard
- Discover (3): Manage > Inventory and Fabric Software Current version / ACI tab; Analyze > Advisories (EoL/EoS); external scan.
- Prioritise (4): metadata via Intersight or air-gapped upload (Admin > System Settings > General); Analyze > Advisories and Admin > System Status > Advisories; subscribe plus bundle schedule; KEV.
- Patch (+3): update groups (Auto-generate groups, Even odd, Stage and validate, Serial/Parallel); ACI tab with recommended version and Upgrade assist; E8.
- Drift (2): Configuration Compliance for NX-OS fabrics; APIC Admin > Config Rollbacks snapshot compare.
- Validate (+2): Fabric Software > Devices Current version and History tab; post-update reports in the Analysis column.
- Evidence: ND 4.3.1 articles as above; APIC snapshots https://bxin.cisco.com/c/en/us/support/docs/switches/application-centric-infrastructure-virtual-edge/222326-video-create-configuration-snapshots-i.html
- Uncertain: the APIC snapshot source is a Cisco video TechNote on the bxin.cisco.com mirror (the www.cisco.com en_us URL redirects to a product page). Consider replacing it with the APIC Basic Configuration Guide snapshot chapter. Configuration Compliance is documented for NX-OS-based fabrics only, so I scoped it that way.

### cisco-ucs
- Discover (4): claim every server and domain in Intersight, Operate > Servers; Server > Actions > System > Rediscover; Intersight EOL advisories; external scan incl. IPMI UDP 623.
- Prioritise (3): Intersight bullhorn advisories (PSIRT, field notices, EOL), Acknowledge; subscribe; KEV.
- Patch (+4): Operate > Servers > Upgrade Firmware (similar servers only); UCS Manager subordinate FI first (Evacuate, Firmware Auto Install > Install Infrastructure Firmware, Pending Activities ack); IMM FI Upgrade Firmware from Infrastructure Service; E8.
- Drift (2): policies and profiles (Infrastructure Service > Policies > Create Policy; Configure > Profiles; local changes blocked); profiles not in Deployed state.
- Validate (+2): Intersight inventory confirms the fixed firmware; alert on profile drift.
- Evidence: https://www.cisco.com/c/en/us/products/collateral/cloud-systems-management/intersight/compute-intersight-hardening-guide-wp.html ; https://www.cisco.com/c/en/us/customer-success/intersight/getting-started/acknowledge-advisories.html ; https://www.cisco.com/c/en/us/support/docs/servers-unified-computing/unified-computing-system/223062-video-how-to-upgrade-ucs-manager.html
- Uncertain: IPMI's UDP 623 port is standard knowledge, not checked on a page. I couldn't confirm a firmware-version column in the Intersight server list, so the Validate line says "Intersight inventory" generically. The acknowledge-advisories page is marked AI-generated by Cisco.

### cisco-firewall
- Discover (4): Devices > Device Management, `show version`; ASA `show running-config http|ssh|telnet`; external scan; EoL.
- Prioritise (2): Software Checker / openVuln by release; KEV `#cybersecurity`. (The existing Patch line already subscribes to PSIRT.)
- Patch (+4): FMC first (same or newer version; back up remotely before and after); Administration > Upgrades & updates > Product Upgrades, Prepare for upgrade, Enable revert after successful upgrade (30 days); HA standby first, clusters upgrade standby/data nodes; E8 48 h.
- Drift (2): Compare Policies (saved vs running); Deploy > Deployment History (compare, Generate Report) plus Administration > Configuration > Change Management.
- Validate (+2): `show version` / Device Management; alert on off-baseline release and rescan.
- Evidence: https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/upgrade/management-center/100/upgrade-management-center-10-0/upgrade-threat-defense.html ; …/planning.html ; FMC hardening guide 10.0 (existing source: Compare Policies, Change Management, Devices > Device Management); https://docs.manage.security.cisco.com/cdfmc/t_view_deployment_history.html
- Uncertain: Deploy > Deployment History is verified on the cloud-delivered FMC docs, not on the on-prem 10.0 guide. I didn't verify that the Device Management list shows a version column. The ASA `show running-config http/ssh/telnet` commands are standard but weren't checked on a page.

### cisco-remote-access-vpn
- Discover (4): device list / `show version`; `show running-config webvpn`, `show running-config crypto ikev2`; `show vpn-sessiondb anyconnect`; external scan.
- Prioritise (2): Software Checker / openVuln; KEV.
- Patch (+3): E8 48 h; FTD HA standby first via Product Upgrades; Secure Client from the headend (ASDM Configuration > Remote Access VPN > Network (Client) Access > AnyConnect Client Software; FTD File Object; AutoUpdate on).
- Drift (1): `show running-config tunnel-group` / `group-policy`; FTD Compare Policies and Deployment History.
- Validate (+3): fixed release; `show run tunnel-group` for DefaultRAGroup/DefaultWEBVPNGroup; external rescan.
- Evidence: Secure Client 5.1 admin guide deploy chapter https://www.cisco.com/c/en/us/td/docs/security/vpn_client/anyconnect/Cisco-Secure-Client-5/admin/guide/b-cisco-secure-client-admin-guide-5-1/deploy-anyconnect.html ; https://docs.manage.security.cisco.com/t_verify-remote-access-vpn-configuration-of-asa.html ; 221880 hardening note (existing source, `show run tunnel-group`); FMC upgrade guide.
- Uncertain: `show running-config webvpn`, `crypto ikev2` and `group-policy` are standard ASA commands but weren't checked on a page. ASA failover upgrade order isn't covered, which is why only FTD is stated.

### cisco-email-gateway
- Discover (3): `version`; external scan of admin portal and quarantine; EoL.
- Prioritise (2): subscribe; KEV.
- Patch (+3): E8 48 h; cluster: disconnect, `upgrade` each, reconnect with `clusterconfig`; pre-upgrade `status`, `displayalerts`, `saveconfig`.
- Drift (1): diff `saveconfig` / `showconfig` output against the baseline.
- Validate (+2): `version`, `status` Online, `tail mail_logs`; rescan.
- Evidence: https://www.cisco.com/c/en/us/td/docs/security/esa/esa16-0-2/cli_reference_guide/b_CLI_Reference_Guide_16-0-2/b_CLI_Reference_Guide_chapter_01.html ; https://www.cisco.com/c/en/us/support/docs/security/email-security-appliance/118266-technote-esa-00.html ; https://cisco.com/c/en/us/support/docs/security/email-security-appliance/118547-technote-esa-00.html

### cisco-web-appliance
- Discover (3): `version`; external scan; EoL.
- Prioritise (2): openVuln/RSS; KEV. (The existing Patch line already subscribes to PSIRT.)
- Patch (+3): System Administration > System Upgrade > Upgrade Options (Download only; save config before upgrading); System Administration > Upgrade and Update Settings > Edit Update Settings; E8.
- Drift (1): `saveconfig` or System Administration > Configuration Summary diff; Primary Configuration from Secure Email and Web Manager.
- Validate (+2): `version`; rescan.
- Evidence: https://www.cisco.com/c/en/us/td/docs/security/wsa/wsa-16-0/user-guide/swa-userguide-16-0/m-system-settings.html ; …/m_cli_commands.html

### cisco-unified-cm
- Discover (4): Cloud-Connected UC Services > Connected UC > UC Management > Inventory, plus `show version active`; ES/COP files; EoL; external scan.
- Prioritise (2): subscribe; KEV `#collaboration`.
- Patch (+2): inactive partition, publisher first, `utils system switch-version`, revert in the same order; E8.
- Drift (1): Bulk Administration > Import/Export > Export.
- Validate (+2): `show version active` / Connected UC inventory; rescan (VMaaS link).
- Evidence: https://help.webex.com/en-us/nzt6c0b/Set-Up-Webex-Cloud-Connected-UC-for-On-Premises-Devices ; https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/sustaining/cucm_b_readme-15su4a.html ; https://www.cisco.com/c/en/us/support/docs/unified-communications/bulk-administration-tool/200596-Bulk-Configure-Changes-with-Import-Expor.html ; command reference list https://www.cisco.com/c/en/us/support/unified-communications/unified-communications-manager-callmanager/products-command-reference-list.html
- Uncertain: I confirmed what `show version active` (shows COP files) and `utils system switch-version` do only through a third-party mirror of the Release 15 CLI guide and Cisco Community, not cisco.com directly. The readme says "beginning with the publisher" but doesn't spell out the subscriber order.

### cisco-dedicated-instance
- Discover (3): Services > Calling > Dedicated Instance > Manage (Version per application); list linked on-prem components; external scan.
- Prioritise (2): subscribe for owned parts; for exploited UC flaws, confirm Cisco's DI status and match on-prem parts the same day.
- Patch (+1): on-prem gateways/Expressways on the E8 clock.
- Drift (1): BAT export of CSS and route patterns.
- Validate (+2): Manage tab version after Cisco upgrades; on-prem `show version` / Expressway Overview.
- Evidence: https://help.webex.com/en-us/article/n2hzeox ; BAT 200596; Expressway maintenance chapter.
- Uncertain: whether DI customers have Bulk Administration access through cross-launch. Confirm with Cisco or the partner.

### cisco-calling-edge
- Discover (3): Expressway Overview, `show version`, Control Hub Services > PSTN & Routing > Gateway configurations > Trunk; external scan; EoL.
- Prioritise (2): subscribe plus Software Checker for IOS XE; KEV.
- Patch (+2): E8 48 h; Expressway-E cluster before -C, primary first, subordinates one at a time, Maintenance > Maintenance mode, Maintenance > Upgrade, back up first, continue only when healthy.
- Drift (1): `show archive config differences` for CUBE/LGW.
- Validate (+2): Overview and Upgrade pages, System > Clustering database Active, `show version`; rescan.
- Evidence: https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/expressway/admin_guide/X15-5/exwy_b_cisco-expressway-administrator-guide-x155/exwy_m_maintenance.html ; https://www.cisco.com/c/en/us/support/docs/unified-communications/expressway/226432-upgrade-checklist-for-expressway.html ; https://help.webex.com/n0xb944/Configure-trunks,-route-groups,-and-dial-plans-for-Webex-Calling
- Uncertain: I got the Control Hub trunk path from a search snippet of article n0xb944 (troubleshooting section), not a full read.

### cisco-video-devices
- Discover (4): Devices list with Software Lifecycle and Software upgrade channel columns, Export device information to CSV; Webex Edge for Devices; Software Lifecycle for EoL; external scan.
- Prioritise (2): subscribe; KEV.
- Patch (+3): Devices > Software > Management, Advanced Software Upgrade (Trial/Verification, pin Stable); `Webex CloudUpgrades Mode: On`; Alerts center > Manage > All rules > Create rule (pins last up to six months).
- Drift (1): Control Hub configuration templates.
- Validate (+2): channel and lifecycle columns, device Software; investigate stuck devices.
- Evidence: https://help.webex.com/z3elky/Devices-page-in-Control-Hub ; https://help.webex.com/en-us/article/idba5c/RoomOS-software-upgrades ; https://help.webex.com/en-us/cy2l2z/Webex-Edge-for-Devices
- Uncertain: the Devices page has no "software version" column; Software Lifecycle is the closest. The existing line "Upgrade on-premises-registered devices every quarter" is unchanged.

### cisco-webex-calling (new Patch group)
- Discover (3): Devices list columns and CSV export; trunk list; Local Gateway external scan.
- Prioritise (2): subscribe (Webex App, phones, LGW IOS XE); KEV.
- Patch (new, 4): Organization Settings > Recurring software updates for Webex app (Latest, defer up to 4 weeks; new minimum version every four months); VDI caveat; phone channels (Stable, Stable delay, Preview; bulk up to 1,000 devices); LGW IOS XE within the E8 48 h.
- Drift (1): outgoing call permissions vs baseline plus admin audit log.
- Validate (+2): device Software widget / lifecycle; rescan LGWs.
- Evidence: https://help.webex.com/en-us/article/wlgw73/Product-Update-Controls-for-Webex ; https://help.webex.com/ne3khsm/Webex-App-support-policy ; https://help.webex.com/en-us/article/db4xxl/MPP-Software-upgrade-channels ; Devices page; n0xb944.

### cisco-contact-center (new Patch group)
- Discover (3): Contact Center > Customer Experience > Flows and the version label per entry point; Export a flow; agent platforms and browsers (EoL link).
- Prioritise (2): subscribe; KEV.
- Patch (new, 3): latest stable Chrome, Edge or Firefox; Webex App recurring updates; E8 browsers 2 weeks (48 h at ML3).
- Drift (1): Dev/Test/Live version labels; Export a flow to compare.
- Validate (+2): browser version report (VMaaS link); entry points still on Live.
- Evidence: https://help.webex.com/en-us/article/nhovcy4/Webex-Contact-Center-Flow-Designer ; version labels https://help.webex.com/en-us/article/a1gx3h/What's-New-in-Webex-Contact-Center ; https://help.webex.com/en-us/article/besrkt/System-requirements-for-Webex-Contact-Center
- Uncertain: I confirmed the Live/Test/Dev labels from search results of the What's New article, not a full read. The Flow Designer page notes "no version control feature", so comparisons rely on exported flows.

## Notes for the reviewer
- The scratchpad directory is shared with other parallel agents. My script and pre-edit copies are in `/tmp/claude-1000/s/042437175325/scratchpad/cisco-framework-agent/`.
- Not done: running build.py (per instructions). Check that `### Drift` headings render well, and that the extra source line (starting `·`) joins the Sources paragraph as intended.
