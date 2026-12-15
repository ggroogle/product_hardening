# Verify: Dashboard (Meraki & Catalyst) and Meraki MX security and SD-WAN

Date: 2026-12-15. Files: `guide/content/products/cisco-meraki.md`, `guide/content/products/cisco-meraki-mx.md`. Checked against live documentation.meraki.com and cisco.com. build.py not run.

## Result

- Dashboard page: 9 fixes (3 facts, 3 duplicates removed, 2 wording, 1 sources).
- MX page: 15 fixes (10 facts, 3 recommendation wording, 2 wording).
- Structure, patch order and the ISM sentence: correct on both pages; no CVE numbers; sources last.

## Confirmed (no change)

| Claim | Evidence |
|---|---|
| Live Protect on Secure Routers C8200, C8300, C8400, C8500, 16 GB, IOS XE 26.2.2, Cloud Config only, Essentials in Secure Router subscription, beta, early access (Organization > Early Access); Security > Security Advisories > Live Protect Shields; ••• > Deploy available; Monitoring/Enforcing, Promote to Enforcing; hits up to 15 min; "without requiring ... reboots". MX, vMX, Z and MX OS not mentioned. | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide |
| IOS XE routers: Dashboard lists "Firmware Upgrade" but points to the firmware upgrades API; onboarding needs 26.1.1+ installed manually; no Dashboard UI upgrade documented. Page wording ("Meraki documents firmware management through the firmware upgrades API") is accurate. Cloud mode disables console and local CLI/SSH; device mode needs privilege 15 and AAA. | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/How-Tos/Introduction_to_IOS_XE_Based_Secure_Routers_Managed_by_Dashboard ; https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/How-Tos/Onboarding_IOS_XE_Based_Secure_Routers_into_Dashboard |
| IKEv2 site-to-site MX 15.12+; DH 15/21 need 19.2+; menu path; tags | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Design_and_Configure/Configuration_Guides/Site-to-site_VPN/IPsec_VPN_Configuration_Settings |
| Client VPN: L2TP and IKEv2 (26.1+, RADIUS only as of 26.1.2); 3DES/DH 2 phase-out, no dates; no MFA mentioned | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Design_and_Configure/Configuration_Guides/Client_VPN/Client_VPN_Overview |
| Secure Client on MX: path, SAML, cert auth (certificate-only beta), auto-enrolled cert, session timeout; licence Advantage/Premier/VPN Only, SAML is the only Premier feature | AnyConnect on the MX Appliance; AnyConnect Licensing on the MX Appliance; AnyConnect Authentication Methods (documentation.meraki.com) |
| Syslog doesn't carry configuration changes (comparison table marks config changes for API/webhooks and SNMP, not syslog) | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Monitoring_and_Reporting/Meraki_Device_Reporting_-_Syslog%2C_SNMP%2C_and_API |
| Secure Connect: no EoS/EoL dates; can't connect to both; downtime needed; Secure Access over AutoVPN needs MX 19+ | Secure Connect to Secure Access Manual Migration Guide; Meraki IPSec to AutoVPN Secure Access Manual Migration Guide |
| EOL dates (MX65 28 May 2026, MX84 31 Oct 2026, MX100 1 Feb 2027, MX64 26 Jul 2027, vMX100 22 Dec 2027, Z1 27 Jul 2025, Z3 4 Sep 2029); 18.1 and 19.2 caps | https://documentation.meraki.com/Platform_Management/Product_Information/End-of-Life_Notices/Meraki_End-of-Life_(EOL)_Products_and_Dates ; Product Firmware Version Restrictions |
| Snort 3 not on MX64/65; Snort 2.9.20 stopped 21 Oct 2026; Balanced default; intra-VLAN not inspected; allow list full org admins only, org-wide | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/Content_Filtering_and_Threat_Protection/Threat_Protection |
| Licence tiers (Enterprise / Advanced Security / Secure SD-WAN Plus; Essentials/Advantage; vMX no SD-WAN Plus or Advantage; Z4 tiers) | Meraki MX/Z Security and SD-WAN Licensing; Meraki MX Subscription Licensing |
| Org settings, SAML, admins and roles, API (two keys, no expiry, getOrganizations exempt, 100,000-row CSV), change log retention, licence grace period, inventory EoS column, firmware statuses, release process, rollback, warm spare, failover, firewall, spoofing, HTTPS inspection, AMP, Secure Malware Analytics, webhooks, alerts, TLS syslog | Pages listed in each file's sources block |

