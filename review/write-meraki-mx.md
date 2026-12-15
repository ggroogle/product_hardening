# Write log: products/cisco-meraki-mx.md (Meraki MX security and SD-WAN)

Date: 2026-12-15. Researched against live documentation.meraki.com, cisco.com and developer.cisco.com pages; build.py not run (as instructed). 54 controls (Discover 4, Prioritise 4, Patch 7, Harden 31, Validate 8).

## Scope decision

- **In:** MX appliances; vMX (AWS, Azure, GCP, Alibaba, ESXi); Z-series teleworker gateways (Z4 current; Z3 capped at MX 19.2, end of support 4 Sep 2029; Z1 support ended 27 Jul 2025). All run MX firmware, use AutoVPN and appear under Security & SD-WAN.
- **In: Cisco 8000 Series Secure Routers in Meraki Dashboard, two kinds:**
  - `-MX` models (C8110L-G2-MX, C8111/C8121 variants, C8355-G2-MX, C8455-G2-MX) run MX firmware ("MX OS") with "all features and capabilities" of current MX models. The MX controls apply. Sources: Ordering Guide; Product Firmware Version Restrictions.
  - IOS XE G2 models (C8130/C8140/C8151/C8161/C8231/C8235/C8355/C8455/C8475-G2) onboarded in cloud or device configuration on IOS XE 26.1.1+. Cloud configuration supports only L3/L7 firewall (from 26.2.1), AutoVPN, VRRP HA, syslog and event log. It has no IPS, content filtering or client VPN, and the doc says unlisted features "should be considered to be not supported". These routers are in scope because Live Protect (C8200, C8300, C8400, C8500 with 16 GB, IOS XE 26.2.2+, cloud configuration, Essentials in the Cisco Secure Router subscription, beta and early access) is confirmed on the Meraki Live Protect guide (fetched today). So Live Protect is Patch item 1, with MX, vMX, Z and `-MX` routers marked as not listed.
  - An organisation can run AutoVPN for MX or IOS XE Secure Routers, not both (Onboarding and Introduction pages). Not added as a control.
- **Licence tiers verified.** Co-termination has three tiers: Enterprise, Advanced Security and Secure SD-WAN Plus. IDS/IPS, AMP, content filtering, geo-IP, Umbrella DNS (separate licence) and Secure Malware Analytics (separate licence) need Advanced Security or SD-WAN Plus. Insight features (WAN, VoIP and Web App Health, Internet Outages), SD-Internet and Smart breakout need SD-WAN Plus. On subscription licensing, Essentials and Advantage both include the security features; Insight features are Advantage only. Restrictions: vMX gets no SD-WAN Plus or Advantage. Z4 Z-Enterprise lacks content filtering, AMP, Umbrella and geo; Secure Teleworker includes them. Client VPN, AutoVPN, HA and the stateful/L7 firewall are in all tiers.
- **Warning:** included. MX65 support ended 28 May 2026 and MX84 31 Oct 2026. Coming up: MX100 1 Feb 2027, MX64 26 Jul 2027, vMX100 22 Dec 2027. All five are capped at MX 18.1. MX64 and MX65 can't run Snort 3, and Snort 2.9.20 engine development stopped 21 Oct 2026 ("no longer be receiving patches for any newly disclosed vulnerabilities"; rule updates continue). MX67C and MX68CW go end of sale 27 Nov 2026 with support to 30 Nov 2031, so they're not in the warning.

## Evidence per control

URL keys:
- LIC = https://documentation.meraki.com/Platform_Management/Product_Information/Meraki_Licensing/Co-Termination_Licensing/Meraki_MX%2F%2FZ_Security_and_SD-WAN_Licensing
- SUB = https://documentation.meraki.com/General_Administration/Licensing/Meraki_MX_Subscription_Licensing
- EOL = https://documentation.meraki.com/Platform_Management/Product_Information/End-of-Life_Notices/Meraki_End-of-Life_(EOL)_Products_and_Dates
- FVR = https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Product_Firmware_Version_Restrictions
- LP = https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide
- FW = https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades
- BPF = https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/Best_Practices_for_Meraki_Firmware
- FAQ = https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Cisco_Meraki_Firmware_FAQ
- EFM = https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Cisco_Meraki_Firmware_EOL_Policy_FAQ
- TP = https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/Content_Filtering_and_Threat_Protection/Threat_Protection
- FWS = https://documentation.meraki.com/SASE_and_SD-WAN/MX/Design_and_Configure/Configuration_Guides/Firewall_and_Traffic_Shaping/MX_Firewall_Settings
- S2S = https://documentation.meraki.com/SASE_and_SD-WAN/MX/Design_and_Configure/Configuration_Guides/Site-to-site_VPN/Site-to-Site_VPN_Settings
- IPSEC = https://documentation.meraki.com/SASE_and_SD-WAN/MX/Design_and_Configure/Configuration_Guides/Site-to-site_VPN/IPsec_VPN_Configuration_Settings
- XEINTRO = https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/How-Tos/Introduction_to_IOS_XE_Based_Secure_Routers_Managed_by_Dashboard
- XEONB = https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/How-Tos/Onboarding_IOS_XE_Based_Secure_Routers_into_Dashboard

