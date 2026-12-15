# Write: Meraki wireless (cisco-meraki-wireless.md), 2026-12-15

Page: `guide/content/products/cisco-meraki-wireless.md`, 49 controls (Discover 4, Prioritise 3, Patch 6, Harden 28, Validate 8). build.py not run (as instructed).

## Scope decision

- **In scope:** Meraki MR APs and Cisco Wireless CW916x (CW9162I, CW9163E, CW9164I, CW9166I, CW9166D1) and CW917x (CW9171I, CW9172I, CW9172H, CW9174I, CW9176I, CW9176D1, CW9178I, CW9179F) in Meraki cloud management mode. Model list: https://documentation.meraki.com/Wireless/Product_Information/Overviews_and_Datasheets/AP_Capabilities
- **Out of scope:** CW APs joined to a Catalyst 9800 (they run IOS XE; also the Dashboard "cloud monitoring / hybrid" mode for 9800). CW916x and CW917x can be migrated between modes (CW916x FAQ; Global Use AP deployment guide, updated 24 Nov 2026), so the inventory item asks customers to record the mode. No Catalyst 9800 wireless page exists in the guide yet; worth a future page.
- **Campus Gateway (CW9800H1):** not covered here. It appears in current-threats-cisco (Meraki tunnel disclosure, Oct 2026 Meraki hardening release). The user may want it on this page or the Dashboard page.
- **Warning:** EoS dates verified on the EOL page: MR33, MR42, MR42E, MR45, MR52, MR53, MR53E, MR74, MR84 support ended 21 Jul 2026; MR30H 26 Jul 2027; MR55 1 Aug 2027; MR20 13 Jun 2028 (MR70 19 Feb 2029, MR56 7 Aug 2030 and MR36/44/46 31 Dec 2031 left out as not pressing). https://documentation.meraki.com/Platform_Management/Product_Information/End-of-Life_Notices/Meraki_End-of-Life_(EOL)_Products_and_Dates

## Live Protect

No Patch item 1. The Meraki Live Protect guide documents only Cloud Config C9350/C9550 switches and C8200 to C8500 Secure Routers ("currently supported on switches and routers operating in Cloud Config mode"); add-ons-cisco.md agrees. **Uncertain:** the Subscription: MR Licensing page lists "Live Protect" with ticks in both the Essential and Advantage columns, without models, firmware or status. That suggests AP support is coming, so I noted in the exploited-flaws item that "Cisco hasn't documented Live Protect shields for access points". Recheck at the next review.
- https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide
- https://documentation.meraki.com/Platform_Management/Product_Information/Licensing/Subscription_-_MR_Licensing

## Evidence per control

