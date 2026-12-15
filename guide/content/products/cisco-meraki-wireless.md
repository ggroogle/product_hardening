---
title: Meraki wireless
vendor: cisco
practice: networking
order: 5
---

Meraki MR and Cisco Wireless CW916x and CW917x access points in Meraki cloud management mode (APs joined to a Catalyst 9800 run IOS XE and aren't covered); for org-wide controls see [Dashboard (Meraki & Catalyst)](cisco-meraki.html).

::: warning
**Replace end-of-support APs.** Support ended 21 Jul 2026 for MR33, MR42, MR42E, MR45, MR52, MR53, MR53E, MR74 and MR84; MR30H ends 26 Jul 2027, MR55 1 Aug 2027, MR20 13 Jun 2028.
:::

## Discover

::: checklist
- **Keep a live inventory of every AP, model, firmware and management mode (Meraki Dashboard).** Organization > Configure > Inventory (Download); API `GET /organizations/{organizationId}/devices` (`productType` wireless, `model`, `firmware`). CW916x and CW917x can run in Meraki or Catalyst 9800 mode: record which.
- **Track end of support and firmware caps per AP.** Inventory: End of Support date column. MR20, MR30H, MR33, MR42/42E, MR52, MR53/53E, MR70, MR74 and MR84 stop at MR30.x; MR45 and MR55 stop at MR31.x; MR30.x gets critical security patches only, so set and record a replacement date. See [End-of-life hardware and software review](discover-end-of-life.html).
- **Keep a register of every SSID and its security settings.** Wireless > Configure > SSIDs; API `GET /networks/{networkId}/wireless/ssids` (`enabled`, `authMode`, `encryptionMode`, `splashPage`, `ipAssignmentMode`). Flag open, WEP and shared-PSK SSIDs.
- **Find rogue APs plugged into your LAN (Air Marshal, included in MR Enterprise).** Wireless > Monitor > Air Marshal: Rogue SSIDs are those seen on the wired LAN. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Subscribe to Meraki MR advisories.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory.
- **Watch wireless firmware status.** Organization > Monitor > Firmware upgrades > Overview: Warning (End of Firmware Maintenance within 6 months) and Critical (passed).
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#networking). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Meraki Dashboard firmware upgrades for every wireless network.** Organization > Monitor > Firmware upgrades > Schedule Upgrades: filter by device type, upgrade now or schedule up to a month ahead; wireless upgrades run in batches of 80 within a one-hour slot. See [Patch and config automation](patch-automation.html).
- **Patch exploited flaws in hours, not weeks.** Schedule Upgrades: Perform the upgrade now, on every affected wireless network at once; the advisory's workaround until then; a pre-approved emergency change. Other network devices: 1 month (48 hours at ML3). [Essential Eight timeframes](framework.html#e8). Live Protect: MR subscription tiers list it, but Cisco documents shields only for Cloud Config switches and routers so far. Check with Cisco for current device support. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Upgrade MR to the fixed release in the latest Meraki hardening advisory.** Oct 2026 release: Critical, no workarounds. Fixed releases: [Current threats](current-threats-cisco.html#networking).
- **Upgrade APs with Minimize client downtime (MR 26.8+).** Network-wide > General: upgrade strategy; APs upgrade in automatic groups while clients roam to the others. Works with templates.
- **Roll each release out in waves by network.** Pilot network first, then the rest, each on its own scheduled time; Recommended or GA releases only, no beta in production. See [Network firmware and appliance updates](patch-network-firmware.html).
- **Keep a rollback path.** Firmware upgrades > Overview > Most recent upgrades > Rollback, within 14 days, to the previous version only.
:::

## Harden

### Dashboard access

::: checklist
- **Sign in with SAML SSO and MFA (Cisco Duo).** Enforce MFA in your IdP; keep one vaulted local emergency admin. Full list: [Dashboard (Meraki & Catalyst)](cisco-meraki.html); see [Identity: MFA and admin access review](harden-identity.html).
- **Scope admins to the networks they run.** Read-only or monitor-only for helpdesk; guest ambassador for staff who only manage guest accounts.
- **Issue API keys from service accounts only, behind login IP ranges.** Vault and rotate; keys never expire.
:::

### Authentication and encryption

::: checklist
- **Use WPA3-Enterprise (802.1X, Cisco ISE) on corporate SSIDs.** Wireless > Configure > Access control: Enterprise with my RADIUS server, WPA3 Only; WPA3 192-bit for EAP-TLS with certificates; ISE turns on RADIUS CoA (UDP 1700); clients must validate the server certificate (push the 802.1X profile from your MDM).
- **Time-box WPA3 transition mode.** Meraki recommends 802.11w Enabled with it so WPA2 clients can join, so PMF isn't enforced on every connection; set a date to move to WPA3 Only. 6 GHz carries WPA3 only, even on a transition SSID.
- **Run RADSec to the RADIUS server (MR 30.X+).** RADIUS over TLS with mutual certificate checks; one organisation CA; Wireless > Configure > Access control: enable RADSec per SSID.
- **Use Identity PSK where 802.1X isn't possible.** IoT and headless devices: one key per device group, each mapped to a group policy and VLAN; with RADIUS (Cisco ISE, MR 26.5+) or without (up to 5,000 keys per SSID, MR 30.1+). No WPA3; no 802.11r without RADIUS.
- **Set 802.11w (protected management frames) to Required where every client supports it.** Wireless > Configure > Access control; off by default; Enabled admits legacy clients; mandatory with WPA3 and on 6 GHz.
- **Retire WEP and shared PSKs.** MR 30.X disables WEP SSIDs; rotate any remaining PSK on a schedule; use SAE with Hash-to-Element on 6 GHz.
:::

### Guest and segmentation

::: checklist
- **Put guests on their own SSID and VLAN, with client isolation.** NAT mode isolates clients always; bridge mode: turn on Wireless client isolation (off by default; DHCP clients only; IPv6 from MR 29.1).
- **Deny guest and IoT SSIDs access to the LAN.** Wireless > Configure > Firewall & traffic shaping: Layer 3 deny Local LAN above any allow rule (first match wins; stateless); Layer 7 rules block risky application categories.
- **Use a sign-on splash page, not click-through, on guest SSIDs.** Meraki authentication, your RADIUS or Cisco ISE sponsored guest; Controller disconnection behaviour: Restricted; Block all access until sign-on is complete; keep the walled garden minimal. OWE encrypts without authenticating; OWE Transition isn't allowed on 6 GHz or Wi-Fi 7.
- **Tag each SSID to its own VLAN.** External DHCP server assigned, AP on a trunk port; corporate, guest and IoT apart; identity-based SGTs with Adaptive Policy (MR Advanced or Advantage; ISE 3.1 Patch 2+ syncs policy). See [Network segmentation and firewall rules](harden-segmentation.html).
- **Apply group policies per user or device.** Network-wide > Configure > Group policies: VLAN, Layer 3/7 rules, bandwidth; assigned by RADIUS attribute or iPSK; use splash bypass only for devices that can't use a splash page.
- **Turn on DHCP Guard and RA Guard.** Wireless > Firewall & traffic shaping: block rogue DHCP servers and IPv6 router advertisements.
- **Disable unused SSIDs.** Wireless > Configure > SSIDs; no more than 3 SSIDs per AP; use AP tags to limit where each SSID broadcasts.
:::

### Wireless threats

::: checklist
- **Give Air Marshal a scanning radio.** APs with a dedicated tri-band scanning radio scan all the time; dual-radio APs: Air Marshal mode or the AirMarshal tag, about 1 per 4 client-serving APs.
- **Set Air Marshal policies.** Wireless > Monitor > Air Marshal > Configuration: allow list for your own SSIDs, alerting list for your SSID names and look-alikes (wildcards), block list for known-bad SSIDs.
- **Contain only rogues proven on your LAN, with legal sign-off.** Cisco: "Containment can have legal implications when launched against neighbor networks, and it may harm your own network". Off by default; can't contain on 6 GHz, PMF-protected SSIDs or (from the scanning radio) DFS channels; record each containment decision.
- **Treat spoofs, malicious broadcasts and packet floods as incidents.** Locate the source from the Seen by AP signal; remove the device.
:::

### Management

::: checklist
- **Disable AP local status pages, or change the credentials.** Network-wide > General > Device configuration; turn off remote (LAN IP) access. Default login: admin and the serial number on current firmware (Meraki pages cite MR 31.7.1+ and MR 32+); older firmware: the serial number with no password. Networks created after 1 Aug 2025 require a password to be set; don't set an empty one.
- **Put AP management on its own VLAN.** Wireless > Monitor > Access points > Edit: management VLAN; native VLAN on the trunk = AP management VLAN for zero-touch; Alternate Management Interface (MR 26.x+) sources RADIUS, SNMP, syslog and LDAP from a separate VLAN.
- **Lock down the AP uplink port.** Trunk only the management and SSID VLANs; PortFast trunk, BPDU guard and root guard.
- **Mount APs securely, out of reach.** Engage the mounting bracket's security screw; use the Kensington lock point where APs are within reach.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: bind wireless networks to configuration templates and use the change log and change alerts.** Organization > Configuration templates; Organization > Monitor > Change log (admin, page, old and new value); Network-wide > Configure > Alerts: "Configuration settings are changed". Local changes override a template. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Compare SSID security settings with the baseline on a schedule.** API `GET /networks/{networkId}/wireless/ssids` and `GET /organizations/{organizationId}/configurationChanges` (`oldValue`, `newValue`). See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Re-baseline after each major MR release.** Check the firmware changelog for new or changed defaults; update templates and the baseline.
- **Give every baseline exception an owner and an expiry date.** Includes transition-mode SSIDs, shared PSKs and 802.11w left at Enabled; fix or re-approve at expiry.
:::

## Validate

::: checklist
- **Re-validate the security posture on a schedule (Meraki Dashboard).** Re-export SSID settings by API and compare with the baseline, review Air Marshal and the change log; set and record a target; track open exceptions.
- **Send the event log and syslog to a central platform (Splunk).** Network-wide > Configure > General: roles Event Log, Air Marshal events, Wireless Flows and Wireless URLs; encrypted (TLS) syslog needs MR 33.1+ (an AP downgraded below it sends no syslog).
- **Alert on rogue and spoofed SSIDs.** Network-wide > Configure > Alerts: "A rogue access point is detected"; Air Marshal alerting list; webhooks to your SIEM.
- **Alert on config changes and APs going offline.** "Configuration settings are changed"; "A gateway goes offline".
- **Watch connection failures.** Meraki Health: Wireless > Monitor > Overview (Connection health) and Access points > Health; a spike in authentication failures can mean an attack or a RADIUS fault.
- **Test guest isolation after every change.** From a guest client, confirm no reach to the LAN, AP management or other clients.
- **Quarterly: review iPSKs, guest accounts, group policies and Air Marshal allow lists.**
- **After each patch window, confirm every AP reports the fixed release.** API `GET /organizations/{organizationId}/devices` (`firmware`); `GET /organizations/{organizationId}/firmware/upgrades/byDevice`. See [Exposure validation](validate-exposure-tenable.html).
:::

::: sources
**Sources:** [Meraki Wireless for Enterprise Best Practices: Security](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Meraki_Wireless_for_Enterprise_Best_Practices/Meraki_Wireless_for_Enterprise_Best_Practices_-_Security) · [Meraki Wireless for Enterprise Best Practices: Architecture](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Meraki_Wireless_for_Enterprise_Best_Practices/Meraki_Wireless_for_Enterprise_Best_Practices_-_Architecture) · [WPA3 Encryption and Configuration Guide](https://documentation.meraki.com/Wireless/Design_and_Configure/Configuration_Guides/Encryption_and_Authentication/WPA3_Encryption_and_Configuration_Guide) · [802.11w Management Frame Protection](https://documentation.meraki.com/Wireless/Design_and_Configure/Architecture_and_Best_Practices/802.11w_Management_Frame_Protection_MFP) · [MR RADSec](https://documentation.meraki.com/Wireless/Design_and_Configure/Configuration_Guides/Encryption_and_Authentication/MR_RADSec) · [IPSK with RADIUS Authentication](https://documentation.meraki.com/Wireless/Design_and_Configure/Configuration_Guides/Encryption_and_Authentication/IPSK_with_RADIUS_Authentication) · [IPSK Authentication without RADIUS](https://documentation.meraki.com/Wireless/Design_and_Configure/Configuration_Guides/Encryption_and_Authentication/IPSK_Authentication_without_RADIUS) · [Change of Authorization with RADIUS (CoA) on MR](https://documentation.meraki.com/Wireless/Design_and_Configure/Configuration_Guides/Encryption_and_Authentication/Change_of_Authorization_with_RADIUS_(CoA)_on_MR_Access_Points) · [Configuring RADIUS Authentication with WPA2-Enterprise](https://documentation.meraki.com/Wireless/Design_and_Configure/Deployment_Guides/MAC-Based_Access_Control_Using_Microsoft_NPS_-_MR_Access_Points/Configuring_RADIUS_Authentication_with_WPA2-Enterprise) · [Wireless Client Isolation](https://documentation.meraki.com/Wireless/Operate_and_Maintain/How_Tos/Firewall_and_Traffic_Shaping/Wireless_Client_Isolation) · [MR Firewall Rules](https://documentation.meraki.com/Wireless/Operate_and_Maintain/How_Tos/Firewall_and_Traffic_Shaping/MR_Firewall_Rules) · [Splash Page Overview](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Configuration_Guides/Splash_Page_Configuration/Splash_Page_Overview) · [VLAN Tagging on MR Access Points](https://documentation.meraki.com/Wireless/Design_and_Configure/Configuration_Guides/Client_Addressing_and_Bridging/VLAN_Tagging_on_MR_Access_Points) · [Creating and Applying Group Policies](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Creating_and_Applying_Group_Policies) · [Air Marshal](https://documentation.meraki.com/Wireless/Operate_and_Maintain/User_Guides/Monitoring_and_Reporting/Air_Marshal)
· [Using the Device Local Status Page](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Troubleshooting_and_Support/Troubleshooting/Using_the_Cisco_Meraki_Device_Local_Status_Page) · [Management VLANs on Meraki Access Points](https://documentation.meraki.com/Wireless/Operate_and_Maintain/User_Guides/Monitoring_and_Reporting/Understanding_and_Configuring_Management_VLANs_on_Cisco_Meraki_Access_Points) · [CW9166 Installation Guide](https://documentation.meraki.com/Wireless/Install_and_Get_Started/Installation_Guides/CW9166_Installation_Guide) · [Managing Firmware Upgrades](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades) · [Access Point Firmware Upgrade Strategy](https://documentation.meraki.com/Wireless/Product_Information/Compatibility_and_Firmware/Access_Point_Firmware_Upgrade_Strategy) · [MR Firmware Restrictions Overview and FAQ](https://documentation.meraki.com/Wireless/Product_Information/Compatibility_and_Firmware/Cisco_Meraki_MR_Firmware_Restrictions_Overview_and_FAQ) · [Meraki End-of-Life Products and Dates](https://documentation.meraki.com/Platform_Management/Product_Information/End-of-Life_Notices/Meraki_End-of-Life_(EOL)_Products_and_Dates) · [Wi-Fi Generation and Standards (AP models)](https://documentation.meraki.com/Wireless/Product_Information/Overviews_and_Datasheets/AP_Capabilities) · [CW916x Family FAQ](https://documentation.meraki.com/Wireless/Operate_and_Maintain/FAQs/CW916x_Family_Frequently_Asked_Questions) · [Cisco Wireless Global Use Access Points Deployment Guide](https://www.cisco.com/c/en/us/td/docs/wireless/access_point/technical-reference/global-use-ap-dg.html) · [Subscription: MR Licensing](https://documentation.meraki.com/Platform_Management/Product_Information/Licensing/Subscription_-_MR_Licensing) · [Meraki MR License Guide](https://documentation.meraki.com/Platform_Management/Product_Information/Licensing/Meraki_MR_License_Guide) · [Live Protect Configuration Guide](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide) · [Dashboard Administrators and Permissions](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Managing_Dashboard_Access/Managing_Dashboard_Administrators_and_Permissions)
· [Syslog Server Overview and Configuration](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Monitoring_and_Reporting/Syslog_Server_Overview_and_Configuration) · [Network Alerts and Notifications](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Monitoring_and_Reporting/Network_Alerts_and_Notifications) · [Meraki Health Overview](https://documentation.meraki.com/General_Administration/Cross-Platform_Content/Meraki_Health_Overview) · [Meraki: Organization Change Log](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Change_Log) · [Meraki: Managing Multiple Networks with Configuration Templates](https://documentation.meraki.com/General_Administration/Templates_and_Config_Sync/Managing_Multiple_Networks_with_Configuration_Templates) · [Meraki API: Get Organization Devices](https://developer.cisco.com/meraki/api-v1/get-organization-devices/) · [Meraki API: Get Network Wireless SSIDs](https://developer.cisco.com/meraki/api-v1/get-network-wireless-ssids/) · [Meraki API: Get Organization Configuration Changes](https://developer.cisco.com/meraki/api-v1/get-organization-configuration-changes/) · [Meraki API: Get Organization Firmware Upgrades By Device](https://developer.cisco.com/meraki/api-v1/get-organization-firmware-upgrades-by-device/) · [Cisco Meraki Security Hardening Release, Oct 2026](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-meraki-os-drbEX9GH) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management)
:::
