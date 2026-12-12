# Network section findings

Scope: slides 4, 5, 7, 8, 9, 10. Checked 2026-12-12 against live sources.

## Findings

### [slide 7] 2960-X (and 3850 fiber) are not past end of support
**Severity:** error
**Deck says:** "Replace 2960-X, 3650 and 3850 past end of support"
**Finding:** Last dates of support:
- 2960-X: **31 Oct 2027**, so it is still supported.
- 3650: 31 Oct 2026 (past end of support).
- 3850 copper/PoE: 31 Oct 2025 (past end of support).
- 3850 fiber/XS: **30 Apr 2027**, so still supported.

Separately, the August 2026 hardening advisory says Cisco "will not release a hardened version of 16.12" for 3650/3850.
**Suggested fix:** "Replace 3650 and 3850 now (past end of support or no hardened release); plan 2960-X and 3850 fiber replacement before support ends in 2027."
**Evidence:** https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-2960-x-series-switches/eos-eol-notice-c51-744432.html ; https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-3650-series-switches/eos-eol-notice-c51-744426.html ; https://cisco.com/c/en/us/products/collateral/switches/catalyst-3850-series-switches/eos-eol-notice-c51-743072.html ; https://cisco.com/c/en/us/products/collateral/switches/catalyst-3850-series-switches/eos-eol-notice-c51-2438804.html ; https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-iosxe-V8NMuMZJ

### [slide 7] 2960-X runs classic IOS, not IOS XE
**Severity:** inconsistency
**Finding:** IOS XE release guidance, install mode and the IOS XE hardening advisory don't apply to the 2960-X (IOS 15.x).
**Suggested fix:** "Run the recommended IOS or IOS XE release on every switch". Limit install mode to "Catalyst 9000 (IOS XE)".

### [slides 4, 5, 7] Live Protect doesn't cover most Catalyst switches; 9800 support disputed
**Severity:** error
**Finding:** On switches, only C9350/C9550/C9610 Smart Switches are supported, with IOS XE 26.2.1+ and Network Essentials. Most standalone fleets (9200/9300/9400/9500, 2960-X, 3650, 3850) can't take shields. The two agents disagree on 9800 support:
- This agent found no Cisco source listing 9800 WLCs.
- The products agent cites the 9800 IOS XE 26.2.1 release notes, which list "Cisco Live Protect Vulnerability Shields" (https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/26-2/release-notes/rn-26-2-x-9800.html).

**Suggested fix:**
- Slide 5: "Shields Cisco Smart Switches (C9350/C9550/C9610) and Catalyst 9800 controllers on IOS XE 26.2.1+ without a reboot". Confirm 9800 against the release notes before publishing.
- Slides 4 and 7: "On Smart Switches, apply Live Protect shields until patched."

**Evidence:** https://www.ciscolive.com/c/dam/r/ciscolive/global-event/docs/2026/pdf/BRKENS-2615.pdf ; https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide

### [slides 4, 9] Dashboard Live Protect needs Cloud Config and is early access
**Severity:** inconsistency
**Finding:** The location is correct (Security > Security Advisories > Live Protect Shields). It only works for C9350/C9550 in Cloud Config mode, and it is early access (opt in under Organization > Early Access).
**Suggested fix:** "For Smart Switches in Cloud Config, opt in to early access and deploy Live Protect shields from Security Advisories."

### [slides 4, 8] Catalyst Center Live Protect: menu path not confirmed
**Severity:** unverifiable
**Finding:** Catalyst Center 3.3.1 supports Live Protect for "supported devices", but no official doc names the menu.
**Suggested fix:** "On Catalyst Center 3.3.1+, deploy Live Protect shields to supported devices."
**Evidence:** https://www.cisco.com/c/en/us/products/collateral/networking/catalyst-center-3-3-1-ds.html

### [slide 9] "Dashboard won't" patch device-configured switches is out of date
**Severity:** outdated
**Finding:** Cloud Monitoring for Catalyst reached end of service on **31 Mar 2026**. Dashboard can now schedule IOS XE upgrades for device-config C9000 switches, with limits:
- the switch must be in install mode
- at most 50 switches per upgrade
- no ISSU/xFSU or automatic rollback

The current line also contradicts slide 4.
**Suggested fix:** "Schedule IOS XE upgrades in Dashboard for device-config switches (install mode required), or patch on the CLI."
**Evidence:** https://documentation.meraki.com/Switching/Cloud_Management_with_IOS_XE/Operate_and_Maintain/Schedule_and_Monitor_IOS_XE_Firmware_Upgrades_for_Device_Config_Mode_Switches ; https://documentation.meraki.com/Cloud_Monitoring_for_Catalyst/End-of-Service_for_cloud_monitoring_and_onboarding_application

