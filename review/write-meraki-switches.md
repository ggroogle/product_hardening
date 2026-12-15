# Meraki switches page: write log

Date: 2026-12-15. File: guide/content/products/cisco-meraki-switches.md (renamed from cisco-catalyst-meraki.md). Scope widened from "Catalyst in Meraki Dashboard" to MS switches plus Catalyst switches in Dashboard. 53 controls (was 32). build.py not run.

## Changes to existing content (before → after)

1. **Front matter title.** "Catalyst in Meraki Dashboard" → "Meraki switches". vendor, practice, order 6 kept.
2. **Scope line.** "Cloud Config: Dashboard holds the config. Device config: … also apply the [standalone checklist](…)." → "Meraki MS switches and Catalyst switches in Meraki Dashboard. Cloud Config: … also apply the [Catalyst switches checklist](cisco-catalyst-standalone.html). Org-wide controls: [Meraki Dashboard](cisco-meraki.html)." The link text "standalone checklist" became "Catalyst switches checklist" everywhere (3 places), matching that page's title.
3. **New `::: warning`.** MS220, MS320, MS420 end of support. Evidence: Meraki EOL page (MS420 31 Oct 2023, MS320 31 Mar 2024, MS220 29 Jul 2024, MS220-8/8P 21 Sep 2025); DAI page (not on MS220/MS320); storm control is missing on these per the Campus LAN guide and the storm control page's model list.
4. **Discover, end of support.** Added "MS dates: Meraki End-of-Life Products and Dates."
5. **Prioritise, advisories.** Added "MS and CS firmware: read each changelog's fixes." (Campus LAN guide: check the changelog; MS/CS have no IOS XE Software Checker.)
6. **Patch, Live Protect.** Added "MS switches (including MS390) aren't listed;". The Live Protect guide lists only C9350 and C9550 (switches) and C8200–C8500 (routers); it doesn't name or exclude any MS model. Rest unchanged; still first; still ends "Check with Cisco for current device support."
7. **Patch, central platform.** Added "MS, CS (MS390, C9300-M) and IOS XE switches." (Switching Firmware Upgrades page.)
8. **Patch, hours.** "upgrade now, on every affected network at once" → "… at once (MS and Cloud Config)". Ending ISM sentence unchanged and exact.
9. **Patch, staged upgrades.** "Stage Cloud Config upgrades in groups." → "Stage switch upgrades in groups (MS and Cloud Config)." Added "access layer first, core last" (Campus LAN guide) and "Meraki-scheduled bulk upgrades don't follow staged upgrades by default" (Switching Firmware Upgrades: "Automated/Bulk firmware upgrades scheduled by Meraki will not follow the Staged Upgrade process by default"). Staged upgrades are a switch-network feature covering MS, so the Cloud-Config-only label was too narrow.
10. **Patch, rollback.** "Cloud Config: roll back a bad staged upgrade." → "Roll back a bad staged upgrade (MS and Cloud Config)." Detail unchanged. See uncertain point 3.
11. **Harden, Dashboard access: 5 items → 4 (no fact dropped).**
    - "SAML SSO with MFA (Cisco Duo)." + "Two or more full organisation admins on a domain you control." + "One vaulted local emergency admin. For SAML failure only." → "**Sign in with SAML SSO and MFA (Cisco Duo).** Two or more full organisation admins on a domain you control; one vaulted local emergency admin, for SAML failure only."
    - "Scope admins to the networks they run." + "Local accounts: enforce 2FA and login IP ranges. These settings don't apply to SAML admins." → "**Give admins least privilege: scope them to the networks they run.** Local accounts: enforce 2FA and login IP ranges. These settings don't apply to SAML admins."
    - New: "**Treat API keys like passwords.**" (see new controls).
    - New: link to the full list on cisco-meraki.html.
12. **Harden, "### Configuration" split** into "### Switch management", "### Access ports" and "### Layer 2 protection".
    - "802.1X access policies (Cisco ISE)." → "**Authenticate access ports with 802.1X and MAB (Cisco ISE).**" with MS detail (replaces the old org page line "802.1X on MS switch ports (Cisco ISE)").
    - "DHCP Guard and DAI; STP guard set to BPDU guard on access ports. DHCP Guard and DAI are network-wide ("DHCP servers & ARP" page); DAI needs trusted uplinks. STP guard is per port." → three items: DHCP snooping, DAI, STP guards. All old facts kept (page name, trusted uplinks, per-port STP guard, BPDU guard on access ports).
    - "Shut unused ports; isolate guest and IoT ports." → two items: "Shut unused ports." and "Isolate guest and IoT ports."