| Section | Control | Evidence |
|---|---|---|
| Warning | End-of-support MX; 18.1 cap; Snort 2.9.20 | EOL; FVR; https://documentation.meraki.com/SASE_and_SD-WAN/MX/Product_Information/Compatibility_and_Firmware/Overview_and_FAQ%3A_MX_Product_Platforms_Restricted_in_MX18.1 ; TP |
| Discover | Inventory (`productTypes` = `appliance`, `model`, `firmware`) | https://developer.cisco.com/meraki/api-v1/get-organization-devices/ |
| Discover | End of support; caps; Z1 | EOL; FVR |
| Discover | Licence tier per network | LIC; SUB |
| Discover | External scan; uplink statuses API (`publicIp`); ports | https://developer.cisco.com/meraki/api-v1/get-organization-appliance-uplink-statuses/ ; Client VPN Overview (UDP 500/4500 via the vMX Azure guide); vMX Azure guide (Secure Client default TCP 443); LSP Security & SD-WAN page (WAN uses HTTP 80) |
| Prioritise | Advisories; Software Checker for IOS XE | Cisco Security Vulnerability Policy (existing source); switches page pattern |
| Prioritise | Firmware status Warning/Critical; critical fixes only after EFM | FW; EFM |
| Prioritise | Security Advisories early access | LP ("released in early access", Organization > Early Access) |
| Prioritise | KEV same day | site standard wording |
| Patch 1 | Live Protect, Secure Routers | LP; https://www.cisco.com/site/us/en/about/trust-center/live-protect.html ("no reboot" also in add-ons-cisco.md) |
| Patch 2 | Central platform: Dashboard firmware upgrades; IOS XE routers through the API | FW; LIC ("Zero-touch firmware updates (including security patches)" in all tiers); XEINTRO ("For firmware version / management, please see the following API: …get-network-firmware-upgrades") |
| Patch 3 | Hours not weeks; HA order (spare about 15 min later) | FW (perform now); https://documentation.meraki.com/SASE_and_SD-WAN/MX/Design_and_Configure/Deployment_Guides/MX_Warm_Spare_-_High_Availability_Pair ; framework.md E8 table (internet-facing network devices 48 hours) |
| Patch | Recommended Release, Beta/GA pilot | BPF |
| Patch | Upgrade window; reboot takes the site down; no MX staged upgrades; concentrators; MX before switches; templates | FAQ (Network-wide > Configure > General > Firmware upgrades; MX first); BPF (reboot, no MX staging, concentrators, templates) |
| Patch | Rollback 14 days; automatic revert | FW; FAQ |
| Patch | Replace 18.1-capped appliances | FVR; MX18.1 FAQ |
| Harden / Dashboard access | 4 essentials | mirrored from cisco-meraki-switches.md (same wording family); IDS allow list visible only to full org admins: TP |
| Harden / Mgmt | WAN appliance services: Web, SNMP None | FWS ("ICMP Ping, Web (local status & configuration), and SNMP"; remote IPs None/Any/CIDR) |
| Harden / Mgmt | LSP password, MX 19 defaults; VPN reachability | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Troubleshooting_and_Support/Troubleshooting/Configuring_the_Local_Status_Page ; https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Troubleshooting_and_Support/Troubleshooting/Cisco_Meraki_Local_Status_Page_Security_and_SD-WAN |
| Harden / Mgmt | IOS XE Secure Routers in cloud configuration | XEONB (cloud mode disables console and local CLI/SSH; device mode needs privilege 15 and AAA); XEINTRO (feature list); https://www.cisco.com/c/en/us/td/docs/routers/secure-routers/cloud-mgmt/firewall.html ("not IPS or IDS"); LP |
| Harden / Threat | IPS Prevention, Balanced/Security, scope, vMX | TP; vMX Comparison Datasheet (MX 19.1+, 4+ vCPU); LIC (vMX-M/L) |
| Harden / Threat | AMP; traffic analysis; HTTP only; not with HTTPS inspection 26.2.1 | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/Content_Filtering_and_Threat_Protection/Advanced_Malware_Protection_(AMP) ; HTTPS Inspection page |
| Harden / Threat | Secure Malware Analytics | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/Content_Filtering_and_Threat_Protection/Threat_Grid_Integration ; LIC (separate licence) |
| Harden / Threat | Content filtering; SNI domains only; QUIC | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/Content_Filtering_and_Threat_Protection/Content_Filtering |
| Harden / Threat | Secure Access / Umbrella DNS; 19.2+; DoH/DoT; Umbrella end of sale | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Manually_Integrating_Cisco_Umbrella_and_Secure_Access_with_Meraki_Networks ; https://www.cisco.com/c/en/us/products/collateral/security/security-cloud/umbrella-sig-dns-eol.html (End-of-Sale 31 Jan 2027) |
| Harden / Threat | HTTPS inspection | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/Content_Filtering_and_Threat_Protection/HTTPS_Inspection |
| Harden / Firewall | Inter-VLAN L3 rules; defaults | FWS; https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/General_MX_Best_Practices |
| Harden / Firewall | Inbound deny; port forward and 1:1 remote IPs; cellular failover deny on MX 26+ | FWS; General MX Best Practices ("advises against Any") |
| Harden / Firewall | Geo-IP | FWS ("physical MX appliances with an Advanced Security license"; IPv4 only); LIC; SUB |
| Harden / Firewall | Spoofing protection Block | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Design_and_Configure/Configuration_Guides/Firewall_and_Traffic_Shaping/IP_Source_Address_Spoofing_Protection ; General MX Best Practices |
| Harden / Firewall | Group policies per VLAN / Filter-Id | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Creating_and_Applying_Group_Policies ; AnyConnect on the MX (Filter-ID) |
| Harden / Firewall | vMX NSG ports | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Install_and_Get_Started/Installation_Guides/vMX_Setup_Guide_for_Microsoft_Azure |
| Harden / VPN | Hub/spoke roles; exit hub inspection gap | S2S (quote: "The Exit hub will not apply content filtering, Intrusion Prevention System (IPS) blocking, or malware scanning … IDS scanning will be performed") |
| Harden / VPN | Site-to-site outbound firewall | S2S |
| Harden / VPN | Non-Meraki IKEv2 crypto; DH 15/21 on 19.2+; tags | IPSEC |
| Harden / VPN | Secure Client SAML+MFA, cert auth, server cert, session timeout; licence | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Design_and_Configure/Configuration_Guides/Client_VPN/AnyConnect_Authentication_Methods ; https://documentation.meraki.com/SASE_and_SD-WAN/MX/Design_and_Configure/Configuration_Guides/Client_VPN/AnyConnect_on_the_MX_Appliance ; https://documentation.meraki.com/SASE_and_SD-WAN/MX/Design_and_Configure/Configuration_Guides/Client_VPN/AnyConnect_Licensing_on_the_MX_Appliance ("only Secure Client Premier … feature supported on the MX is SAML") |
| Harden / VPN | Retire L2TP; PSK + PAP; 3DES/DH2 removal; IKEv2 client RADIUS only | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Design_and_Configure/Configuration_Guides/Client_VPN/Client_VPN_Overview |
| Harden / VPN | Secure Access over AutoVPN (19+); Secure Connect migration | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Integrations/SASE/Getting_Started/Cisco_SASE%3A_Onboarding%2F%2FOffboarding_Cisco_SASE_with_Meraki_SD-WAN ; https://documentation.meraki.com/SASE_and_SD-WAN/MX/Integrations/SASE/Solution_Overview/Meraki_IPSec_to_AutoVPN_Secure_Access_Manual_Migration_Guide ; https://documentation.meraki.com/SASE_and_SD-WAN/MX/Integrations/SASE/Solution_Overview/Secure_Connect_to_Secure_Access_Manual_Migration_Guide |
| Harden / HA | Warm spare; vMX no HA | Warm Spare guide; vMX Comparison Datasheet |
| Harden / HA | Two uplinks, health checks, 5-minute soft failover; Insight licence | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Design_and_Configure/Configuration_Guides/Firewall_and_Traffic_Shaping/Connection_Monitoring_for_WAN_Failover ; LIC; SUB |
| Harden / Drift | Change log, alerts, templates | pattern from cisco-meraki.md and cisco-meraki-switches.md (Organization Change Log; Network Alerts) |
| Harden / Drift | configurationChanges API | https://developer.cisco.com/meraki/api-v1/get-organization-configuration-changes/ |
| Harden / Drift | Re-baseline; exceptions (IDS allow list shared org-wide) | TP |
| Validate | Re-validate posture | site standard |
| Validate | Syslog roles; TLS on MX 26.1+ (not Z); XDR | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Monitoring_and_Reporting/Syslog_Server_Overview_and_Configuration ; https://documentation.meraki.com/SASE_and_SD-WAN/MX/Integrations/XDR ; LIC (XDR separate licence) |
| Validate | Security center | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/Monitoring_and_Reporting/Security_Center ; TP (Security & SD-WAN > Monitor > Security center) |
| Validate | Alerts (exact names) | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Monitoring_and_Reporting/Network_Alerts_and_Notifications |
| Validate | Shield hits | LP |
| Validate | Fixed release; firmware drift alert | devices API; FW |
| Validate | Quarterly review | editorial |

