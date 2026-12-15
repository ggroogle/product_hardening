---
title: Meraki switches
vendor: cisco
practice: networking
order: 6
---

Meraki MS switches and Catalyst switches in Meraki Dashboard. Cloud Config: Dashboard holds the config. Device config: the switch keeps its CLI config, so also apply the [Catalyst switches checklist](cisco-catalyst-standalone.html). Org-wide controls: [Dashboard (Meraki & Catalyst)](cisco-meraki.html).

::: warning
**Replace MS220, MS320 and MS420 switches.** Support ended: MS420 31 Oct 2023, MS320 31 Mar 2024, MS220 29 Jul 2024, MS220-8 and MS220-8P 21 Sep 2025. None supports Dynamic ARP Inspection; MS220 and MS320 also lack storm control.
:::

## Discover

::: checklist
- **Keep a live inventory of every switch, model and firmware (Meraki Dashboard).** Organization > Configure > Inventory (Download); API `GET /organizations/{organizationId}/devices` (`model`, `firmware`).
- **Track end of support per switch.** Inventory: add the End of Support date column (gear icon; co-termination and subscription licensing). MS dates: Meraki End-of-Life Products and Dates. See [End-of-life hardware and software review](discover-end-of-life.html).
- **Confirm switch local management on device config switches isn't reachable from the internet.** External scan of your public ranges. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Subscribe to IOS XE and Meraki advisories.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory. MS and CS firmware: read each changelog's fixes.
- **Check device config releases in the Cisco Software Checker.** IOS XE release from the inventory.
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#networking). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
- **Watch firmware status for every switch network.** Organization > Monitor > Firmware upgrades: Warning (End of Firmware Maintenance within 6 months), Critical (passed; may have security vulnerabilities).
:::

## Patch