13. **Validate.** New item on DHCP server / RA alerts and DAI blocks. Others unchanged.
14. **Sources.** 18 links added (listed below). Parentheses in three URLs percent-encoded (%28/%29).

No existing fact was found wrong on a live page.

## New controls and evidence (fetched 2026-12-15)

| Control | Key facts | Evidence |
|---|---|---|
| Watch firmware status (Prioritise) | Warning = EFM within 6 months; Critical = passed, "may have security vulnerabilities" | https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades |
| Upgrade every stack member together | "Every switch in a particular switch stack must belong to the same upgrade group"; new member online alone and updated to stack firmware before stacking | Switching Firmware Upgrades (https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Meraki_Switching_Firmware_Upgrades); Campus LAN guide |
| Out-of-hours preferred upgrade time | Campus LAN guide: "Set an out-of-hours preferred upgrade time in network settings"; schedule/defer one month at a time; MS upgrade barriers (e.g. MS 9.27 → 10.35 → 11.30) | Campus LAN guide; Managing Firmware Upgrades |
| Treat API keys like passwords | Keys act with the owner's privileges; up to two per identity; "Permanent until revoked"; Organization > API & Webhooks > API keys and access; store outside source code | https://developer.cisco.com/meraki/api-v1/authorization/ |
| Dedicated management VLAN | Default VLAN 1; no L3 interface on the management VLAN; AMI for RADIUS/SNMP/syslog, Network-wide > General | Campus LAN guide; https://documentation.meraki.com/Switching/MS_-_Switches/Operate_and_Maintain/How-Tos/Alternate_Management_Interface_on_MS_Devices |
| Local status page off or strong password | Network-wide > General > Device configuration; enabled by default; MS 17+ default `admin` / serial; earlier firmware empty password; mandatory password from 1 Aug 2025; disabled + no cloud = factory reset | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Troubleshooting_and_Support/Troubleshooting/Using_the_Cisco_Meraki_Device_Local_Status_Page ; https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Troubleshooting_and_Support/Troubleshooting/Configuring_the_Local_Status_Page |
| SecurePort | Network-wide > General > Device configuration; cert-based 802.1X for MR; same org only; models MS210/225/250/350/355/410/425/450 on MS 14.15; not LACP | https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Access_Control/Secure-Port |
| 802.1X and MAB (ISE) | Switching > Configure > Access policies; Hybrid = 802.1X then MAB after 8 s; host modes; CoA UDP/1700 | https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Access_Control/MS_Switch_Access_Policies_(802.1X) ; Campus LAN guide (Hybrid, single-host, multi-domain advice) |
| Restricted VLANs for unauth/failed/RADIUS-down | Guest, failed authentication, critical authentication VLAN (needs RADIUS monitoring) | same |
| Group policy ACLs (Filter-Id) | Network-wide > Configure > Group policies; Filter-Id; stateless; IP/CIDR only; no trunk, no multi-host; unmatched Filter-Id drops traffic | https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Access_Control/Meraki_MS_Group_Policy_Access_Control_Lists |
| MAC allow / sticky MAC | Up to 20; sticky 1–20, persists through reboots, excess denied; MS390/C9300-M CS 16+ | https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Port_and_VLAN_Configuration/Switch_Ports |
| Shut unused ports | Port enable/disable on Switch ports; manually disabled port stays disabled with a schedule | Switch Ports; Port Schedules |
| Isolate guest and IoT ports | Isolated-to-isolated blocked; MS390/Catalyst L2 same VLAN only; per switch/stack; don't isolate uplinks | https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Port_and_VLAN_Configuration/Restricting_Traffic_with_Isolated_Switch_Ports |
| Port schedules | Switching > Configure > Port schedules; up to 5 per network; applied per port; up to 30 min to take effect | https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Access_Control/Port_Schedules |
| Adaptive policy (SGT) | Current (no deprecation). Organization > Adaptive policy; MS130X/R, MS150 MS17+, MS390 MS14+, C9300-M CS15-21-1+, cloud-native IOS XE 17.15.2+; Advanced (per-device, co-term) or Advantage (subscription); default allow all; keep infrastructure group SGT 2; Peer SGT capable off to non-SGT devices | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Configuration_Guides/Adaptive_Policy/Adaptive_Policy_Overview ; Campus LAN guide |
| DHCP snooping (block rogue DHCP) | Switching > Monitor > DHCP Servers & ARP; default Allow, can be Block with allowed MAC list; new UI adds DHCPv6 Guard/RA Guard, not on Catalyst | https://documentation.meraki.com/Switching/MS_-_Switches/Operate_and_Maintain/Monitoring_and_Reporting/MS_DHCP_Servers |
| Dynamic ARP Inspection | Off by default; all ports untrusted; trust switch/AP ports first; DHCP subnets only; static IPs blocked unless Allow list; not MS220/MS320 | https://documentation.meraki.com/Switching/MS_-_Switches/Operate_and_Maintain/How-Tos/How_to_Configure_Dynamic_ARP_Inspection |
| STP guards | Switch ports > Edit > STP guard (Root guard, BPDU guard, Loop guard); needs RSTP (on by default); root priority 4096; loop guard with UDLD; BPDU guard on client ports, root guard towards access switches | https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Port_and_VLAN_Configuration/Configuring_Spanning_Tree_on_Meraki_Switches_(MS) ; Campus LAN guide |
| Storm control | Switch > Configure > Switch settings > Storm Control, 1–99%, then per port; Catalyst/MS390 drop all of that type over limit; avoid low multicast thresholds with routing; campus guide "recommended to be set to 1%" | https://documentation.meraki.com/Switching/MS_-_Switches/Operate_and_Maintain/How-Tos/Storm_Control_for_MS ; Campus LAN guide |
| Switch ACLs | Switch > Configure > ACL; stateless; first match; default Permit Any Any; allow management VLAN; MS390/C9300-M ignore rules with VLAN field | https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Layer_3_Switching/Configuring_ACLs |
| Alert on new DHCP servers / RAs; review DAI blocks (Validate) | Alerts for new DHCP server or RA, Network-wide > Configure > Alerts, not for template-bound switches; DAI blocks in event log and DHCP Servers & ARP; campus guide: check DHCP snooping regularly | MS DHCP Servers; DAI page; Campus LAN guide |