### [slides 4, 9] "Monitored switches" refers to a retired mode
**Severity:** outdated
**Finding:** The current modes are Cloud configuration and Device configuration. Device-config switches keep local CLI configuration and must still be hardened locally.
**Suggested fix:** Replace "monitored" with "device-configured". Add "Move any switch still on legacy Cloud Monitoring to device or cloud configuration."

### [slides 2, 4, 9] "Catalyst Dashboard" is not a Cisco product name
**Severity:** wording
**Suggested fix:** "Catalyst switches in Meraki Dashboard". Slide 9 heading: "Secure Every Cloud-Managed Catalyst Switch".
**Evidence:** https://documentation.meraki.com/Switching/Cloud_Management_with_IOS_XE

### [slide 9] "Meraki tunnel flaw" line: correct but incomplete
**Severity:** wording
**Finding:** The advisory is real: CVE-2026-20115, published 25 Mar 2026, CVSS 6.1, no workarounds. An attacker on the network path can read configuration sent over the insecure tunnel. It also affects **MS390 and CW9800H1**.
**Suggested fix:** "Patch CVE-2026-20115 on Dashboard-connected 9200, 9300, MS390 and CW9800H1 (check with `show meraki connect brief`)."
**Evidence:** https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-iosxe_infodis-6J847uEB

### [slide 7] Patch line has no minimum release for the August 2026 advisory
**Severity:** gap
**Finding:** "Cisco IOS XE Software Security Hardening Release: August 2026" is Critical (CVSS 9.8), covers CVE-2026-20267 to 20273, and has no workarounds. First fixed releases are 17.9.10, 17.12.8, 17.15.6, 17.18.4/4a and 26.1.2; 17.8 and earlier must migrate.
**Suggested fix:** "Upgrade every IOS XE switch to at least the fixed release in the August 2026 hardening advisory (17.9.10 / 17.12.8 / 17.15.6 / 17.18.4 / 26.1.2)."
**Evidence:** https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-iosxe-V8NMuMZJ

### [slides 4, 7] "Disable HTTP" should cover the HTTPS web UI too
**Severity:** gap
**Finding:** Cisco says `no ip http server` **and** `no ip http secure-server`; the web UI was the attack vector in CVE-2023-20198. Where ISE redirects need the HTTP server, set `ip http active-session-modules none` / `ip http secure-active-session-modules none` and add an access-class ACL.
**Suggested fix:** "Disable the HTTP and HTTPS web UI, Telnet and Smart Install (no vstack). Where ISE needs HTTP redirects, turn off the web UI modules and restrict access with an ACL."
**Evidence:** https://sec.cloudapps.cisco.com/security/center/resources/IOS_XE_hardening ; https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-iosxe-webui-privesc-j22SaA4z.html

### [slide 4] Login IP ranges do not apply to SAML admins
**Severity:** inconsistency
**Finding:** Meraki security settings (except idle timeout) don't apply to SAML admins.
**Suggested fix:** "Enforce SAML SSO with MFA; restrict local admins and API access to login IP ranges."
**Evidence:** https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Menu/Organization_Settings

### [slide 10] Meraki has no per-key IP restriction for API keys
**Severity:** wording
**Finding:** The IP restriction is org-wide ("Limit Dashboard API access to these IP ranges"), and OAuth 2.0 integrations bypass it.
**Suggested fix:** "Limit Dashboard API access to known IP ranges (org setting); note that OAuth integrations bypass this."

### [slide 10] No documented way to disable the Dashboard API
**Severity:** unverifiable
**Finding:** "The dashboard API is enabled by default on all organizations". Current docs describe no way to turn it off.
**Suggested fix:** "Where the API is not used, issue no keys, revoke any that exist, and limit API access to known IP ranges."
**Evidence:** https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/How_to_Use_the_Cisco_Meraki_Dashboard_API

### [slide 10] MX IPS and malware protection need a licence tier
**Severity:** gap
**Finding:** Threat Protection needs the Advanced Security or Secure SD-WAN Plus licence.
**Suggested fix:** Add "(Advanced Security or Secure SD-WAN Plus licence required)".
**Evidence:** https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/Content_Filtering_and_Threat_Protection/Threat_Protection

### [slide 9] DHCP guard and DAI are not per-port settings
**Severity:** wording
**Finding:** DHCP Guard and DAI are set network-wide on the "DHCP servers & ARP" page; DAI needs trusted uplinks. Only STP guard (BPDU guard) is per port.
**Suggested fix:** "Block rogue DHCP servers and enable DAI (trust uplinks); set STP guard to BPDU guard on access ports."

### [slide 9] Moving to Cloud Config is hard to reverse
**Severity:** wording
**Finding:** Conversion removes local CLI configuration, and reverting needs Meraki Support. Cloud Config is required for Live Protect in Dashboard.
**Suggested fix:** "Move device-configured switches to Cloud Config where the feature set fits (it is required for Live Protect); reverting needs Meraki Support."