::: checklist
- **Shield first, then patch (Cisco Live Protect).** Cloud Config C9350 and C9550 Smart Switches on IOS XE 26.2.1+; beta in early access (turn on Security Advisories, below), included in Essentials; not available in device config mode; MS switches (including MS390) aren't listed; Security > Security Advisories > Live Protect Shields, ••• > Deploy available; Monitor then Enforce mode (Promote to Enforcing); no reboot; it buys time to patch in the planned window, not instead of patching; retire (deactivate) the shield once the fixed release is installed. Check with Cisco for current device support.
- **Patch from a central platform: deploy Meraki Dashboard firmware upgrades for every switch.** Organization > Monitor > Firmware upgrades: every network's firmware and status (Good, Warning, Critical), bulk scheduling filtered by device type, version or status, upgrade now or later; MS, CS (MS390, C9300-M) and IOS XE switches. Device config switches: Schedule upgrades with Configuration Source: Device. See [Patch and config automation](patch-automation.html).
- **Patch exploited flaws in hours, not weeks.** Schedule Upgrades: upgrade now, on every affected network at once (MS and Cloud Config); Cloud Config Smart Switches: the Live Protect shield above as the interim mitigation, otherwise the advisory's workaround; a pre-approved emergency change. Internet-facing network devices: 48 hours. [Essential Eight timeframes](framework.html#e8). Check with Cisco for current device support. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Upgrade MS to the fixed release in the latest Meraki hardening advisory.** Oct 2026 release: Critical, no workarounds; Catalyst switches in Dashboard take the Aug 2026 IOS XE hardening release. Fixed releases: [Current threats](current-threats-cisco.html#networking).
- **Device config: schedule IOS XE upgrades in Dashboard, or patch on the CLI.** Install mode required. Max 50 switches per run; no ISSU, xFSU or automatic rollback.
- **Migrate switches off legacy Cloud Monitoring.** It ended 31 Mar 2026. Move to device or cloud configuration.
- **Turn on Security Advisories.** Early access: Organization > Early Access.
- **Patch the Meraki tunnel information disclosure.** Catalyst 9200, 9300, MS390, CW9800H1 connected to Dashboard; no workaround. Check with `show meraki connect brief`. Fixed releases: [Current threats](current-threats-cisco.html#networking).
- **Stage switch upgrades in groups (MS and Cloud Config).** Organization > Monitor > Firmware upgrades > Schedule Upgrades, staged upgrades for a single switch network; edit groups under Switch > Staged Upgrades; access layer first, core last. Not for template-bound networks; Meraki-scheduled bulk upgrades don't follow staged upgrades by default; device config switches must sit in a group but staged upgrades skip them. See [Network firmware and appliance updates](patch-network-firmware.html).
- **Upgrade every member of a switch stack together.** Stacks upgrade as one device: put every member in the same upgrade group. Bring a new member online alone and update it to the stack's firmware before stacking.
- **Set an out-of-hours preferred upgrade time for every switch network.** Upgrades can be scheduled or deferred one month at a time; MS upgrade barriers need an intermediate release first.
- **Roll back a bad staged upgrade (MS and Cloud Config).** Rollback/Cancel with a scheduled time returns started groups to the pre-upgrade firmware.
:::

## Harden

### Dashboard access

::: checklist
- **Sign in with SAML SSO and MFA (Cisco Duo).** Two or more full organisation admins on a domain you control; one vaulted local emergency admin, for SAML failure only.
- **Give admins least privilege: scope them to the networks they run.** Local accounts: enforce 2FA and login IP ranges. These settings don't apply to SAML admins.
- **Treat API keys like passwords.** A key carries its admin's privileges and is permanent until revoked (two per admin): Organization > API & Webhooks > API keys and access; keep keys out of source code; revoke unused keys.
- **Apply the full org-wide list in the [Dashboard (Meraki & Catalyst)](cisco-meraki.html) checklist.**
:::

### Switch management

::: checklist
- **Use Cloud Config where the feature set fits.** Required for Live Protect. Conversion wipes the local CLI config; reverting needs Meraki Support. Check with Cisco for current device support.
- **Device config switches: apply the [Catalyst switches checklist](cisco-catalyst-standalone.html).**
- **Keep switch management on a dedicated management VLAN.** Default is VLAN 1; no Layer 3 interface on the management VLAN; send RADIUS, SNMP and syslog from an Alternate Management Interface (Network-wide > General) when those servers sit on another VLAN.
- **Turn off the local status page, or set a strong password.** Network-wide > General > Device configuration; on by default; default login on MS 17+ and CS 17+: `admin` and the serial number (earlier firmware: the serial number with no password); networks created after 1 Aug 2025 require a password to be set; don't set an empty one. Disabled with no cloud connection: factory reset only.
- **Turn on SecurePort for Meraki access points on MS ports.** Network-wide > General > Device configuration: the AP authenticates by 802.1X with a cloud-issued certificate and gets full access only in the same organisation. MS210, MS225, MS250, MS350, MS355, MS410, MS425, MS450 on MS 14.15+; not on LACP ports.
:::

### Access ports

::: checklist
- **Authenticate access ports with 802.1X and MAB (Cisco ISE).** Switching > Configure > Access policies: Hybrid authentication (802.1X, then MAB after 8 seconds) where not every device does 802.1X; single-host (default) or multi-domain (phone and PC); RADIUS CoA (UDP 1700); apply under Switching > Monitor > Switch ports.
- **Put unauthenticated, rejected and RADIUS-down clients in restricted VLANs.** Access policy: guest VLAN (no authentication), failed authentication VLAN (RADIUS reject), critical authentication VLAN (all RADIUS servers unreachable; needs RADIUS monitoring).
- **Apply per-user ACLs from Cisco ISE with group policies.** Network-wide > Configure > Group policies (Custom network firewall & shaping rules); access policy: RADIUS attribute specifying group policy name = Filter-Id. Stateless, IP and CIDR only; not on trunk or multi-host ports; a Filter-Id with no matching group drops the client's traffic.
- **Lock ports without 802.1X to known MACs.** Access policy: MAC allow list (up to 20) or Sticky MAC allow list (1–20; learned MACs persist through reboots; further MACs are denied). MS390 and C9300-M: CS 16+.
- **Shut unused ports.** Switching > Monitor > Switch ports > Edit: disable the port; a disabled port stays off even with a port schedule. Ports left on: an 802.1X access policy (below).
- **Isolate guest and IoT ports.** Switch ports > Edit > Isolation: blocks traffic between isolated ports on the same switch or stack; MS390 and Catalyst: Layer 2 in the same VLAN only. Don't isolate uplinks.
- **Turn on ports only when needed (port schedules).** Switching > Configure > Port schedules (up to 5 per network), applied per port; changes take up to 30 minutes.
- **Segment users and devices with adaptive policy (Advanced licence; Advantage on subscription).** Organization > Adaptive policy: MS130X/R and MS150 on MS 17+, MS390 on MS 14+, C9300-M on CS 15.21.1+, cloud-native IOS XE 17.15.2+. Default is allow all; keep the infrastructure group (SGT 2); turn off Peer SGT capable on trunks to non-SGT devices.
:::

### Layer 2 protection

::: checklist
- **Block rogue DHCP servers (DHCP snooping).** Switching > Monitor > DHCP Servers & ARP: change the default policy from Allow to Block, then list your DHCP servers' MACs. The new UI adds DHCPv6 Guard and RA Guard (not on Catalyst switches).
- **Turn on Dynamic ARP Inspection on DHCP subnets.** Trust ports to switches and APs first (all ports start untrusted), then enable it network-wide on DHCP Servers & ARP; off by default. Static-IP hosts are blocked unless on the Allow list. Not on MS220, MS320 or MS420.
- **Set STP guards: BPDU guard on access ports, root guard towards downstream switches, loop guard with UDLD on redundant links.** Switching > Monitor > Switch ports > Edit > STP guard; needs RSTP on (default); root bridge priority 4096 (Switching > Configure > Switch settings).
- **Turn on storm control.** Switch > Configure > Switch settings > Storm Control (1–99% of port bandwidth; Meraki's campus guide suggests 1%), then per port. MS390 and Catalyst drop all traffic of that type while over the limit; avoid low multicast limits with routing protocols. Not on MS220 or MS320; Meraki's campus guide also excludes MS120 but its storm control guide lists the MS100 series, so check with Meraki.
- **Filter traffic between VLANs with switch ACLs.** Switch > Configure > ACL: stateless, first match wins, default Permit Any Any; allow the management VLAN and Dashboard traffic. MS390 and C9300-M ignore rules with a VLAN field.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: use the Meraki Dashboard change log and change alerts.** Organization > Monitor > Change log: time, admin, page, old and new value, kept two years (12 months in the EU); Network-wide > Configure > Alerts: "Configuration settings are changed" for any Dashboard change. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Compare configuration changes with the baseline on a schedule.** API `GET /organizations/{organizationId}/configurationChanges` (`oldValue`, `newValue`); Organization > Change log. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Device config switches: diff the running config.** `show archive config differences`; see the [Catalyst switches checklist](cisco-catalyst-standalone.html).
- **Re-baseline after each major switch firmware release.** Check the firmware changelog for new or changed defaults; update the baseline used for the change-log comparison.
- **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes ports or networks left off the standard settings.
:::

## Validate

::: checklist
- **Re-validate the security posture on a schedule (Meraki Dashboard).** Re-run the comparison with the baseline (`configurationChanges` API) and review the change log; set and record a target; track the number of unapproved changes.
- **Send the event log and syslog to a central platform (Splunk).** MS sends the Event Log role only; switch roles need a non-encrypted syslog server entry.
- **Alert on config changes and switches going offline.**
- **Alert on new DHCP servers and router advertisements, and review DAI blocks.** Network-wide > Configure > Alerts (not for template-bound switches); Switching > Monitor > DHCP Servers & ARP and the event log; set and record a review target.
- **Treat shield hits as attack signals (Cisco Live Protect).** Security > Security Advisories > Live Protect Shields: hit counters (up to 15 minutes to appear); CLI: `show platform software live-protect shield`; investigate the source. Check with Cisco for current device support.
- **Quarterly: review API keys, integrations, admins and their scope.**
- **After each patch window, confirm every switch reports the fixed release.** API `GET /organizations/{organizationId}/devices` (`firmware`); Organization > Monitor > Firmware upgrades.
- **Alert on any switch not on its network's scheduled firmware.** Compare `firmware` per network with the approved version. See [Exposure validation](validate-exposure-tenable.html).
:::

::: sources
**Sources:** [Organization Settings](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Menu/Organization_Settings) · [Live Protect Configuration Guide](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide) · [cisco-sa-iosxe_infodis-6J847uEB](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-iosxe_infodis-6J847uEB) · [IOS XE upgrades, device config mode](https://documentation.meraki.com/Switching/Cloud_Management_with_IOS_XE/Operate_and_Maintain/Schedule_and_Monitor_IOS_XE_Firmware_Upgrades_for_Device_Config_Mode_Switches) · [Cloud Monitoring end of service](https://documentation.meraki.com/Cloud_Monitoring_for_Catalyst/End-of-Service_for_cloud_monitoring_and_onboarding_application) · [Release Notes for Cisco C9350 Series Smart Switches, Release Cisco IOS XE 26.2.x](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/release-notes/c9350-series-smart-switches-release-notes-262x.html) · [Cisco Trust Center: Live Protect](https://www.cisco.com/site/us/en/about/trust-center/live-protect.html)
· [Using the Organization Inventory](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Inventory_and_Devices/Using_the_Organization_Inventory) · [Meraki API: Get Organization Devices](https://developer.cisco.com/meraki/api-v1/get-organization-devices/) · [Meraki Switching Firmware Upgrades (staged upgrades)](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Meraki_Switching_Firmware_Upgrades) · [Meraki API: Get Organization Configuration Changes](https://developer.cisco.com/meraki/api-v1/get-organization-configuration-changes/) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Managing Firmware Upgrades](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Meraki: Organization Change Log](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Change_Log) · [Meraki: Alerts and Notifications](https://documentation.meraki.com/General_Administration/Cross-Platform_Content/Alerts_and_Notifications)
· [Meraki End-of-Life Products and Dates](https://documentation.meraki.com/Platform_Management/Product_Information/End-of-Life_Notices/Meraki_End-of-Life_%28EOL%29_Products_and_Dates) · [Meraki Campus LAN: Planning, Design Guidelines and Best Practices](https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Architecture_and_Best_Practices/Meraki_Campus_LAN%3B_Planning%2C_Design_Guidelines_and_Best_Practices) · [MS Switch Access Policies (802.1X)](https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Access_Control/MS_Switch_Access_Policies_%28802.1X%29) · [Meraki MS Group Policy Access Control Lists](https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Access_Control/Meraki_MS_Group_Policy_Access_Control_Lists) · [Switch Ports](https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Port_and_VLAN_Configuration/Switch_Ports) · [Restricting Traffic with Isolated Switch Ports](https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Port_and_VLAN_Configuration/Restricting_Traffic_with_Isolated_Switch_Ports) · [Port Schedules](https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Access_Control/Port_Schedules) · [SecurePort](https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Access_Control/Secure-Port) · [Adaptive Policy Overview](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Configuration_Guides/Adaptive_Policy/Adaptive_Policy_Overview) · [MS DHCP Servers](https://documentation.meraki.com/Switching/MS_-_Switches/Operate_and_Maintain/Monitoring_and_Reporting/MS_DHCP_Servers) · [How to Configure Dynamic ARP Inspection](https://documentation.meraki.com/Switching/MS_-_Switches/Operate_and_Maintain/How-Tos/How_to_Configure_Dynamic_ARP_Inspection) · [Configuring Spanning Tree on Meraki Switches (MS)](https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Port_and_VLAN_Configuration/Configuring_Spanning_Tree_on_Meraki_Switches_%28MS%29) · [How to Configure Storm Control on MS and Catalyst Switches](https://documentation.meraki.com/Switching/MS_-_Switches/Operate_and_Maintain/How-Tos/Storm_Control_for_MS) · [Configuring ACLs](https://documentation.meraki.com/Switching/MS_-_Switches/Design_and_Configure/Configuration_Guides/Layer_3_Switching/Configuring_ACLs) · [Alternate Management Interface on MS Devices](https://documentation.meraki.com/Switching/MS_-_Switches/Operate_and_Maintain/How-Tos/Alternate_Management_Interface_on_MS_Devices) · [Local Status Page: Overview](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Troubleshooting_and_Support/Troubleshooting/Using_the_Cisco_Meraki_Device_Local_Status_Page) · [Configuring the Local Status Page](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Troubleshooting_and_Support/Troubleshooting/Configuring_the_Local_Status_Page) · [Meraki Dashboard API: Authorization](https://developer.cisco.com/meraki/api-v1/authorization/) · [Syslog Server Overview and Configuration](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Monitoring_and_Reporting/Syslog_Server_Overview_and_Configuration) · [Cisco Meraki Security Hardening Release, Oct 2026](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-meraki-os-drbEX9GH)
:::
