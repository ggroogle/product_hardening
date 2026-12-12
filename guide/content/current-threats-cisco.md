---
title: "Current threats: Cisco"
short: Cisco threats
order: 1
eyebrow: As at 12 December 2026
description: The Cisco vulnerabilities being exploited now, the critical advisories to act on, and the minimum releases that fix them.
---

The checklists in this guide tell you to "upgrade to the fixed release in the latest Cisco advisory". This page is where those releases are listed. It covers vulnerabilities that are being actively exploited (listed in the CISA [Known Exploited Vulnerabilities catalogue](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)), Critical-rated hardening releases, and hardware that has reached end of support.

::: note
**This page is dated.** It reflects advisories published up to 12 December 2026 and is reviewed each quarter. Always confirm fixed releases in the linked Cisco advisory and with the [Cisco Software Checker](https://sec.cloudapps.cisco.com/security/center/softwarechecker.x) before you upgrade. To hear about new advisories as they are published, subscribe to [Cisco Security Advisories](https://sec.cloudapps.cisco.com/security/center/publicationListing.x).
:::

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

### End of support and end of service

| Product | Status |
|---|---|
| Catalyst 3850 (copper and PoE models) | Support ended 31 October 2025 |
| Catalyst 3650 | Support ended 31 October 2026 |
| Catalyst 3850 (fibre models) | Support ends 30 April 2027 |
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

### Cisco Nexus Dashboard Security Hardening Release: September 2026

- **Rating:** Critical (CVSS 9.9), published 16 September 2026. There are no workarounds.
- **Fixed in:** Nexus Dashboard 4.3.1.175. Release 4.2 and earlier must migrate to it or later.
- **Advisory:** [cisco-sa-hardening-ndw1-psFvnrg](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-ndw1-psFvnrg)

### Cisco Integrated Management Controller (CIMC)

- **CVE-2026-20093:** Critical (CVSS 9.8), published 1 April 2026. It lets an unauthenticated attacker gain admin access over HTTP. Advisory: [cisco-sa-cimc-auth-bypass-AgG2BxTn](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-cimc-auth-bypass-AgG2BxTn.html)
- **CVE-2026-20200:** Published August 2026. It allows root command execution, and public exploit code is available.
- **What to do:** Patch CIMC on every server, and never let CIMC be reached from user or internet networks.

## Cybersecurity {#cybersecurity}

### Cisco firewalls (ASA, Secure Firewall Threat Defense and Management Center)

::: warning
Cisco firewalls have been the target of a sustained campaign since 2024 (ArcaneDoor, attributed to UAT4356 / Storm-1849). Several flaws below are in the CISA KEV catalogue and covered by CISA Emergency Directive 25-03.
:::

| Vulnerability | Product | Exploited | Notes |
|---|---|---|---|
| CVE-2024-20353, CVE-2024-20359 | ASA, FTD | Yes (KEV Apr 2024) | Original ArcaneDoor campaign |
| CVE-2025-20333, CVE-2025-20362 | ASA, FTD VPN web server | Yes (KEV Sep 2025) | CISA ED 25-03 |
| CVE-2026-20131 | Management Center | Yes (KEV Mar 2026) | Unauthenticated remote code execution, used by Interlock ransomware |
| CVE-2026-20316 | Management Center | Yes (KEV Jul 2026) | Static credential |
| CVE-2026-20349 | ASA, FTD remote access SSL VPN | Yes (KEV Aug 2026) | Denial of service |
| CVE-2026-20079 | Management Center | Yes (KEV Sep 2026) | Authentication bypass (CVSS 10) |
| CVE-2026-76418 | ASA, FTD remote access SSL VPN | Yes (KEV Oct 2026) | Denial of service when secondary authentication is configured |

**FIRESTARTER persistence (disclosed April 2026).** An implant at the FXOS level survives the September 2025 fixed releases.
- **Affected hardware:** Firepower 1000, 2100, 4100 and 9300, and Secure Firewall 1200, 3100 and 4200.
- **What Cisco says to do:** Run its detection checks. If a device is compromised, reimage and upgrade it, and treat its configuration as untrusted. Then rotate every password, certificate and key it held. A `reload` does not remove the implant; a cold power-off does.
- **Sources:** [Cisco Event Response: Continued Attacks Against Cisco Firewalls](https://sec.cloudapps.cisco.com/security/center/resources/asa_ftd_continued_attacks), [cisco-sa-asaftd-persist-CISAED25-03](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-persist-CISAED25-03), [CISA ED 25-03](https://www.cisa.gov/news-events/directives/ed-25-03-identify-and-mitigate-potential-compromise-cisco-devices).

**ASA 5500-X end of support.** Every ASA 5500-X model has reached its last date of support. The last models ended on 31 August 2026. These models cannot run releases with all of the fixes above, so replace them.

**Minimum releases for VPN threat detection.** Threat detection for VPN services blocks password spraying. It is available in:
- **ASA:** 9.16(4)67, 9.17(1)45, 9.18(4)40, 9.19(1)37, 9.20(3), 9.22(1.1) and later
- **FTD:** 7.0.6.3, 7.2.9, 7.4.2.1, 7.6.0 and later. FTD 7.1 and 7.3 don't include it.

### Cisco Secure Email Gateway

Three flaws in Secure Email Gateway have been exploited since September 2026, and all are in the KEV catalogue. **Updating the Anti-Spam engine alone fixes only the December flaw.** The September and October flaws also need an AsyncOS upgrade.

| Vulnerability | Published | Impact | Fix |
|---|---|---|---|
| CVE-2026-76461 ([cisco-sa-esa-inj-2bLVGmhX](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-inj-2bLVGmhX)) | 14 Sep 2026 | SQL injection leading to root (CVSS 9.8) | AsyncOS 16.5.0-780, or 15.5.5-014 with Retro Remediation Engine 4.0.2 or later |
| CVE-2026-76519 ([cisco-sa-esa-afw-zqYJkjxp](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-afw-zqYJkjxp)) | 14 Oct 2026 | Arbitrary file write leading to root (CVSS 9.8) | AsyncOS 16.5.0-780 or 15.5.5-014 (or Content Scanner Tools 25.3.0.5525 or later). **AsyncOS 16.0 has no fix.** |
| CVE-2026-131530 ([cisco-sa-esa-code-inj-8zUTerfW](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW)) | 9 Dec 2026 | Code injection in the Anti-Spam engine, rated Critical by Cisco | Anti-Spam engine 3.13.3-118 or later (no reboot) |

The advisories include commands to check each gateway for signs of compromise.
- **CVE-2025-20393 ([cisco-sa-sma-attack-N9bf4](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sma-attack-N9bf4)):** exploited in December 2025, CVSS 10.0. It affected Secure Email Gateway and Secure Email and Web Manager wherever Spam Quarantine was reachable from the internet.
- **Secure Email and Web Manager:** patch to 16.5.0-429 or 15.5.5-006 ([September 2026 hardening release](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-hardening-esa-dfCrfXkm.html)).
- **Hardware:** x90 email appliances (C190, C390, C690 and the M-series) reached end of support on 30 September 2025, and get none of these fixes.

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

### Unified CM static root credentials (CVE-2025-20309)

- **Rating:** Critical (CVSS 10.0).
- **Affected:** Unified CM 15 Engineering Special builds 15.0.1.13010-1 to 15.0.1.13017-1 shipped with static root SSH credentials. Confirm none of your nodes run these builds.
- **Advisory:** [cisco-sa-cucm-ssh-m4UBdpE7](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-cucm-ssh-m4UBdpE7.html)
