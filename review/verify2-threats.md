# Second verification: current-threats pages (12 December 2026)

Scope: `guide/content/current-threats-cisco.md`, `current-threats-microsoft.md` and `current-threats-paloalto.md`.

Live sources used:
- CISA KEV JSON, catalogue version 2026.12.11, released 2026-12-11T20:18Z, 1,826 entries.
- MSRC CVRF `2026-Dec` (current release 2026-12-11) and the MSRC SUG API.
- Palo Alto advisory JSON (`security.paloaltonetworks.com/json/`).
- Cisco advisories and the Cisco PSIRT RSS feed.
- Vendor end-of-life pages.
- cyber.gov.au alerts.

All three "as at" dates stay at 12 December 2026.

## Changes

### current-threats-cisco.md

The page covers KEV-listed flaws and Critical hardening releases. These items were missing even though they affect products the guide covers.

1. **Note box: added the 16 December advisory bundle.**
   - Old: no mention.
   - New: "Cisco has announced a bundled publication of advisories on 16 December 2026 … check it once it's out."
   - Reason: Cisco's advance notification, published 10 Dec.
   - Evidence: https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-notice-j8koP0jH (from https://sec.cloudapps.cisco.com/security/center/psirtrss20/CiscoSecurityAdvisory.xml)

2. **New paragraph after the note: Cisco KEV entries outside the guide's scope.**
   - Lists Catalyst SD-WAN (nine entries added in 2026), BroadWorks CVE-2026-20320 (10 Nov 2026), Smart Licensing Utility, RV routers and IOS 12.4 CVE-2008-4128.
   - Reason: the KEV feed has 105 Cisco entries, and the page listed only firewall and email ones. This tells readers that the list isn't exhaustive.
   - Evidence: KEV JSON.

3. **New section under Networking: "IOS and IOS XE SNMP (CVE-2025-20352)".**
   - High 7.7, published 24 Sep 2025, KEV 29 Sep 2025. Exploited after admin credentials were compromised.
   - Mitigation is the `snmp-server view` OID exclusion.
   - Reason: a KEV entry for Catalyst IOS/IOS XE was missing.
   - Evidence: https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-snmp-x4LPhte

4. **New section under Networking: "Cisco Meraki Security Hardening Release: October 2026".**
   - Critical 9.6, published 7 Oct 2026, updated 9 Nov 2026. No workarounds, not exploited.
   - Fixed releases for MX, MS, MR, MG and MV.
   - Reason: a Critical hardening release for a covered product (Meraki) was missing.
   - Evidence: https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-meraki-os-drbEX9GH

5. **CIMC: CVE-2026-20200 corrected and given its advisory link.**
   - Old: "Published August 2026. It allows root command execution, and public exploit code is available."
   - New: "High (CVSS 8.8), published 5 August 2026. An authenticated, low-privileged user can run commands as root on UCS C-Series M7 and M8 servers in standalone mode. Public proof-of-concept code is available." The advisory link was added.
   - Reason: the old wording didn't say that authentication is needed or which servers are affected, and it gave no rating or advisory.
   - Evidence: https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-cimc-arg-inject-upSHdMfU.html

6. **Firewall KEV table: two rows added.**
   - CVE-2020-3259 (KEV 15 Feb 2024; CISA ransomware flag "Known").
   - CVE-2024-20481 (KEV 24 Oct 2024, remote access VPN denial of service).
   - Reason: both are ASA/FTD KEV entries that were missing.
   - Evidence: KEV JSON.

7. **Firewall KEV table: ransomware flag on CVE-2026-20316.**
   - Old: "Static credential".
   - New: "Static credential. CISA marks it as known to be used in ransomware".
   - Reason: KEV `knownRansomwareCampaignUse` is "Known".
   - Evidence: KEV JSON.

8. **New "Critical hardening releases" block under firewalls.**
   - ASA/FTD/FMC Hardening Release, September 2026: Critical 9.9.
     - ASA fixed in 9.16.4.103, 9.18.4.94, 9.20.4.49, 9.22.3.26, 9.23.1.47 and 9.24.1.26.
     - FTD and FMC fixed in 7.0.10, 7.2.12, 7.4.8, 7.6.6, 7.7.13, 10.0.2 and 10.1.0.
     - Cisco says two of its flaws are exploited (the FMC static credential and authentication bypass flaws).
   - Snort 3 Hardening Release, October 2026: Critical 9.0, fixed in the same FTD releases.
   - Reason: Critical hardening releases for a covered product were missing.
   - Evidence:
     - https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-asaftdfmc-uvpPROhN
     - https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-snort3-ybgmhTQe

9. **New section under Cybersecurity: "Cisco Identity Services Engine (ISE)".**
   - CVE-2025-20281 and -20337: KEV Jul 2025, fixed in 3.3P7 or 3.4P2.
   - CVE-2026-76460: CVSS 10, KEV 16 Sep 2026, fixed in 3.1P12, 3.2P11, 3.3P12, 3.4P7 or 3.5P4.
   - ISE Hardening Release, September 2026: same patches.
   - Reason: ISE KEV entries were missing. ISE is a Cisco add-on in this guide.
   - Evidence:
     - https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-unauth-rce-ZAd2GnJ6
     - https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ISE-ABP-VNSW7Tn5
     - https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-ise-XU5EwX5T

10. **Email gateway intro corrected.**
    - Old: "The September and October flaws also need an AsyncOS upgrade."
    - New: "The September flaw needs an AsyncOS upgrade. The October flaw needs an AsyncOS upgrade or a Content Scanner Tools update."
    - Reason: the October advisory says Content Scanner Tools 25.3.0.5525 fixes it without an upgrade or reboot.
    - Evidence: https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-afw-zqYJkjxp

11. **CVE-2026-76461 fix: added 16.0.4-302.**
    - Old: "AsyncOS 16.5.0-780, or 15.5.5-014 with Retro Remediation Engine 4.0.2 or later".
    - New: "AsyncOS 16.5.0-780, 16.0.4-302, or 15.5.5-014 with …".
    - Reason: the advisory, now at v1.2 (3 Nov 2026), lists 16.0.4-302 as fixed.
    - Evidence: https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-inj-2bLVGmhX

12. **x90 email hardware models.**
    - Old: "C190, C390, C690 and the M-series".
    - New: "C190, C390, C690, M190, M390 and M690".
    - Reason: the same fix was made in security.md in the earlier pass. "M-series" would also take in the M195, M395 and M695, which are still supported.
    - Evidence: https://www.cisco.com/c/en/us/products/collateral/security/email-security-appliance/eos-eol-notice-c51-742450.html (see review/cisco-verification.md, item 5)

13. **New section under Collaboration: "Unified CM and other Unified Communications products".**
    - CVE-2026-20045: KEV 21 Jan 2026. Fixed in 14SU5 or 15SU4, or the CSCwr21851 patch.
    - CVE-2026-20230: KEV 25 Jun 2026, needs WebDialer. Fixed in 14SU6, or 15SU5 or COP1.
    - UC Hardening Release, October 2026: Critical 9.8. Fixed in 15SU5; release 14 must migrate.
    - Reason: KEV entries and a Critical hardening release for a covered product were missing.
    - Evidence:
      - https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-rce-mORhqY4b
      - https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-cucm-ssrf-cXPnHcW.html
      - https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-hardening-twgbH9e3

14. **New section under Collaboration: "Cisco Expressway".**
    - CVE-2026-76466: Critical 9.8, clustered devices only. KEV 20 Nov 2026, though Cisco has no direct evidence of exploitation.
    - Expressway Hardening Release, October 2026: High 8.6.
    - Both are fixed in X15.5.20; X14 must migrate.
    - PHP CVE-2026-126714: fix X15.5.23, due December 2026.
    - Reason: a KEV entry for a covered product (calling edge) was missing.
    - Evidence:
      - https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-vcs-static-cred-hr7EWZ8t
      - https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-exwy-hardening-FhcqBVcs
      - https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-phpaftershell-nov-2026-kT9pL4Xe

### current-threats-microsoft.md

15. **Open item 3a resolved: EOMT command.** The page's CVE was already correct, so I kept it and added guidance.
    - Old: "run `.\EOMT.ps1 -CVE "CVE-2026-145693"` from an elevated Exchange Management Shell."
    - New: the same command, plus a download link to aka.ms/UnifiedEOMT and a warning not to use the MSRC FAQ's `CVE-2026-42897`.
    - Reason, from Microsoft's own sources:
      - The Exchange team blog (updated 7 Dec: "EOMT script has been now fully updated") gives `.\EOMT.ps1 -CVE "CVE-2026-145693"`.
      - The EOMT docs list CVE-2026-145693 as the default selection.
      - EOMT.ps1 v26.12.11.1453 has `ValidateSet("CVE-2021-26855","CVE-2022-41040","CVE-2026-42897","CVE-2026-145693")`.
      - In that script, the CVE-2026-42897 definition sets `CodeFixApplied` for build 15.2.2562.45 (July 2026 SU) or later, and the apply loop then prints "Code fix applied … skipping". So on July 2026+ servers, `-CVE "CVE-2026-42897"` doesn't apply the mitigation that CVE-2026-145693 needs.
      - The MSRC FAQ wording ("specifying CVE-2026-42897") dates from before the EOMT update.
    - Evidence:
      - https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588
      - https://microsoft.github.io/CSS-Exchange/Security/EOMT/
      - https://github.com/microsoft/CSS-Exchange/releases/latest/download/EOMT.ps1 (lines 120, 677–681, 938–940 and 3643–3646)
      - https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693

16. **Entra Connect paragraph: added CVE-2026-20961.**
    - December 2026 Patch Tuesday. Publicly disclosed, not exploited. Important, CVSS 7.2.
    - "Syncjacking" through hard matching. The fix blocks hard matching to privileged or already-linked cloud accounts. Watch for `InvalidHardMatch` errors.
    - Reason: this is a December Patch Tuesday publicly disclosed flaw in a covered product.
    - Evidence: MSRC CVRF 2026-Dec; https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-20961

17. **Windows section: added a December 2026 line after the KEV table.**
    - No exploited Windows client flaws. CVE-2026-135312 (Narrator lock screen bypass, physical access, Windows 11 24H2+ and Server 2025) was publicly disclosed.
    - Reason: a December Patch Tuesday publicly disclosed flaw.
    - Evidence: MSRC CVRF 2026-Dec; https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-135312

18. **CVE-2026-105519 fix cell: added the Visual Studio updates.**
    - Old: "… KB5143581 (2016). Restart to complete it".
    - New: adds "On 11 December, Microsoft also listed Visual Studio 2017, 2019, 2022 and 2026 updates for this flaw".
    - Reason: MSRC revision of 11 Dec 2026 added VS 15.9.87, 16.11.65, 17.14.47, 18.11.6 and 18.13.1.
    - Evidence: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519

### current-threats-paloalto.md

No changes.

## Confirmed

### KEV completeness and accuracy

- **Microsoft:** 61 entries were added from 1 Jun 2025 onwards. Every one is on the page, either by name or in the old-flaw summary for 2007–2023 Windows, IE, DirectX, VBA and Office (the two CLFS flaws are CVE-2021-43226 and CVE-2023-36424). All "added to KEV" dates and ransomware flags match: K for 53770, 49704, 49706, 60710, 21529, 33825, 45659 and 142748. Nothing Microsoft was added after 10 Dec.
- **Palo Alto:** 17 entries, all on the page, with matching dates. The six ransomware flags match (0257, 9474, 0012, 3400, 2020-2021 and 2019-1579). The PHP and Brotli entries are under PHP Group (26 Oct) and Google (27 Oct), as stated. The four 2026 PAN-OS KEV adds are correct, latest 10 Dec.
- **Cisco:** the existing rows match (dates and CVE-2026-20131 ransomware). The latest Cisco add is CVE-2026-131530 (9 Dec), already on the page.

### December 2026 Patch Tuesday (8 Dec)

- Exploited: CVE-2026-142748 (.NET Framework, exploited from 9 Dec) and CVE-2026-145693 (Exchange, published 6 Dec).
- Out-of-band and exploited: CVE-2026-105519 (10 Dec).
- Azure, exploited: CVE-2026-139934 (published 3 Dec).
- Publicly disclosed: CVE-2026-135312 and CVE-2026-20961, both now added.
- CVE-2026-145705 is not exploited per MSRC (CVSS 7.5), which matches "Not in KEV (ASD critical alert)".

### Microsoft fixes and KBs, checked against the MSRC SUG API

- **AD FS:** CVE-2026-56155 KB5099540 and KB5099536.
- **SharePoint:** KB5002822, 5002853, 5002863 (released 21 May), 5002882, 5002873 and 5002893. CVSS 9.8 and 9.1 where stated.
- **Defender:** 4.18.26030.3011, 1.1.26040.8 and 4.18.26040.7.
- **Office:** CVE-2026-21509 KB5002713 (Office 2016). CVE-2026-124194 for M365 Apps and LTSC 2021/2024, November.
- **Other:** CVE-2026-33824 April, CVE-2024-43468 KB29166583, and CVE-2026-142748 and -105519 as stated.
- **Exchange:** CVE-2026-145693 is Critical 9.3. The EM Service handles June 2026+ builds, the mitigation doesn't protect IE or Edge in IE mode, and CU1 then needs the December SU (all per MSRC FAQ).

### Microsoft end of support, checked on the lifecycle pages for 2025, 2026 and 2027

- ATA 13 Jan 2026.
- WS2012/R2 ESU Y3 13 Oct 2026.
- WS2016, Hyper-V 2016 and IIS 10 12 Jan 2027; System Center 2016 11 Jan 2027.
- WS2022 mainstream 13 Oct 2026.
- SQL 2014 ESU Y3 12 Jul 2027; SQL 2016 14 Jul 2026; SQL 2017 12 Oct 2027.
- Exchange 2016/2019 and Skype for Business Server 14 Oct 2025.
- SharePoint, Project Server, SharePoint Designer and InfoPath 14 Jul 2026.
- Windows 10 14 Oct 2025; Win10 2016 LTSB 13 Oct 2026; LTSC 2021 12 Jan 2027.
- Win11 Home/Pro 24H2 13 Oct 2026; Ent/Edu 23H2 10 Nov 2026; Ent/Edu 24H2 12 Oct 2027.
- Office 2016/2019 14 Oct 2025; Office 2021 and LTSC 2021 13 Oct 2026.
- ConfigMgr 2409 6 Jun 2026.
- Sentinel in the Azure portal 31 Mar 2027 (https://learn.microsoft.com/en-us/azure/sentinel/microsoft-sentinel-defender-portal).
- Entra Connect: 2.6.84.0 and 7 Apr 2027 confirmed; 2.6.92.0 (23 Sep 2026) is a security release and the latest version.

### ASD alerts

- The 10 Dec and 11 Dec alerts match the Microsoft page: exploitation in Australia through CVE-2026-142748, the products listed, .NET 5+ not affected, and machine key rotation.
- The PHP alert of 21 Oct 2026 and the 17 Nov 2026 alert match the Palo Alto page.
- No newer vendor-related alerts were found (listing checked 12 Dec).

### Palo Alto

- **Open item 3b:** none of the seven "due 16 Dec" hotfixes are released. The advisory as updated 11 Dec 23:45 UTC still shows "ETA: 12/16" for 11.2.4-h26, 11.2.13-h7, 11.1.4-h41, 11.1.7-h15, 10.2.7-h42, 10.2.13-h30 and 10.2.16-h15. All others are released; the timeline shows 11.1.6-h43 released 10 Dec, and 12.1.4 and 11.2.10 ETAs removed 11 Dec. The page is correct as written. Recheck after 16 Dec.
- **CVE-2026-0342:** exploit attempts, CVSS 8.3. Fixed releases, workarounds, Threat IDs 510056/510059/510060 (content 9183-10399), Prisma Access fixes and Cloud NGFW not affected are all correct.
- **CVE-2026-0343:** 8.6, same fixes; Prisma Access and Cloud NGFW not affected. Frontier Virtual Patching coverage: 5 Dec (0342) and 8 Dec (0343).
- **Other PAN-OS advisories:** fixed releases match for 0322, 0257, 0300, PHP, 2025-0111, 2025-0108, 2024-3393, 9474, 0012 and 3400.
- **Other critical and high table:** dates and scores match for 0330, 0328, 0310, 0288, 0283, 0265, 0264, 0263 and 0227. "17 other high-rated PAN-OS advisories in 2026" is correct (it includes CVE-2026-0229, whose product is "PAN-OS Firewall").
- **Apps and agents:** the GlobalProtect app versions, Cortex XDR agent and Broker VM fixes, and Prisma SD-WAN ION fixes all match.
- **End of life:** every row matches the End-of-Life Summary and Hardware EOL pages. That covers PAN-OS, hardware, the GlobalProtect footnotes, the XDR agent, the Cloud Services plugin and ION.
- **Since the page date:** there are no new Palo Alto advisories after 9 Dec 2026.

### Cisco: existing entries, checked against the advisories

- **IOS XE hardening, August 2026:** 9.8. Fixed in 17.9.10, 17.12.8, 17.15.6, 17.18.4/4a and 26.1.2. There's no 16.12 hardened release.
- **CVE-2026-20115:** 6.1, 25 Mar 2026, affected models correct.
- **NX-OS hardening, October 2026:** all fixed releases match.
- **Nexus Dashboard:** confirmed in the earlier log.
- **CVE-2026-20093:** 9.8, 1 Apr 2026.
- **Firewall flaws:**
  - CVE-2026-20079: CVSS 10, exploited Aug 2026.
  - CVE-2026-76418: needs secondary authentication.
  - CVE-2026-20316: exploited Jul 2026.
  - CVE-2026-20131: unauthenticated RCE.
- **Email gateway:**
  - CVE-2026-76519: 16.0 still has no fix; Content Scanner Tools 25.3.0.5525.
  - CVE-2026-131530: Anti-Spam engine 3.13.3-118, no restart.
  - Secure Email and Web Manager fixed in 16.5.0-429 and 15.5.5-006.
- **Collaboration:**
  - CVE-2026-20184: 9.8, 15 Apr 2026; trust anchors need a new SAML certificate.
  - CVE-2025-20309: 10.0, ES 15.0.1.13010-1 to 13017-1.
- **Cisco end of support:**
  - 3650: 31 Oct 2026.
  - 3850: 31 Oct 2025 and 30 Apr 2027, split by model.
  - 2960-X: 31 Oct 2027.
  - ASA5508/5516: 31 Aug 2026.
  - x90 email, SWA x90/x95/x96 and Meraki Cloud Monitoring for Catalyst: confirmed in review/cisco-verification.md today.

## Unresolved

- **Cisco 16 December bundle and Palo Alto 16 December hotfixes.** Recheck both after 16 Dec 2026, and remove "due 16 Dec" on the Palo Alto page once the hotfixes are out.
- **Expressway X15.5.23 (PHP fix).** It was listed as "Dec 2026" in Cisco's advisory and wasn't confirmed as released.
- **CVE-2026-20131 "used by Interlock ransomware".** The Cisco advisory doesn't name Interlock. CISA's ransomware flag is "Known", and the earlier log attributes Interlock to Cisco's event-response page. I kept the wording.
- **3850 "copper and PoE" versus "fibre".** Cisco's series page splits models by SKU suffix, not strictly by media type. The F (full PoE) models end in 2025, and S/XS models in 2027. The page wording is a reasonable summary, but an SME should check it.
- **Out of scope.** These Cisco Critical and High advisories affect products the guide doesn't cover, so I didn't add them:
  - NX-API RCE CVE-2026-76471 and NGOAM RCE (Nexus).
  - APIC and SSM On-Prem hardening releases.
  - Finesse SSRF (High).
  - UCS Central RCE and UCS UEFI Secure Boot bypass (High).
  - Third-party Node.js, nginx, ClamAV and Java bundles.

  NX-API and NGOAM affect Nexus, which is covered; consider adding them at the next review.
- **Palo Alto: no mention of Cortex XSOAR/XSIAM or Idira.** That covers Cortex XSOAR/XSIAM marketplace and OS Query advisories (CVE-2026-0274 Critical, CVE-2026-0234 Critical, CVE-2026-0313 High) and the Idira PAM advisories of 9 Dec. Decide whether XSIAM content packs belong in scope.
- **Microsoft CVE-2026-21509.** MSRC lists Office 2019 as a Click-to-Run update (build 16.0.10417.20095) rather than an MSI KB. The page's "security update of 26 January 2026" still holds.
- **Microsoft CVE-2026-145705.** MSRC lists no Windows Server 2016 update. Whether 2016 is affected is unclear, and the page doesn't claim either way.

## Follow-up 12 Dec

Sources were fetched live on 12 Dec 2026: Cisco advisories and their CSAF files on sec.cloudapps.cisco.com, the Palo Alto advisory JSON and pages on security.paloaltonetworks.com, the CISA KEV JSON (catalogue version 2026.12.11, 1,826 entries) and Cisco's Catalyst 3850 EoL notices.

### current-threats-cisco.md

F1. **New section under Hybrid Cloud: "NX-OS NX-API remote code execution (CVE-2026-76471)"**, placed after the NX-OS hardening release.
- Old: not on the page.
- New:
  - Critical 9.8, published 7 Oct 2026, v1.1 8 Oct 2026. Not in KEV; Cisco isn't aware of exploitation.
  - Unauthenticated root RCE or reload through NX-API on Nexus 3000 and Nexus 9000 (standalone). NX-API is off by default.
  - On UCS 6300 FI the attacker needs low-privileged credentials, so Cisco rates it High there. UCS fix 4.3(6j); 4.2 and earlier migrate.
  - Affected NX-OS: 9.2, 9.3, and up to 10.3(9), 10.4(7), 10.5(5) and 10.6(3), per the advisory's CSAF `known_affected` list.
  - No fixed NX-OS releases are listed in the advisory (it points to the Software Checker). No workarounds. A Live Protect shield exists.
- Evidence:
  - https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-napi-rce-r2shwu2j
  - https://sec.cloudapps.cisco.com/security/center/contentjson/CiscoSecurityAdvisory/cisco-sa-napi-rce-r2shwu2j/csaf/cisco-sa-napi-rce-r2shwu2j.json

F2. **New section under Hybrid Cloud: "Nexus 3000 and 9000 NGOAM remote code execution (CVE-2026-76485, CVE-2026-76486, CVE-2026-76501)".**
- Old: not on the page.
- New:
  - Critical 9.8, published 7 Oct 2026, v1.0. Not in KEV; not exploited.
  - Unauthenticated root RCE or reload through crafted packets when NGOAM is enabled.
  - Per-CVE feature conditions: 76485 needs only NGOAM; 76486 needs NGOAM plus SRv6 or NV Overlay/EVPN; 76501 needs NGOAM plus SRv6, Nexus 9000 only.
  - Affected releases are the same as F1.
  - No fixed releases are listed in the advisory (Software Checker). No workarounds; `no feature ngoam` mitigates; Live Protect shields exist.
- Added the STYLE.md Live Protect note once, after both sections.
- Evidence:
  - https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ngoam-rce-LWKQ4BU
  - https://sec.cloudapps.cisco.com/security/center/contentjson/CiscoSecurityAdvisory/cisco-sa-ngoam-rce-LWKQ4BU/csaf/cisco-sa-ngoam-rce-LWKQ4BU.json
  - KEV JSON: none of the four CVEs is listed.

F2a. **New section under Hybrid Cloud, after NGOAM: "Nexus 3000 and 9000 MPLS OAM remote code execution (CVE-2026-76465)".** Added at the coordinator's request.
- Old: not on the page. The first pass of this follow-up logged it as still open.
- New:
  - Critical 9.8, published 7 Oct 2026, v1.0. Not in KEV (checked against the KEV JSON); Cisco isn't aware of exploitation.
  - An unauthenticated, crafted MPLS echo-request leads to root RCE or a reload.
  - Affects Nexus 3000 and Nexus 9000 (standalone) with MPLS OAM enabled, which is off by default (`show feature | include mpls_oam`).
  - Per the CSAF `known_affected` list: NX-OS 9.3 and up to 10.3(9), 10.4(7), 10.5(5) and 10.6(3). 9.2 isn't listed, unlike NX-API and NGOAM.
  - Silicon One Nexus 9000 models, ACI mode, Nexus 7000, MDS and UCS FI aren't affected.
  - No fixed releases are listed (Software Checker). No workarounds; `no feature mpls oam` mitigates; a Live Protect shield exists. It's covered by the Live Protect note already added after these sections.
- Section chosen: Hybrid Cloud, because it affects NX-OS on Nexus only, with no IOS, IOS XE or IOS XR platforms.
- Evidence:
  - https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-moam-rce-uBTzYV7
  - https://sec.cloudapps.cisco.com/security/center/contentjson/CiscoSecurityAdvisory/cisco-sa-moam-rce-uBTzYV7/csaf/cisco-sa-moam-rce-uBTzYV7.json

F3. **End-of-support table: 3850 rows.**
- Old: "Catalyst 3850 (copper and PoE models) | Support ended 31 October 2025"
- New: "Catalyst 3850 copper models (24T, 24P, 24U, 48T, 48P, 48F, 48U, 24XU, 12X48U, plus their W and 3850R variants) | Support ended 31 October 2025"
- Old: "Catalyst 3850 (fibre models) | Support ends 30 April 2027"
- New: "Catalyst 3850 fibre models (12S, 24S, 12XS, 16XS, 24XS, 32XS, 48XS) | Support ends 30 April 2027"
- Evidence:
  - EOL13188 (amended): announced 31 Oct 2019, EoS 30 Oct 2020, LDoS 31 Oct 2025. It lists WS-C3850-24T/24P/24U/24PW/24UW, -48T/48P/48F/48U/48PW/48UW/48W, -24XU(W), -12X48U(W) and WS-C3850R-24T/48P/48T/48U. https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-3850-series-switches/eos-eol-notice-c51-743072.html
  - EOL13873 "C3850 Fiber SKUs" (amended): announced 30 Apr 2021, EoS 30 Apr 2022, LDoS 30 Apr 2027. It lists WS-C3850-12S, -24S, -12XS, -16XS, -24XS, -32XS, -48XS and -48XS-F, plus network modules, fans and power supplies. https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-3850-series-switches/eos-eol-notice-c51-2438804.html
  - Note: the "F" in 48XS-F is a fibre model, not full PoE. The earlier "F models end in 2025" note applies only to the copper 48F.
  - The two March 2023 3850 notices cover only LL- spares and DNA SKUs, with no chassis LDoS: https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-3850-series-switches/catalyst-3850-series-switch-eol.html and https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-3850-series-switches/catalyst-3850-series-switches-eol.html

### products/cisco-catalyst-standalone.md

F4. **Warning line.**
- Old: "Support ended 31 Oct 2026 (3650) and 31 Oct 2025 (3850 copper/PoE); 3850 fibre ends 30 Apr 2027."
- New: "Support ended 31 Oct 2026 (3650) and 31 Oct 2025 (3850 copper: 24T/P/U, 48T/P/F/U, 24XU, 12X48U); 3850 fibre (12S, 24S, 12XS, 16XS, 24XS, 32XS, 48XS) ends 30 Apr 2027."
- Evidence: as in F3. There are no CVE numbers in this file.

### current-threats-paloalto.md

F5. **Cybersecurity intro.**
- Old: "… Expedition, Cortex XDR agents and Cortex Cloud."
- New: "… Expedition, Cortex XDR agents, Cortex XSIAM and Cortex Cloud."

F6. **New subsection after "Cortex XDR and Cortex Cloud": "Cortex XSIAM Marketplace content packs".** It is a table of the three critical/high advisories from the past 12 months that affect XSIAM. None is in KEV, and Palo Alto isn't aware of exploitation of any of them.
- CVE-2026-0313:
  - 14 Oct 2026, High 8.6 (CVSS-BT 6.1).
  - OS Query pack before 1.0.17, needs the OS Query pack and the SSH integration configured.
  - Authenticated admin runs OS commands on remote endpoints.
  - Fix: 1.0.17. Workaround: disable the OSQueryBasicQuery automation.
  - Evidence: https://security.paloaltonetworks.com/CVE-2026-0313
- CVE-2026-0274:
  - 10 Jun 2026, Critical 9.3.
  - CommvaultSecurityIQ 1.1.0 to 1.1.9, no special configuration needed.
  - Unauthenticated access to and modification of protected resources.
  - Fix: 1.2.0. No workaround.
  - Evidence: https://security.paloaltonetworks.com/CVE-2026-0274
- CVE-2026-0234:
  - 8 Apr 2026, Critical 9.2.
  - Microsoft Teams integration 1.5.0 to 1.5.51.
  - Unauthenticated access to and modification of protected resources.
  - Fix: 1.5.52. No workaround.
  - Evidence: https://security.paloaltonetworks.com/CVE-2026-0234

**Excluded, with reasons:**
- **CVE-2026-0270** (10 Jun 2026, High 7.5): Cortex XSOAR engine path traversal. It affects only XSOAR 8.10 to 8.13 on Linux and doesn't list XSIAM. Evidence: security.paloaltonetworks.com/json/.
- **No other Cortex XSOAR/XSIAM advisories** were rated critical or high in the past 12 months. The JSON listing goes back to Dec 2022; the next XSOAR one is CVE-2024-9470 (Medium, Oct 2024).
- **PHP CVE-2026-109618:** the advisory lists Cortex XSIAM and XSOAR as not affected. I left the page as it is.
- **Idira.** Idira is Palo Alto Networks' identity security and privileged access management brand, launched on 12 May 2026 for the former CyberArk portfolio. Evidence: https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-introduces-idira--the-next-generation-identity-security-platform-built-for-the-ai-enterprise
  - The 9 Dec 2026 advisories CVE-2026-0332 to CVE-2026-0341 (all High) affect only Idira PAM Self-Hosted (Digital Vault, PVWA, PSM) and Idira Secrets Manager.
  - Java CVE-2026-114938 (20 Nov 2026, Critical) affects only Idira Remote Access Connector, Secure Access HTML5 Gateway and Privilege Threat Analytics.
  - None of these affects PAN-OS, Panorama, GlobalProtect, Prisma Access, Prisma SD-WAN, Cortex XDR/XSIAM or Cortex Cloud. The guide doesn't cover Idira, so I left them out.

### Still open
- **NX-OS fixed releases for NX-API, NGOAM and MPLS OAM.** None of the three advisories names them, and the Software Checker couldn't be queried (the connection was dropped). The last affected releases on each train come just before the October 2026 hardening releases (10.3(10), 10.4(8), 10.5(6), 10.6(4)). Whether those releases also fix these flaws is not confirmed. Check the Software Checker before you state it on the page.
