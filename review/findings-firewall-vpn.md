# Firewall and Remote Access findings

Scope: slide 19 (Firewall, Remote Access rows), slide 20 (add-ons), slide 22 (Firewall), slide 23 (Remote Access VPN). Checked 2026-12-12 against Cisco advisories and docs, the CISA KEV CSV and the CISA ED 25-03 page.

## Findings

### [slide 19] "ArcaneDoor and the 2025 exploited flaws" is out of date and slightly misleading
**Severity:** outdated
**Deck says:** "Patch for ArcaneDoor and the 2025 exploited flaws."
**Finding:** The slide treats ArcaneDoor and the 2025 flaws as separate, and it stops at 2025.
- ArcaneDoor (Apr 2024) used CVE-2024-20353 and CVE-2024-20359.
- The 2025 flaws, CVE-2025-20333 (CVSS 9.9) and CVE-2025-20362, are in KEV (2025-09-25) and covered by CISA ED 25-03. Cisco attributes them to the same ArcaneDoor actor (UAT4356 / Storm-1849), so they are the campaign continuing, not a separate set.
- 2026 brought more exploited firewall flaws, all in KEV:
  - ASA/FTD VPN DoS: CVE-2026-20349 (KEV 2026-08-11) and CVE-2026-76418 (secondary authentication; KEV 2026-10-29).
  - FMC: CVE-2026-20131 (unauthenticated RCE, Interlock ransomware; KEV 2026-03-19), CVE-2026-20316 (static credential; KEV 2026-07-29) and CVE-2026-20079 (authentication bypass, CVSS 10; KEV 2026-09-09).
- FIRESTARTER (disclosed 2026-04-23) is an FXOS persistence backdoor that survives the September 2025 fixes on Firepower 1000/2100/4100/9300 and Secure Firewall 1200/3100/4200. Cisco recommends reimage plus upgrade, and ED 25-03 V1 requires a cold power-cycle.
**Suggested fix:** "Patch every exploited ASA, FTD and FMC flaw: ArcaneDoor (2024–2025), the 2026 VPN DoS flaws and the 2026 FMC flaws. Reimage Firepower and Secure Firewall hardware as Cisco's FIRESTARTER advisory directs." Alternatively, phrase it generically: "every flaw in CISA's KEV list".
**Evidence:** https://sec.cloudapps.cisco.com/security/center/resources/asa_ftd_continued_attacks ; https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-persist-CISAED25-03 ; https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-dos-dzv4mQFF ; https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-tunnel-dos-s6mgkb75 ; https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-rce-NKhnULJh ; https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-static-cred-BET3Cjh ; https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2 ; https://www.cisa.gov/news-events/directives/ed-25-03-identify-and-mitigate-potential-compromise-cisco-devices

### [slides 19, 22] Every ASA 5500-X model is now past Last Date of Support
**Severity:** outdated
**Finding:** "Models past end of support" suggests some 5500-X models are still supported; none are. Last dates of support:
- 5512-X and 5515-X: 31 Aug 2022
- 5585-X: 31 May 2023
- 5525-X, 5545-X and 5555-X: 30 Sep 2025
- 5506-X, 5506H-X, 5506W-X, 5508-X and 5516-X: 31 Aug 2026
**Suggested fix:** "Replace every ASA 5500-X. All models passed Last Date of Support by 31 Aug 2026."
**Evidence:** https://www.cisco.com/c/en/us/products/collateral/security/asa-5500-series-next-generation-firewalls/eos-eol-notice-c51-744798.html

### [slide 23] "Replace ASA models that lack VPN threat detection": the cause is the software ceiling, not the hardware
**Severity:** wording
**Finding:** VPN threat detection is a software feature:
- ASA: 9.16(4)67, 9.17(1)45, 9.18(4)40, 9.19(1)37, 9.20(3), 9.22(1.1) and later.
- FTD: 7.0.6.3, 7.2.9, 7.4.2.1, 7.6.0 and later. FTD 7.1 and 7.3 don't have it.
- Hardware matters only through each model's last supported release. 5512-X, 5515-X and 5585-X stop at 9.12; 5525-X, 5545-X and 5555-X stop at 9.14.
**Suggested fix:** Merge with the 5500-X line, or: "Run a release with VPN threat detection (ASA 9.16(4)67+/9.18(4)40+/9.20(3)+, FTD 7.0.6.3+/7.2.9+/7.4.2.1+/7.6+); replace hardware that can't."
**Evidence:** https://www.cisco.com/c/en/us/support/docs/security/secure-firewall-threat-defense/221806-password-spray-attacks-impacting-custome.html