## Changes: Dashboard (cisco-meraki.md)

| # | Before | After | Evidence |
|---|---|---|---|
| 1 | "licensing alerts reach full organisation admins only, not SAML or network admins" | "Organization > Configure > Settings, Manage alerts: choose who receives licensing alerts; SAML admins receive no Meraki email." (Only applies when the "Licensing" option is chosen; other options send to named admins or all network admins.) | Organization Settings (Manage alerts) |
| 2 | "The API is on by default ..., with no setting to turn it off." | "...enabled by default in every organisation, and Meraki documents no setting to turn it off." (doc is silent, not explicit) | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Meraki_Dashboard_API |
| 3 | No identity-migration caveat | Local admins line adds: "If MFA, SAML or these settings are missing, your account is in Meraki's identity system upgrade: contact Meraki Support to apply them." Source added. | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Managing_Dashboard_Access/Temporary_changes_to_account_management_and_security_settings_affecting_select_users |
| 4 | "Disable local status pages or set a strong password." | Removed: per-device; the MX, switches and wireless pages each carry it. | Page split |
| 5 | "Review IDS/IPS and malware events across every network ... Organization > Security Center" | Removed: MX-only events; the org path merged into the MX page's Security center line. | Security Center page (MX docs only) |
| 6 | "Alert on offline devices in every network. Rogue AP alerts: ..." | Removed: each device page carries its own offline and rogue AP alerts. | Page split |
| 7 | "Alert on new admins and SAML or login setting changes." (no how) | Adds: "In your SIEM, alert on `configurationChanges` API results for the Administrators and Settings pages." | Get Organization Configuration Changes (`page` field) |
| 8 | "validate the latest recommended stable release" | "validate the Recommended Release (the default for scheduled upgrades)". Meraki has no "stable" stage. | https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Meraki_Firmware_Release_Process |
| 9 | Sources included Switching staged upgrades and Security Center | Both removed (no longer cited); Temporary changes page added. | — |

## Changes: MX (cisco-meraki-mx.md)