| Control | Evidence |
|---|---|
| Inventory (devices API, mode) | Reused org-page sources (Organization Inventory, Get Organization Devices); CW916x FAQ; Global Use AP DG |
| End of support, firmware caps | EOL page; https://documentation.meraki.com/Wireless/Product_Information/Compatibility_and_Firmware/Cisco_Meraki_MR_Firmware_Restrictions_Overview_and_FAQ ("cannot upgrade to MR31.1.x or higher"; "The team will deliver critical security patches for all the devices") |
| SSID register (API) | Get Network Wireless SSIDs: **developer.cisco.com page didn't render in the fetch tool**; endpoint and field names are standard Meraki API v1, not verified today |
| Rogue APs on LAN | Air Marshal https://documentation.meraki.com/Wireless/Operate_and_Maintain/User_Guides/Monitoring_and_Reporting/Air_Marshal; MR License Guide ("Security features like Air Marshal, Layer 3 and Layer 7 firewall rules" in MR Enterprise) |
| Advisories, KEV | Standard wording from sibling pages |
| Firmware status Warning/Critical | https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades |
| Patch from central platform (batches of 80, one-hour slot, month ahead) | Managing Firmware Upgrades |
| Exploited flaws | Managing Firmware Upgrades; E8 row from framework.md ("other network devices: 1 month (48 hours at ML3)"); fixed ISM sentence |
| Oct 2026 Meraki hardening release | current-threats-cisco.md (MR 30.7.3, 31.1.8.1, 32.2.5, 33.1.3); advisory cisco-sa-hardening-meraki-os-drbEX9GH (not re-fetched) |
| Minimize client downtime (MR 26.8+) | https://documentation.meraki.com/Wireless/Product_Information/Compatibility_and_Firmware/Access_Point_Firmware_Upgrade_Strategy |
| Waves by network; no beta in production | Managing Firmware Upgrades (per-network scheduling; beta "not recommended for production environments"). There's no documented AP staged-upgrade feature like the MS one; waves = per-network schedules |
| Rollback 14 days | Managing Firmware Upgrades |
| Dashboard access (SSO/MFA, scoping, guest ambassador, API keys) | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Managing_Dashboard_Access/Managing_Dashboard_Administrators_and_Permissions; API key facts reused from cisco-meraki.md |
| WPA3-Enterprise, 192-bit, transition risk, 6 GHz | https://documentation.meraki.com/Wireless/Design_and_Configure/Configuration_Guides/Encryption_and_Authentication/WPA3_Encryption_and_Configuration_Guide |
| ISE CoA (auto with ISE, port 1700) | Change of Authorization with RADIUS (CoA) on MR (search result summary of the Meraki page) |
| Client validates server certificate | Configuring RADIUS Authentication with WPA2-Enterprise ("server must host a certificate from a CA trusted by clients"); "push the profile from your MDM" is my wording |
| RADSec (MR 30.X+) | Enterprise Best Practices: Security; MR RADSec page (search summary). **Uncertain:** third parties cite MR 31.1.1+ or 33.1.2+ |
| Identity PSK (MR 26.5+, 5,000 keys on MR 30.1+, no WPA3/802.11r) | https://documentation.meraki.com/Wireless/Design_and_Configure/Configuration_Guides/Encryption_and_Authentication/IPSK_with_RADIUS_Authentication; IPSK without RADIUS (search summary; WPN page says MR 29.4.1 for 5,000, so minor inconsistency) |
| 802.11w | https://documentation.meraki.com/Wireless/Design_and_Configure/Architecture_and_Best_Practices/802.11w_Management_Frame_Protection_MFP (off by default; Required blocks non-PMF clients) |
| Retire WEP, rotate PSK, SAE H2E | Enterprise Best Practices: Security; WPA3 guide |
| Guest isolation | https://documentation.meraki.com/Wireless/Operate_and_Maintain/How_Tos/Firewall_and_Traffic_Shaping/Wireless_Client_Isolation |
| L3/L7 firewall, deny Local LAN | https://documentation.meraki.com/Wireless/Operate_and_Maintain/How_Tos/Firewall_and_Traffic_Shaping/MR_Firewall_Rules |
| Splash, OWE | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Configuration_Guides/Splash_Page_Configuration/Splash_Page_Overview; WPA3 guide (OWE transition not on 6 GHz / Wi-Fi 7) |
| VLAN per SSID, Adaptive Policy | VLAN Tagging on MR (search summary); Enterprise Best Practices: Security (Adaptive Policy MR Advanced, ISE 3.1 P2); Subscription: MR Licensing (Adaptive Policy = Advantage); MR License Guide |
| Group policies | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Creating_and_Applying_Group_Policies |
| DHCP Guard, RA Guard | Enterprise Best Practices: Security |
| Disable unused SSIDs, max 3 per AP, AP tags | Enterprise Best Practices: Architecture ("no more than 3 SSIDs per AP") |
| Air Marshal radio, policies, containment, legal quote, spoofs | Air Marshal page (quote verbatim); Enterprise Best Practices: Security ("Air Marshal will not contain any SSIDs" by default; PMF SSIDs can't be contained) |
| Local status page | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Troubleshooting_and_Support/Troubleshooting/Using_the_Cisco_Meraki_Device_Local_Status_Page (admin + serial on MR 31.7.1+; disable under Network-wide > General) |
| Management VLAN, AMI | https://documentation.meraki.com/Wireless/Operate_and_Maintain/User_Guides/Monitoring_and_Reporting/Understanding_and_Configuring_Management_VLANs_on_Cisco_Meraki_Access_Points; Enterprise Best Practices: Architecture and Security (AMI MR 26.x) |
| AP uplink port | Enterprise Best Practices: Architecture (PortFast trunk, BPDU guard, root guard; allow management and SSID VLANs) |
| Physical mounting | https://documentation.meraki.com/Wireless/Install_and_Get_Started/Installation_Guides/CW9166_Installation_Guide (security screw, Kensington lock point). Checked one model only |
| Drift: templates, change log, alerts, configurationChanges | Reused org-page sources (not re-fetched) |
| Syslog roles, TLS (MR 33.1+) | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Monitoring_and_Reporting/Syslog_Server_Overview_and_Configuration |
| Rogue / offline / config alerts, webhooks | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Monitoring_and_Reporting/Network_Alerts_and_Notifications |
| Connection health | Meraki Health Overview (search summary only; menu path Wireless > Monitor > Access points) |
| Test guest isolation; quarterly review; re-validate | Process controls, no vendor source needed |
| Post-patch firmware check | Reused org-page API sources |

## Other uncertainties

- The Oct 2026 MR fixed-release numbers come from current-threats-cisco.md; I didn't re-fetch the advisory.
- Air Marshal licensing: the MR License Guide (co-term/PDL) puts Air Marshal in MR Enterprise. The subscription page doesn't list it, so the bracket says "included in MR Enterprise" only.
- The old org page line "WPA3-Enterprise (802.1X, Cisco ISE) on corporate SSIDs" is now covered here; the Dashboard agent should drop it.
