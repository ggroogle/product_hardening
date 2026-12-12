---
title: "Current threats: Cisco"
short: Cisco threats
order: 1
eyebrow: As at 12 December 2026
description: The Cisco vulnerabilities being exploited now, the critical advisories to act on, and the minimum releases that fix them.
---

The checklists in this guide tell you to "upgrade to the fixed release in the latest Cisco advisory". This page is where those releases are listed. It covers vulnerabilities that are being actively exploited (listed in the CISA [Known Exploited Vulnerabilities catalogue](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)), Critical-rated hardening releases, and hardware that has reached end of support.

::: note
**This page is dated.** It reflects advisories published up to 12 December 2026 and is reviewed each quarter. Always confirm fixed releases in the linked Cisco advisory and with the [Cisco Software Checker](https://sec.cloudapps.cisco.com/security/center/softwarechecker.x) before you upgrade. To hear about new advisories as they are published, subscribe to [Cisco Security Advisories](https://sec.cloudapps.cisco.com/security/center/publicationListing.x). Cisco has announced a bundled publication of advisories on 16 December 2026 ([advance notification](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-notice-j8koP0jH)), so check it once it's out.
:::

Other Cisco products in the KEV catalogue that this guide doesn't cover include Catalyst SD-WAN Controller and Manager (nine entries added in 2026), BroadWorks (CVE-2026-20320, added 10 November 2026), Smart Licensing Utility, Small Business RV routers and IOS 12.4 (CVE-2008-4128). If you run any of them, check the [KEV catalogue](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) for the fixes.

## Networking {#networking}

### Cisco IOS XE Software Security Hardening Release: August 2026

- **Rating:** Critical (CVSS 9.8). Covers CVE-2026-20267 to CVE-2026-20273. There are no workarounds.
- **Fixed in:** 17.9.10, 17.12.8, 17.15.6, 17.18.4 (or 17.18.4a) and 26.1.2. Switches on 17.8 or earlier must migrate to a fixed train.
- **No fix for 3650 and 3850:** Catalyst 3650 and 3850 switches on 16.12 are affected, and Cisco will not release a hardened 16.12. Replace them.
- **Advisory:** [cisco-sa-hardening-iosxe-V8NMuMZJ](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-iosxe-V8NMuMZJ)

### Secure channel for Meraki information disclosure (CVE-2026-20115)

- **Rating:** Medium (CVSS 6.1), published 25 March 2026. There are no workarounds.
- **Impact:** An attacker on the network path can read configuration sent over the Meraki connection.
- **Affected:** Catalyst 9200, Catalyst 9300, Meraki MS390 and CW9800H1 running a vulnerable IOS XE release with Meraki dashboard management enabled. Check with `show meraki connect brief`.
- **Advisory:** [cisco-sa-iosxe_infodis-6J847uEB](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-iosxe_infodis-6J847uEB)

### IOS and IOS XE SNMP (CVE-2025-20352)

- **Rating:** High (CVSS 7.7), published 24 September 2025. Added to the KEV catalogue on 29 September 2025. Cisco saw successful exploitation after local administrator credentials were compromised.
- **Impact:** A crafted SNMP packet from an attacker with an SNMP community string or SNMPv3 credentials can reload the device. With privilege 15 credentials too, the attacker can run code as root on IOS XE.
- **Affected:** IOS and IOS XE devices with SNMP enabled, on all SNMP versions. There's no workaround. Until you upgrade, limit SNMP to trusted hosts and exclude the affected OIDs with an `snmp-server view`. Find the fixed release with the Cisco Software Checker.
- **Advisory:** [cisco-sa-snmp-x4LPhte](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-snmp-x4LPhte)

### Cisco Meraki Security Hardening Release: October 2026

- **Rating:** Critical (CVSS 9.6), published 7 October 2026 and last updated 9 November 2026. There are no workarounds, and devices are affected regardless of configuration. Cisco isn't aware of exploitation.
- **Affected:** Meraki MX, MS, MR, MG and MV devices and Campus Gateways. Catalyst switches managed in the Meraki Dashboard take the fixed releases in the August 2026 IOS XE hardening release (above).
- **Fixed in:** MX 18.107.14, 19.2.9 (recommended only for Z3), 26.1.7 and 26.2.3; MS 18.1.9 (from 17.2 or 18.1), or IOS XE 17.15.6, 17.18.4.1 and 26.1.2; MR 30.7.3, 31.1.8.1, 32.2.5 and 33.1.3; MG 4.1.4 and 26.1.4; MV 8.0. Schedule the upgrades in the Meraki Dashboard.
- **Advisory:** [cisco-sa-hardening-meraki-os-drbEX9GH](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-meraki-os-drbEX9GH)

### End of support and end of service

| Product | Status |
|---|---|
| Catalyst 3850 copper models (24T, 24P, 24U, 48T, 48P, 48F, 48U, 24XU, 12X48U, plus their W and 3850R variants) | Support ended 31 October 2025 |
| Catalyst 3650 | Support ended 31 October 2026 |
| Catalyst 3850 fibre models (12S, 24S, 12XS, 16XS, 24XS, 32XS, 48XS) | Support ends 30 April 2027 |
| Catalyst 2960-X | Support ends 31 October 2027 |
| Cloud Monitoring for Catalyst (Meraki Dashboard) | Service ended 31 March 2026. Move switches to device or cloud configuration |

## Hybrid Cloud {#hybrid-cloud}

### Cisco NX-OS Software Security Hardening Release: October 2026

- **Rating:** Critical (CVSS 9.8), published 7 October 2026. There are no workarounds, and devices are affected regardless of configuration.
- **Standalone Nexus 3000 and 9000:** fixed in 10.3(10), 10.4(8), 10.5(6) and 10.6(4).
- **Nexus 9000 in ACI mode:** fixed in 16.0(9h), 16.1(6g) and 16.2(3g).
- **UCS 6300 to 6600 Fabric Interconnects and X-Series Direct 9108:** fixed in UCS Manager 4.3(6j) and 6.0(2e), and in the matching Intersight Managed Mode builds.
- **Also affected:** Nexus 7000 and MDS. See the advisory for their fixed releases.
- **Advisory:** [cisco-sa-hardening-nxosw1-cWzSbtR](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-hardening-nxosw1-cWzSbtR.html)

### NX-OS NX-API remote code execution (CVE-2026-76471)

- **Rating:** Critical (CVSS 9.8), published 7 October 2026 and updated 8 October 2026. It isn't in the KEV catalogue, and Cisco isn't aware of exploitation.
- **Impact:** An unauthenticated attacker can send a crafted HTTP request to NX-API and run code as root, or make the switch reload. On UCS 6300 Fabric Interconnects the attacker needs valid low-privileged credentials and goes through the UCS Manager XML API, so Cisco rates that platform High.
- **Affected:** Nexus 3000 and Nexus 9000 in standalone NX-OS mode with NX-API enabled (it's off by default; check with `show feature | include nxapi`), on NX-OS 9.2, 9.3 and every release up to 10.3(9), 10.4(7), 10.5(5) and 10.6(3). Also UCS 6300 Fabric Interconnects. Nexus 9000 in ACI mode, Nexus 7000, MDS and UCS 6400 to 6600 aren't affected.
- **Fixed in:** UCS 6300: UCS Manager 4.3(6j); 4.2 and earlier must migrate. The advisory doesn't list fixed NX-OS releases, so find yours with the Cisco Software Checker.
- **Workarounds:** None. Cisco has released a Live Protect shield as a temporary mitigation until you upgrade.
- **Advisory:** [cisco-sa-napi-rce-r2shwu2j](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-napi-rce-r2shwu2j)

### Nexus 3000 and 9000 NGOAM remote code execution (CVE-2026-76485, CVE-2026-76486, CVE-2026-76501)

- **Rating:** Critical (CVSS 9.8), published 7 October 2026. None of the three is in the KEV catalogue, and Cisco isn't aware of exploitation.
- **Impact:** An unauthenticated attacker can send crafted packets to an IP interface on the switch and run code as root, or make it reload.
- **Affected:** Nexus 3000 and Nexus 9000 in standalone NX-OS mode with NGOAM enabled (check with `show feature | include ngoam`), on NX-OS 9.2, 9.3 and every release up to 10.3(9), 10.4(7), 10.5(5) and 10.6(3). CVE-2026-76485 needs only NGOAM. CVE-2026-76486 also needs SRv6, or NV Overlay with an EVPN VNI mapped to an NVE interface and at least one learned peer VTEP. CVE-2026-76501 needs NGOAM and SRv6 (Nexus 9000 only). Nexus 9000 in ACI mode, Nexus 7000, MDS and UCS Fabric Interconnects aren't affected.
- **Fixed in:** The advisory doesn't list fixed releases, so find yours with the Cisco Software Checker.
- **Workarounds:** None. If you don't need NGOAM, `no feature ngoam` removes the attack vector for all three flaws. Cisco has also released Live Protect shields as a temporary mitigation until you upgrade.
- **Advisory:** [cisco-sa-ngoam-rce-LWKQ4BU](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ngoam-rce-LWKQ4BU)

### Nexus 3000 and 9000 MPLS OAM remote code execution (CVE-2026-76465)

- **Rating:** Critical (CVSS 9.8), published 7 October 2026. It isn't in the KEV catalogue, and Cisco isn't aware of exploitation.
- **Impact:** An unauthenticated attacker can send a crafted MPLS echo-request to an IP address on the switch and run code as root, or make it reload.
- **Affected:** Nexus 3000 and Nexus 9000 in standalone NX-OS mode with MPLS OAM enabled (it's off by default; check with `show feature | include mpls_oam`), on NX-OS 9.3 and every release up to 10.3(9), 10.4(7), 10.5(5) and 10.6(3). Nexus 9000 switches with a Silicon One ASIC can't enable MPLS OAM and aren't affected. Nexus 9000 in ACI mode, Nexus 7000, MDS and UCS Fabric Interconnects aren't affected either.
- **Fixed in:** The advisory doesn't list fixed releases, so find yours with the Cisco Software Checker.
- **Workarounds:** None. If you don't need MPLS OAM, `no feature mpls oam` removes the attack vector. Cisco has also released a Live Protect shield as a temporary mitigation until you upgrade.
- **Advisory:** [cisco-sa-moam-rce-uBTzYV7](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-moam-rce-uBTzYV7)

::: note
**Live Protect is advancing quickly.** Check with Cisco for the latest supported devices and releases.
:::

### Cisco Nexus Dashboard Security Hardening Release: September 2026

- **Rating:** Critical (CVSS 9.9), published 16 September 2026. There are no workarounds.
- **Fixed in:** Nexus Dashboard 4.3.1.175. Release 4.2 and earlier must migrate to it or later.
- **Advisory:** [cisco-sa-hardening-ndw1-psFvnrg](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-ndw1-psFvnrg)

### Cisco Integrated Management Controller (CIMC)

- **CVE-2026-20093:** Critical (CVSS 9.8), published 1 April 2026. It lets an unauthenticated attacker gain admin access over HTTP. Advisory: [cisco-sa-cimc-auth-bypass-AgG2BxTn](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-cimc-auth-bypass-AgG2BxTn.html)
- **CVE-2026-20200:** High (CVSS 8.8), published 5 August 2026. An authenticated, low-privileged user can run commands as root on UCS C-Series M7 and M8 servers in standalone mode. Public proof-of-concept code is available. Advisory: [cisco-sa-cimc-arg-inject-upSHdMfU](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-cimc-arg-inject-upSHdMfU.html)
- **What to do:** Patch CIMC on every server, and never let CIMC be reached from user or internet networks.

## Cybersecurity {#cybersecurity}

### Cisco firewalls (ASA, Secure Firewall Threat Defense and Management Center)

::: warning
Cisco firewalls have been the target of a sustained campaign since 2024 (ArcaneDoor, attributed to UAT4356 / Storm-1849). Several flaws below are in the CISA KEV catalogue and covered by CISA Emergency Directive 25-03.
:::

| Vulnerability | Product | Exploited | Notes |
|---|---|---|---|
| CVE-2020-3259 | ASA, FTD web services interface | Yes (KEV Feb 2024) | Information disclosure (memory contents). CISA marks it as known to be used in ransomware |
| CVE-2024-20353, CVE-2024-20359 | ASA, FTD | Yes (KEV Apr 2024) | Original ArcaneDoor campaign |
| CVE-2024-20481 | ASA, FTD remote access VPN | Yes (KEV Oct 2024) | Denial of service of the remote access VPN service |
| CVE-2025-20333, CVE-2025-20362 | ASA, FTD VPN web server | Yes (KEV Sep 2025) | CISA ED 25-03 |
| CVE-2026-20131 | Management Center | Yes (KEV Mar 2026) | Unauthenticated remote code execution, used by Interlock ransomware |
| CVE-2026-20316 | Management Center | Yes (KEV Jul 2026) | Static credential. CISA marks it as known to be used in ransomware |
| CVE-2026-20349 | ASA, FTD remote access SSL VPN | Yes (KEV Aug 2026) | Denial of service |
| CVE-2026-20079 | Management Center | Yes (KEV Sep 2026) | Authentication bypass (CVSS 10) |
| CVE-2026-76418 | ASA, FTD remote access SSL VPN | Yes (KEV Oct 2026) | Denial of service when secondary authentication is configured |

**FIRESTARTER persistence (disclosed April 2026).** An implant at the FXOS level survives the September 2025 fixed releases.
- **Affected hardware:** Firepower 1000, 2100, 4100 and 9300, and Secure Firewall 1200, 3100 and 4200.
- **What Cisco says to do:** Run its detection checks. If a device is compromised, reimage and upgrade it, and treat its configuration as untrusted. Then rotate every password, certificate and key it held. A `reload` does not remove the implant; a cold power-off does.
- **Sources:** [Cisco Event Response: Continued Attacks Against Cisco Firewalls](https://sec.cloudapps.cisco.com/security/center/resources/asa_ftd_continued_attacks), [cisco-sa-asaftd-persist-CISAED25-03](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-persist-CISAED25-03), [CISA ED 25-03](https://www.cisa.gov/news-events/directives/ed-25-03-identify-and-mitigate-potential-compromise-cisco-devices).

**Critical hardening releases.** Neither has workarounds, and both affect devices regardless of configuration.
- **ASA, FTD and Management Center, September 2026 (CVSS 9.9):** fixed in ASA 9.16.4.103, 9.18.4.94, 9.20.4.49, 9.22.3.26, 9.23.1.47 and 9.24.1.26, and in FTD and Management Center 7.0.10, 7.2.12, 7.4.8, 7.6.6, 7.7.13, 10.0.2 and 10.1.0. If you run an ASA hot fix, check the advisory for the release you need. Cisco says two of the flaws are exploited; they're CVE-2026-20316 and CVE-2026-20079 above. Advisory: [cisco-sa-hardening-asaftdfmc-uvpPROhN](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-asaftdfmc-uvpPROhN)
- **Snort 3, October 2026 (CVSS 9.0):** affects FTD. It's fixed in the same FTD releases. Advisory: [cisco-sa-hardening-snort3-ybgmhTQe](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-snort3-ybgmhTQe)

**ASA 5500-X end of support.** Every ASA 5500-X model has reached its last date of support. The last models ended on 31 August 2026. These models cannot run releases with all of the fixes above, so replace them.

**Minimum releases for VPN threat detection.** Threat detection for VPN services blocks password spraying. It is available in:
- **ASA:** 9.16(4)67, 9.17(1)45, 9.18(4)40, 9.19(1)37, 9.20(3), 9.22(1.1) and later
- **FTD:** 7.0.6.3, 7.2.9, 7.4.2.1, 7.6.0 and later. FTD 7.1 and 7.3 don't include it.

### Cisco Identity Services Engine (ISE)

| Vulnerability | Published | Impact | Fix |
|---|---|---|---|
| CVE-2025-20281, CVE-2025-20337 ([cisco-sa-ise-unauth-rce-ZAd2GnJ6](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-unauth-rce-ZAd2GnJ6)) | 25 Jun 2025 (KEV Jul 2025) | Unauthenticated code execution as root (CVSS 10.0) on ISE and ISE-PIC 3.3 and 3.4 | 3.3 Patch 7 or 3.4 Patch 2. The earlier hot patches aren't enough |
| CVE-2026-76460 ([cisco-sa-ISE-ABP-VNSW7Tn5](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ISE-ABP-VNSW7Tn5)) | 16 Sep 2026 (KEV Sep 2026) | Unauthenticated authentication bypass through an API, which can lead to root command execution (CVSS 10.0) | 3.1 Patch 12, 3.2 Patch 11, 3.3 Patch 12, 3.4 Patch 7 or 3.5 Patch 4. ISE 3.0 must migrate |

The same patches fix the Critical [ISE Hardening Release: September 2026](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-ise-XU5EwX5T) (CVSS 10.0, no workarounds). Until you patch, limit access to the ISE management interfaces to trusted hosts.

### Cisco Secure Email Gateway

Three flaws in Secure Email Gateway have been exploited since September 2026, and all are in the KEV catalogue. **Updating the Anti-Spam engine alone fixes only the December flaw.** The September flaw needs an AsyncOS upgrade. The October flaw needs an AsyncOS upgrade or a Content Scanner Tools update.

| Vulnerability | Published | Impact | Fix |
|---|---|---|---|
| CVE-2026-76461 ([cisco-sa-esa-inj-2bLVGmhX](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-inj-2bLVGmhX)) | 14 Sep 2026 | SQL injection leading to root (CVSS 9.8) | AsyncOS 16.5.0-780, 16.0.4-302, or 15.5.5-014 with Retro Remediation Engine 4.0.2 or later |
| CVE-2026-76519 ([cisco-sa-esa-afw-zqYJkjxp](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-afw-zqYJkjxp)) | 14 Oct 2026 | Arbitrary file write leading to root (CVSS 9.8) | AsyncOS 16.5.0-780 or 15.5.5-014 (or Content Scanner Tools 25.3.0.5525 or later). **AsyncOS 16.0 has no fix.** |
| CVE-2026-131530 ([cisco-sa-esa-code-inj-8zUTerfW](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW)) | 9 Dec 2026 | Code injection in the Anti-Spam engine, rated Critical by Cisco | Anti-Spam engine 3.13.3-118 or later (no reboot) |

The advisories include commands to check each gateway for signs of compromise.
- **CVE-2025-20393 ([cisco-sa-sma-attack-N9bf4](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sma-attack-N9bf4)):** exploited in December 2025, CVSS 10.0. It affected Secure Email Gateway and Secure Email and Web Manager wherever Spam Quarantine was reachable from the internet.
- **Secure Email and Web Manager:** patch to 16.5.0-429 or 15.5.5-006 ([September 2026 hardening release](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-hardening-esa-dfCrfXkm.html)).
- **Hardware:** x90 email appliances (C190, C390, C690, M190, M390 and M690) reached end of support on 30 September 2025, and get none of these fixes.

### Cisco Secure Web Appliance

Cisco reports no exploitation of Secure Web Appliance in these campaigns.

| Hardware | Status |
|---|---|
| x90 (S190, S390, S690) | Support ended 30 June 2024 |
| x95 | Support ends 31 March 2029 |
| x96 | Support ends 30 June 2031 (replaced by S198, S398 and S698) |

## Collaboration {#collaboration}

### Webex Control Hub single sign-on (CVE-2026-20184)

- **Rating:** Critical (CVSS 9.8), published 15 April 2026. A certificate validation flaw in Webex SSO.
- **Cisco's fix:** Cisco fixed the service in the cloud.
- **What you need to do:** If your Control Hub SSO uses **trust anchors**, upload a new identity provider SAML certificate to Control Hub.
- **Advisory:** [cisco-sa-webex-cui-cert-8jSZYhWL](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-webex-cui-cert-8jSZYhWL)

### Unified CM and other Unified Communications products

| Vulnerability | Published | Impact | Fix |
|---|---|---|---|
| CVE-2026-20045 ([cisco-sa-voice-rce-mORhqY4b](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-rce-mORhqY4b)) | 21 Jan 2026 (KEV Jan 2026) | Unauthenticated command execution through the web management interface, then escalation to root. Rated Critical by Cisco (CVSS 8.2). Affects Unified CM, SME, IM&P, Unity Connection and Webex Calling Dedicated Instance | Unified CM 14SU5 or 15SU4, or the patch file `ciscocm.CSCwr21851_Remote_Code_Execution_v1.zip`. 12.5 must migrate |
| CVE-2026-20230 ([cisco-sa-cucm-ssrf-cXPnHcW](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-cucm-ssrf-cXPnHcW.html)) | 3 Jun 2026 (KEV Jun 2026) | Unauthenticated server-side request forgery that writes files, then escalation to root. Rated Critical by Cisco (CVSS 8.6). Only where the WebDialer service is enabled (it's off by default) | 14SU6, or 15SU5 or COP1. Until then, turn off the Cisco WebDialer Web Service |

**Unified Communications Products Security Hardening Release: October 2026.** Critical (CVSS 9.8), published 21 October 2026, with no workarounds. It affects Unified CM, SME, IM&P, Unity Connection, Emergency Responder and Prime Collaboration Deployment regardless of configuration. Release 15 is fixed in 15SU5. Release 14 has no fixed release, so Cisco says to migrate. Cisco isn't aware of exploitation. Advisory: [cisco-sa-voice-hardening-twgbH9e3](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-hardening-twgbH9e3)

### Cisco Expressway

- **CVE-2026-76466:** Critical (CVSS 9.8), published 21 October 2026, and added to the KEV catalogue on 20 November 2026. Cisco says it has no direct evidence of exploitation. An unauthenticated attacker can run commands as root on a **clustered** Expressway-C or Expressway-E. There are no workarounds. Advisory: [cisco-sa-vcs-static-cred-hr7EWZ8t](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-vcs-static-cred-hr7EWZ8t)
- **Expressway Security Hardening Release: October 2026:** High (CVSS 8.6). It affects every Expressway regardless of configuration. Advisory: [cisco-sa-exwy-hardening-FhcqBVcs](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-exwy-hardening-FhcqBVcs)
- **Fixed in:** X15.5.20 for both. X14 and earlier must migrate.
- **PHP flaw (CVE-2026-126714):** Critical, published 23 November 2026. Cisco lists Expressway as affected and gives X15.5.23 (due December 2026) as the fix. Cisco isn't aware of exploitation. Advisory: [cisco-sa-phpaftershell-nov-2026-kT9pL4Xe](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-phpaftershell-nov-2026-kT9pL4Xe)

### Unified CM static root credentials (CVE-2025-20309)

- **Rating:** Critical (CVSS 10.0).
- **Affected:** Unified CM 15 Engineering Special builds 15.0.1.13010-1 to 15.0.1.13017-1 shipped with static root SSH credentials. Confirm none of your nodes run these builds.
- **Advisory:** [cisco-sa-cucm-ssh-m4UBdpE7](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-cucm-ssh-m4UBdpE7.html)