| # | Before | After | Evidence |
|---|---|---|---|
| 1 | Warning: "...capped at MX 18.1, and MX64 and MX65 can't run Snort 3, and the Snort 2.9.20 engine stopped receiving fixes" | Split into sentences: "Snort 2.9.20 development stopped on 21 Oct 2026, so its engine gets no fixes for newly disclosed vulnerabilities." | Threat Protection |
| 2 | Live Protect: "...`-MX` Secure Routers aren't listed" | "...aren't on the supported list" | Live Protect Configuration Guide |
| 3 | "fixes reach them only as patches to the old release" | "until end of support they get only critical security fixes, as patches to MX 18.1" | https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Cisco_Meraki_Firmware_EOL_Policy_FAQ |
| 4 | "Organization > API & Webhooks" | "Organization > Configure > API & Webhooks" | Cisco Meraki Dashboard API |
| 5 | "If the management IP sits in a VPN subnet, AutoVPN peers can still reach the page" | Scoped to "Passthrough or concentrator mode: ... advertised VPN subnet ... even when it's off" | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Troubleshooting_and_Support/Troubleshooting/Cisco_Meraki_Local_Status_Page_Security_and_SD-WAN |
| 6 | "Cloud configuration supports L3/L7 firewall, AutoVPN and VRRP HA, but not IPS, content filtering or client VPN." (docs don't split features by mode or state "not") | "Dashboard supports Layer 3 and 7 firewall (IOS XE 26.2.1+), AutoVPN and VRRP high availability; intrusion prevention, content filtering and client VPN aren't listed, and Meraki says to treat unlisted features as unsupported." | Introduction to IOS XE Based Secure Routers; https://www.cisco.com/c/en/us/td/docs/routers/secure-routers/cloud-mgmt/firewall.html |
| 7 | IPS "vMX: MX 19.1+ and 4 or more vCPUs" | "vMX: vMX-M or vMX-L with 4+ vCPUs, MX 19.1+" | Licensing page (vMX-M/L, 4 cores); vMX Comparison Datasheet |
| 8 | "QUIC isn't filtered: block UDP 443" | "block UDP 80 and 443 with a Layer 3 rule" | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/Content_Filtering_and_Threat_Protection/Content_Filtering |
| 9 | "Umbrella DNS is end of sale 31 Jan 2027" | "Umbrella DNS (Security EA 2.0) is end of sale 31 Jan 2027, replaced by Secure Access DNS" (notice covers EA 2.0 SKUs) | https://www.cisco.com/c/en/us/products/collateral/security/security-cloud/umbrella-sig-dns-eol.html |
| 10 | IKEv2 peers: "no 3DES, MD5 or DH 1, 2 or 5" (unexplained; Meraki recommends the default policy) | "avoid 3DES, MD5 and DH 1, 2 and 5 even though Dashboard still offers them, because they're weak (Meraki has begun deprecating 3DES)"; "matched exactly on both sides" | IPsec VPN Configuration Settings |
| 11 | Secure Client: "or RADIUS with an MFA proxy" | "or RADIUS or Active Directory with MFA" | AnyConnect Authentication Methods |
| 12 | "Retire L2TP/IPsec client VPN. ... Meraki is removing 3DES and DH group 2." | "Move client VPN users off L2TP/IPsec to Cisco Secure Client. A hardening recommendation, not a Meraki requirement: L2TP uses one pre-shared key for every user plus PAP credentials, and Meraki documents no MFA for it; Meraki plans to phase out 3DES and DH group 2 on all platforms. IKEv2 client VPN (MX 26.1+) supports only RADIUS authentication so far." | Client VPN Overview |
| 13 | "Organization > Integrations > Cisco Secure Access; ... plan the migration" | "Organization > Configure > Integrations > Cisco Secure Access; ... plan the migration Cisco offers to Secure Access (... can't connect to both at once ...)". No EoL date stated: none published (a Cisco webinar mentions "plans for Secure Connect's End-of-Life", no dates). | Cisco SASE onboarding page; Secure Connect migration guide; https://www.cisco.com/c/en/us/customer-success/event/202611/cisco-secure-access-introduction-to-sase-integration-with-meraki-auto-vpn.html |
| 14 | "Security & SD-WAN > Monitor > Security center (or Organization for every network)" | "Organization > Security Center for every network, or Security & SD-WAN > Monitor > Security center per network (Advanced Security, Secure SD-WAN Plus or subscription)" | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/Monitoring_and_Reporting/Security_Center ; Threat Protection |
| 15 | Alerts: "A VPN connection comes up or goes down (AutoVPN only)" | "(AutoVPN only)" removed: not in the alerts doc | Network Alerts and Notifications |

## Writer-log flags resolved

- MX log 1 (IOS XE firmware): wording kept; confirmed.
- MX log 2–3 (Live Protect models, no reboot): confirmed on the Meraki guide ("without requiring ... reboots").
- MX log 4–5 (L2TP, IKEv2 crypto): reworded as recommendations with reasons (#10, #12).
- MX log 6 (Secure Connect): no dated EoL; kept "plan the migration" (#13).
- MX log 7 (Umbrella EoS): scoped to EA 2.0 SKUs (#9).
- MX log 10 (Security center path): both paths given (#14).
- MX log 14 / Dashboard log "per-device lines": the old MX IPS line is gone from the Dashboard page; the remaining per-device lines were removed (#4–#6).
- Dashboard log "identity migration": added as a caveat (#3).

## Not changed, for the coordinator

- Per-device Discover, Prioritise, Patch and Validate lines (inventory, end of support, advisories, KEV, firmware status, rollback, drift) appear on both pages but are scoped to each page, as on the switches and wireless pages. Only true duplicates were removed.
- `topics/harden-segmentation.md` and `topics/harden-baselines.md` still link to "Meraki organisations" (Dashboard writer's note); not edited here.