### [slide 23] "Disable posture checks on the default profiles" reads as a contradiction
**Severity:** wording
**Finding:** The control is real. Cisco says to disable HostScan/Secure Firewall Posture on DefaultWEBVPNGroup and DefaultRAGroup, so unauthenticated attackers can't make the headend run endpoint scans and exhaust its resources; Cisco marks this optional. Placed under CONTROL ACCESS after "Check device posture with ISE", it reads as "turn posture off".
**Suggested fix:** Move it next to the default-profile item and reword: "Turn off HostScan/Secure Firewall Posture on the unused default profiles so attackers can't consume headend resources."
**Evidence:** https://www.cisco.com/c/en/us/support/docs/security/secure-client/221880-implement-hardening-measures-for-secure.html

### [slide 23] "Sinkhole" understates Cisco's main recommendation for the default profiles
**Severity:** wording
**Finding:** Cisco's primary recommendation is certificate-only authentication on DefaultWEBVPNGroup and DefaultRAGroup; a sinkhole AAA server is the alternative. CVE-2026-76418 (exploited Oct 2026) is triggered by secondary authentication on DefaultWEBVPNGroup, or on any group when tunnel-group-list is enabled. The interim mitigation is `no tunnel-group-list enable`, or removing secondary authentication from DefaultWEBVPNGroup.
**Suggested fix:** "Lock DefaultRAGroup and DefaultWEBVPNGroup: certificate-only authentication (or a sinkhole AAA server) and no secondary authentication."
**Evidence:** https://www.cisco.com/c/en/us/support/docs/security/secure-client/221880-implement-hardening-measures-for-secure.html ; https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-tunnel-dos-s6mgkb75

### [slide 23] Syslog 113015 alone misses most failed VPN logins
**Severity:** error
**Finding:** 113015 covers only rejections from the local user database. RADIUS/LDAP/SAML rejections appear as 113005 and WebVPN group rejections as 716039. Cisco's password-spray guidance names all three, logged at level 6.
**Suggested fix:** "Alert on bursts of failed logins (syslog 113005, 113015, 716039)."
**Evidence:** https://www.cisco.com/c/en/us/support/docs/security/secure-firewall-threat-defense/221806-password-spray-attacks-impacting-custome.html

### [slide 23] Clientless WebVPN no longer exists on current releases
**Severity:** outdated
**Finding:** Clientless SSL VPN was removed in ASA 9.17(1), and FTD never had it. The exploited 2025–2026 bugs are in the SSL VPN web server that Secure Client still uses.
**Suggested fix:** "Run ASA 9.17+ (clientless portal removed); disable SSL VPN and IKEv2 client services on any interface that does not need them."
**Evidence:** https://www.cisco.com/c/en/us/td/docs/security/asa/compatibility/asa-vpn-compatibility.html

### [slides 22, 23] Named hardening guide 7.6 has been superseded by 10.0, and doesn't support most slide 23 claims
**Severity:** outdated
**Finding:** "Cisco Secure Firewall Threat Defense Hardening Guide, Version 10.0" (03 Dec 2025) supersedes 7.6, and separate FMC hardening guides exist. Neither 7.6 nor 10.0 covers VPN threat detection, default profiles, group-URL, simultaneous logins, posture, control-plane ACLs, failover encryption or image verification. Those items come from TechNotes 221806 and 221880 and the PSIRT advisories.
**Suggested fix:** Cite the 10.0 guide (plus the FMC 10.0 guide). On slide 23, add TechNote 221880.
**Evidence:** https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/threat_defense/cisco-secure-firewall-threat-defense-hardening-guide-v10.html

### [slide 22] "Cisco Firewall Best Practices" is an ASA 8.x-era document
**Severity:** outdated
**Finding:** It exists under that title but covers ASA only (8.x and later), has no FTD content and no date. It still supports the master passphrase, SNMPv3 and management-access items.
**Suggested fix:** Keep it, labelled "(ASA)", or replace it with the ASA 9.x configuration guides and the FTD 10.0 hardening guide.
**Evidence:** https://sec.cloudapps.cisco.com/security/center/resources/firewall_best_practices

### [slide 23] Deck's source title does not match Cisco's document title
**Severity:** wording
**Finding:** The document is TechNote 221806, "Mitigate Password Spray Attacks on Remote VPN Secure Firewall" (Rev 8.0, 1 Jul 2026).
**Suggested fix:** Use the exact title and URL in the guide.