## Uncertain or editorial

1. **Firmware management for IOS XE Secure Routers in Dashboard.** The doc lists "Firmware Upgrade" but points only to the firmware upgrades API. It's unclear whether Organization > Firmware upgrades bulk scheduling covers these routers. The page says "Meraki documents firmware management through the firmware upgrades API".
2. **Live Protect models.** The LP guide names C8200, C8300, C8400 and C8500. The onboarding page lists G2 part numbers (C8231-G2, C8355-G2, C8455-G2 and others). I used the LP guide's family names. Neither page says Live Protect covers the `-MX` (MX OS) models, so the page says they aren't listed.
3. **Live Protect "no reboot".** This comes from the Trust Center and add-ons-cisco.md, not the Meraki guide.
4. **Retire L2TP/IPsec client VPN.** This is our recommendation. Meraki doesn't say to retire it. The facts behind it are documented: shared secret plus PAP, no MFA documented, 3DES and DH 2 being removed. MFA via RADIUS with an MFA proxy is also possible on L2TP, so the wording says "no documented MFA" rather than "no MFA".
5. **Non-Meraki IKEv2 crypto.** "No 3DES, MD5 or DH 1, 2 or 5" is our hardening choice. Meraki has deprecated only DES and 3DES in phase 2, starting with MX 19 on vMX. MD5, DH 1, DH 2 and DH 5 remain selectable. DH 19 and 20 aren't offered for site-to-site.
6. **Secure Connect.** No dated end of sale found. Cisco offers an "upgrade from Secure Connect to Secure Access", and a Jan 2027 Cisco webinar mentions "plans for Secure Connect's end-of-life", so the page says only "plan the migration". Re-check before publishing.
7. **Umbrella DNS end of sale (31 Jan 2027).** The announcement covers Umbrella DNS and SIG products generally; it doesn't mention Meraki. The MX integration itself continues with Secure Access DNS.
8. **Secure Malware Analytics.** No end-of-life found for the MX integration. Only the on-prem M5 and M6 appliances have notices. It is still documented, so it's kept.
9. **AMP with HTTPS inspection.** The HTTPS Inspection page says "AMP is not supported in the initial release of TLS Decryption (firmware version 26.2.1)". The AMP page implies TLS needs HTTPS inspection, so AMP effectively covers HTTP downloads only. Worded as "Blocks malicious HTTP downloads; not supported with HTTPS inspection in MX 26.2.1".
10. **Security center path.** The Threat Protection page gives Security & SD-WAN > Monitor > Security center. The Security Center page also mentions an Organization-level view. Both are used.
11. **Prevention mode.** Meraki doesn't explicitly recommend Prevention. Its best practice says to enable IDS/IPS and let it act on threats, and to tune in Detection first. "Prevention after tuning" is our wording.
12. **Content filtering path.** The doc says "Security & SD-WAN > Content filtering"; other pages use "Configure". Kept as documented.
13. **Exit hub caveat.** Quoted from Site-to-Site VPN Settings. Its exact applicability (traffic arriving over VPN at the hub) is as documented; customers should confirm the behaviour in their own topology.
14. **Old org-page line.** cisco-meraki.md still had "MX: turn on intrusion prevention and malware protection" at the start of this task. It's replaced here by the two Threat protection items, but that file is owned by another agent and wasn't edited.
15. Not run: build.py (per instructions). Link titles were checked against topics/*.md front matter.