### [slide 10] Wireless line implies WPA3-Personal is enough for corporate SSIDs
**Severity:** wording
**Suggested fix:** "Use WPA3-Enterprise (802.1X with ISE) on corporate SSIDs."

### [slides 7, 8, 10] Omissions a hardening reviewer would flag
**Severity:** gap
**Finding:**
1. Slide 7: no step to run Cisco's IOS XE integrity assurance and compromise checks.
2. Slide 8: two items from Cisco's own guide are missing: "Enable Catalyst Center disaster recovery" and "Upgrade legacy devices" (old devices force weak ciphers).
3. Slide 10: the local status page should be "disable, or lock with a strong password". Networks created after 1 Aug 2025 require a password.

**Evidence:** https://www.cisco.com/c/en/us/about/security-center/ios-xe-integrity-assurance.html ; https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/dna-center/hardening_guide/b_cisco_catalyst_center_security_best_practices_guide.html

## Verified claims
- **Advisory cisco-sa-iosxe_infodis-6J847uEB:** exists, and is a Meraki tunnel information disclosure on 9200/9300.
- **August 2026 IOS XE hardening advisory:** exists (5 Aug 2026, Critical).
- **3650 and 3850 copper:** past end of support.
- **Install mode:** recommended. Bundle mode is discontinued after IOS XE 27.01, and Dashboard upgrades require install mode.
- **IOS XE hardening guide:** recommends type 9 (scrypt) secrets, `no vstack`, SSHv2, SNMPv3, authenticated NTP and `show software authenticity`.
- **Default CoPP:** Catalyst 9000 has system-cpp-policy attached by default.
- **Catalyst Center appliance controls:** all appear in Cisco's Security Best Practices Guide:
  - private network behind a firewall
  - separate management and enterprise interfaces
  - internal CA certificate
  - outbound HTTPS proxy
  - "If possible, disable SFTP Compatibility Mode"
  - security advisories
  - audit logs to syslog
- **Catalyst Center admin auth:** ISE external authentication over TACACS+/RADIUS with role mapping (SUPER-ADMIN-ROLE).
- **SWIM:** the correct term. Catalyst Center 3.3.1 supports Live Protect.
- **Meraki org settings:** forced 2FA, lockout, idle timeout, password expiry, login IP ranges and SAML SSO all exist.
- **Two full org admins:** "At least two organization admins with full permissions" on a domain you control.
- **Meraki API key guidance:**
  - use service accounts, not personal accounts
  - store keys in a secrets manager
  - request minimum OAuth scopes
  - keys never expire and each admin can hold at most two, so rotation is manual
- **Local status page password:** exists under Network-wide > General.
- **MS feature names:** DHCP Guard, DAI and STP guard all exist on MS.
- **Flow export:** MX NetFlow and MS/Catalyst IPFIX/ETA export to Secure Network Analytics.

## Source URLs
| Deck source title | Official URL |
|---|---|
| Cisco IOS XE Software Hardening Guide | https://sec.cloudapps.cisco.com/security/center/resources/IOS_XE_hardening |
| Cisco IOS XE Software Security Hardening Release: August 2026 | https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-iosxe-V8NMuMZJ |
| Cisco Catalyst Center Security Best Practices Guide | https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/dna-center/hardening_guide/b_cisco_catalyst_center_security_best_practices_guide.html |
| Cisco Catalyst Center Administrator Guide (3.3.x) | https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/admin-guide/cisco-catalyst-center-admin-guide-3-3-x.html |
| Meraki Organization Settings | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Menu/Organization_Settings |
| Cisco Live Protect Configuration Guide (Meraki) | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide |
| cisco-sa-iosxe_infodis-6J847uEB | https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-iosxe_infodis-6J847uEB |
| Managing Dashboard Administrators and Permissions | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Managing_Dashboard_Access/Managing_Dashboard_Administrators_and_Permissions |
| Cisco Meraki Large Scale Design Best Practice | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/Cisco_Meraki_Large_Scale_Design_Best_Practice |
| (add) Schedule IOS XE Upgrades for Device Config Mode Switches | https://documentation.meraki.com/Switching/Cloud_Management_with_IOS_XE/Operate_and_Maintain/Schedule_and_Monitor_IOS_XE_Firmware_Upgrades_for_Device_Config_Mode_Switches |
| (add) Cloud Monitoring for Catalyst end of service | https://documentation.meraki.com/Cloud_Monitoring_for_Catalyst/End-of-Service_for_cloud_monitoring_and_onboarding_application |
| (add) Cisco IOS XE Integrity Assurance | https://www.cisco.com/c/en/us/about/security-center/ios-xe-integrity-assurance.html |