### [slide 22] "Check each image signature and compromise indicators" is too vague for the current threat
**Severity:** gap
**Finding:** Image signature checks don't detect FIRESTARTER, which lives in FXOS. Cisco's specific checks:
- `show kernel process | include lina_cs` on affected Firepower/Secure Firewall hardware. Any output means compromise.
- On 5500-X, look for `firmware_update.log` on disk0: after booting a fixed release.
- Submit a core dump as described in Cisco's guidance and ED 25-03.

If a device is compromised: reimage it, treat its configuration as untrusted, and rotate all passwords, certificates and keys. A `reload` doesn't clear the implant; a cold power removal does.
**Suggested fix:** "Run Cisco's compromise checks (ED 25-03 advisory); if positive, reimage and rotate all credentials, certificates and keys."
**Evidence:** https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-persist-CISAED25-03

### [slide 22] FMC management exposure is not covered
**Severity:** gap
**Finding:** Three FMC flaws were exploited in 2026 through its web UI: CVE-2026-20131, CVE-2026-20079 and CVE-2026-20316. FMC appears on the slide only for backup.
**Suggested fix:** Add "Keep FMC's web interface on the management network only and patch FMC as fast as the firewalls."
**Evidence:** https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-rce-NKhnULJh ; https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2

### [slide 20] Email Threat Defense is no longer Microsoft 365 only
**Severity:** outdated
**Finding:** ETD Advantage (data sheet 13 May 2026) adds an inline gateway mode for Microsoft 365, Google Workspace, Exchange on-premises and others.
**Suggested fix:** "Protects Microsoft 365 (and, in gateway mode, Google Workspace) mail from the cloud, alongside or instead of the gateway."
**Evidence:** https://www.cisco.com/c/en/us/products/collateral/security/cloud-email-security/secure-email-threat-defense-ds.html

### [slide 22] Control-plane ACL protects only traffic to the box and needs FlexConfig on FTD
**Severity:** wording
**Finding:** On ASA the command is `access-group <acl> in interface outside control-plane`. It filters to-the-box traffic such as VPN and IKE and has no implicit deny. On FTD it needs FlexConfig. Management access on ASA is still governed by `http`/`ssh` permits.
**Suggested fix:** Slide 22: "Use a control-plane ACL to block known bad sources from reaching VPN services (FlexConfig on FTD)."

## Verified claims
- The ArcaneDoor 2024 CVEs (20353, 20359) and the 2025 CVEs (20333, 20362) are exploited and in KEV; Cisco attributes them to the ArcaneDoor actor.
- VPN threat detection shuns sources that exceed thresholds, so "shun repeat failures" is correct.
- "Hide the connection profile list" matches "remove group-aliases, use group-URLs" (TechNote 221880).
- Certificate authentication for managed devices, simultaneous-login limits, master passphrase encryption (including the failover key) and SNMPv3 are all confirmed.
- "Investigate any unexpected reload of the headend" is consistent with the 2025–2026 attack behaviour.
- The NSA Cisco Firepower Hardening Guide exists (Aug 2023).
- Secure Access ZTNA plus VPNaaS is not affected by CVE-2026-76418.
- The Duo, ISE and XDR descriptions on slide 20 are consistent with product capabilities.

## Source URLs
| Deck source title | Official URL |
|---|---|
| Cisco Secure Firewall Threat Defense Hardening Guide 7.6 | https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/threat_defense/Threat_Defense_Hardening_Guide_v76.html (superseded by v10.0: https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/threat_defense/cisco-secure-firewall-threat-defense-hardening-guide-v10.html) |
| Cisco Firewall Best Practices | https://sec.cloudapps.cisco.com/security/center/resources/firewall_best_practices (ASA only) |
| NSA Cisco Firepower Hardening Guide | https://media.defense.gov/2023/Aug/02/2003272858/-1/-1/0/CTR_CISCO_FIREPOWER_HARDENING_GUIDE.PDF |
| Cisco guidance on password spray attacks against RA VPN | https://www.cisco.com/c/en/us/support/docs/security/secure-firewall-threat-defense/221806-password-spray-attacks-impacting-custome.html |
| (add) Implement Hardening Measures for Secure Client AnyConnect VPN | https://www.cisco.com/c/en/us/support/docs/security/secure-client/221880-implement-hardening-measures-for-secure.html |
| (add) Continued Attacks Against Cisco Firewalls | https://sec.cloudapps.cisco.com/security/center/resources/asa_ftd_continued_attacks |
| (add) FIRESTARTER / ED 25-03 advisory | https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-persist-CISAED25-03 |
| (add) Secure Firewall Management Center Hardening Guide 10.0 | https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/management_center/cisco-secure-firewall-management-center-hardening-guide-v10.html |