Campus LAN guide URL: https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Architecture_and_Best_Practices/Meraki_Campus_LAN%3B_Planning%2C_Design_Guidelines_and_Best_Practices
EOL page: https://documentation.meraki.com/Platform_Management/Product_Information/End-of-Life_Notices/Meraki_End-of-Life_(EOL)_Products_and_Dates

## Uncertain points

1. **Blackhole VLAN for unused ports.** No Meraki page recommends it. The page says "Otherwise, an access port in an unused VLAN with no Layer 3 interface", which is general practice, not a Meraki-sourced claim. Remove it if every claim must have a vendor source.
2. **Port schedules.** The page shows ports enabled inside a window; that ports go off outside it is implied, not stated. Worded neutrally ("Turn on ports only when needed").
3. **Rollback for MS.** The staged-upgrade rollback text isn't limited to Cloud Config, so the label now covers MS. The page's only rollback limit applies to the IOS XE upgrade-status view.
4. **Local status page mandatory password.** The overview page says "devices created after August 1, 2025"; the Configuring page says "networks created after August 1, 2025". The page follows the Configuring article ("networks"). Exact Dashboard field labels aren't given on either page.
5. **Storm control model support.** The storm control page lists the "MS100 series" as supported; the Campus LAN guide says it isn't supported on MS120, MS220 or MS320. The page names only MS220/MS320 as excluded. Check the MS120 status.
6. **Menu prefix.** Meraki pages use both "Switch >" and "Switching >". Each item uses the prefix its source page uses.
7. **Live Protect on MS.** Not supported as far as the docs show: no MS model is listed, and none is explicitly excluded.
8. **Adaptive policy licence.** The Campus LAN guide still says "MS390 Advanced License"; the current overview lists the wider model set and Advanced/Advantage licensing. The page follows the overview.
9. **The old org page's "802.1X on MS switch ports (Cisco ISE)"** is replaced here. The agent rewriting cisco-meraki.md should drop it there or point it here.
