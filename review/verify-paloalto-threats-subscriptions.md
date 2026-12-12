# Verification: current-threats-paloalto.md and add-ons-paloalto.md

Checked 2026-12-12 against these live sources: the CISA KEV JSON feed (catalogue version 2026.12.11, 1,826 entries); Palo Alto advisory JSON (security.paloaltonetworks.com/json/<ID>) and HTML pages for every advisory cited, plus all 2026 PAN-OS, GlobalProtect, Cortex and SD-WAN advisories from the advisory list API; Unit 42 threat briefs; cyber.gov.au; WA SOC; CISA (read through a fetch agent, because the site blocks curl); the Palo Alto end-of-life pages; docs.paloaltonetworks.com; and cortex-docs.paloaltonetworks.com.

## Changes: current-threats-paloalto.md

1. **Fixed releases: the claim that one set covers every 2026 advisory**
   - Old: "Each release in the first column is at or above the fixed release for its train in every PAN-OS advisory published in 2026"; column header "Maintenance release that fixes all 2026 advisories"
   - New: "...in every critical and high PAN-OS advisory published in 2026...". Added: "Four medium-rated 2026 advisories (CVE-2026-0266, CVE-2026-0279, CVE-2026-0281 and CVE-2026-0282) have no 10.2 fix; for those, Palo Alto says to upgrade to 11.1 or later." Header changed to "...fixes all 2026 critical and high advisories".
   - Reason: I checked all 46 PAN-OS advisories published in 2026 (CVE5 affected/changes data plus x_affectedList). 12.2.4-h5, 12.1.11-h1, 11.2.16-h4 and 11.1.16-h8 are unaffected by all of them. 10.2.18-h16 is unaffected by every critical and high advisory, but four medium advisories list 10.2 as affected with no 10.2 fix ("Upgrade to 11.1.16, 11.2.13, 12.1.8 or later").
   - Evidence: https://security.paloaltonetworks.com/CVE-2026-0266 ; https://security.paloaltonetworks.com/CVE-2026-0279 ; https://security.paloaltonetworks.com/CVE-2026-0281 ; https://security.paloaltonetworks.com/CVE-2026-0282

2. **Fixed releases table: hotfixes not yet released**
   - Old: the second column listed every CVE-2026-0342/-0343 hotfix as available.
   - New: marked 11.2.13-h7, 11.2.4-h26, 11.1.7-h15, 11.1.4-h41, 10.2.16-h15, 10.2.13-h30 and 10.2.7-h42 as "(due 16 Dec)", with a sentence saying these weren't released at 12 December 2026.
   - Reason: the CVE-2026-0342 and CVE-2026-0343 Product Status tables still show "ETA: 12/16" for these seven hotfixes. Every first-column release and the other hotfixes have no ETA, so they're released.
   - Evidence: https://security.paloaltonetworks.com/CVE-2026-0342 ; https://security.paloaltonetworks.com/CVE-2026-0343

3. **Releases older than 10.2**
   - Old: "Releases older than 10.2 get no fixes. Upgrade to a supported train"
   - New: "Releases older than 10.2 are unsupported, and Palo Alto's advisories say to upgrade them to a supported fixed release"
   - Reason: CVE-2026-0227 (January 2026) did ship a 10.1 fix (10.1.14-h20), so "get no fixes" isn't accurate for all of 2026. The advisories say "All older unsupported PAN-OS versions: Upgrade to a supported fixed version."
   - Evidence: https://security.paloaltonetworks.com/CVE-2026-0227

4. **KEV table "fixed in" note**
   - Old: "shows the first fixed maintenance release for each train"
   - New: "shows one fixed release for each affected train, not every fixed release"
   - Reason: several entries aren't the first fixed release. For example, for CVE-2025-0111 and CVE-2025-0108 the first 11.2 fix is 11.2.4-h4 and the first 10.2 fix is 10.2.7-h24, but the table shows 11.2.5 and 10.2.13-h3. Every listed release is a valid fixed release.
   - Evidence: https://security.paloaltonetworks.com/CVE-2025-0111 ; https://security.paloaltonetworks.com/CVE-2025-0108

5. **CVE-2024-9465 impact**
   - Old: "SQL injection exposing firewall usernames, passwords and API keys"
   - New: "...usernames, password hashes and API keys"
   - Reason: the KEV description says the SQL injection reveals "password hashes, usernames, device configurations, and device API keys". Cleartext passwords come from CVE-2024-9463.
   - Evidence: CISA KEV JSON (CVE-2024-9465); https://security.paloaltonetworks.com/PAN-SA-2024-0010

6. **"Other critical and high" table presented as complete**
   - Old: "Palo Alto isn't aware of malicious exploitation of any of these..." (no scope statement). The intro said the page covers "other critical and high advisories from the past 12 months".
   - New: added "The table lists every critical-rated 2026 PAN-OS advisory and selected high-rated ones. Palo Alto published 17 other high-rated PAN-OS advisories in 2026, besides CVE-2026-0343." The intro now says "the main other critical and high advisories".
   - Reason: the table lists 9 of 26 non-KEV critical and high 2026 PAN-OS advisories. It includes all five critical ones (0310, 0288, 0265, 0264, 0263). The 17 unlisted high ones are 0331, 0329, 0321, 0320, 0319, 0318, 0309, 0287, 0286, 0285, 0284, 0273, 0272, 0262, 0261, 0258 and 0229. All 17 say Palo Alto isn't aware of exploitation, and all are fixed in the first-column releases.
   - Evidence: https://security.paloaltonetworks.com/?product=PAN-OS (list JSON: https://security.paloaltonetworks.com/json/?product=PAN-OS) ; https://security.paloaltonetworks.com/CVE-2026-0229

7. **CVE-2026-0264 condition**
   - Old: "or an untrusted DNS server configured on the firewall"
   - New: "or a compromised, untrusted public DNS server configured on the firewall"
   - Reason: matches the advisory ("The DNS server ... configured on NGFW is a compromised public untrusted IP address").
   - Evidence: https://security.paloaltonetworks.com/CVE-2026-0264

8. **GlobalProtect app advisory frequency**
   - Old: "The app had high-rated advisories almost every month in 2026"
   - New: "...in May, August, September, October and November 2026"
   - Reason: high-rated GlobalProtect app advisories appeared only in May (0251, 0250, 0249), August (0299, 0298, 0297, 0296, 0295), September (0307), October (0315) and November (0324). There were none in January to April, June, July or December.
   - Evidence: https://security.paloaltonetworks.com/json/?product=GlobalProtect%20App

9. **Hardware end-of-life note on 10.2 patching**
   - Old: "The advisories above still list fixes for 10.2, 11.1 and 11.2, so these models can be patched..."
   - New: "The critical and high advisories above still list fixes..." Added: "Four medium-rated 2026 advisories have no 10.2 fix, so the PA-220 and PA-220R stay exposed to them."
   - Reason: same finding as change 1. The PA-220 and PA-220R have 10.2 as their last supported OS.
   - Evidence: as change 1; https://www.paloaltonetworks.com/services/support/end-of-life-announcements/hardware-end-of-life-dates

10. **GlobalProtect 6.1 and 6.0 end of engineering**
    - Old: End of engineering "Ended" for 6.1 and 6.0
    - New: "Ended (31 December 2026 on iOS, Android and ChromeOS)" and "Ended (31 December 2026 in FIPS-CC mode)"
    - Reason: the EoL summary footnotes extend both end of engineering and end of life to 31 December 2026 for these platforms or modes.
    - Evidence: https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary

11. **Prisma Access: other affected advisories**
    - Old: "CVE-2026-0227, CVE-2026-0288 and CVE-2026-0310 also list Prisma Access fixed releases."
    - New: "Many other 2026 PAN-OS advisories also list Prisma Access fixed releases, including CVE-2026-0227..., CVE-2026-0288... and CVE-2026-0310..."
    - Reason: Prisma Access is also listed as affected in 0331, 0329, 0321, 0319 and 0287 (high), and in several medium advisories. The old wording implied only three.
    - Evidence: https://security.paloaltonetworks.com/CVE-2026-0331 ; https://security.paloaltonetworks.com/CVE-2026-0321

## Changes: add-ons-paloalto.md

12. **Frontier Virtual Patching row**
    - Old: "The 2026 PAN-OS advisories say it gave early coverage on PAN-OS 12.2.4 and later"
    - New: "The CVE-2026-0342, CVE-2026-0343 and PHP (CVE-2026-109618) advisories say..."
    - Reason: only these advisories mention Frontier Virtual Patching coverage (0342: 5 December; 0343: 8 December; PHP: Threat ID 543004, 20 October). Most 2026 advisories don't.
    - Evidence: https://security.paloaltonetworks.com/CVE-2026-0342 ; https://security.paloaltonetworks.com/CVE-2026-0343 ; https://security.paloaltonetworks.com/CVE-2026-109618

13. **Strata Cloud Manager row in the subscriptions table**
    - Old: Notes "See below"
    - New: "Best-practice checks are in both tiers. Compliance Center needs Pro. See below"
    - Reason: Palo Alto's Essentials and Pro feature table lists Compliance Center as Pro-only.
    - Evidence: https://docs.paloaltonetworks.com/strata-cloud-manager/activation-and-onboarding/strata-cloud-manager-licenses-and-support

14. **Essentials tier**
    - Old: "no cost for NGFW, software firewall and SASE (Prisma Access) customers... Strata Logging Service is an optional paid add-on, and some features, such as centralised visibility, need it."
    - New: "no cost with NGFW and Prisma Access purchases... Strata Logging Service is an optional add-on, and some features, such as Log Viewer, Command Center and reports, need it."
    - Reason: the docs say Essentials "is free with the purchase of NGFW and Prisma Access". They don't mention software firewalls, which appear only as a product you can buy Pro for. The feature table shows Log Viewer, Command Center, Reports and other dashboards need Essentials plus Strata Logging Service. "Centralised visibility" isn't a listed feature.
    - Evidence: https://docs.paloaltonetworks.com/strata-cloud-manager/activation-and-onboarding/strata-cloud-manager-licenses-and-support ; https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/overview/whats-supported

15. **Pro tier: Premium migration**
    - Old: "Premium customers were moved to Pro at no extra cost."
    - New: "From March 2025, Palo Alto began migrating Premium customers to Strata Cloud Manager Pro in phases, at no additional cost."
    - Reason: the docs say existing customers "will be automatically migrated in phases" from March 2025. They don't say the migration is complete.
    - Evidence: as change 14 (first URL)

16. **Which checks need Pro**
    - Old: "Palo Alto says the features available depend on your licence, and doesn't list which checks need Pro."
    - New: "Palo Alto's Essentials and Pro feature comparison lists best-practice checks in the Zero Trust Posture Center for both tiers. Compliance Center, Config Cleanup, Policy Optimizer, Policy Analyzer and custom posture checks need Pro. Confirm with Palo Alto which of the other features your tier includes."
    - Reason: Palo Alto publishes the comparison. The old sentence was false.
    - Evidence: as change 14 (first URL)

17. **Learn more links (SCM section)**: added [Strata Cloud Manager Licenses](https://docs.paloaltonetworks.com/strata-cloud-manager/activation-and-onboarding/strata-cloud-manager-licenses-and-support), which is the source for changes 13 to 16.

## Confirmed (no change)

### KEV and exploited flaws
- KEV has 17 Palo Alto Networks entries. Six are marked Known ransomware use (CVE-2026-0257, CVE-2024-9474, CVE-2024-0012, CVE-2024-3400, CVE-2020-2021 and CVE-2019-1579). All 17 dateAdded values match the table. Source: CISA KEV JSON.
- Four PAN-OS flaws were added to KEV in 2026: 0300 (6 May), 0257 (29 May), 0322 (14 Oct) and 0342 (10 Dec). Source: KEV JSON.
- CVE-2026-0342 (High, CVSS 4.0 8.3, ATTACKED, published 9 Dec): matches on impact, affected SAML uses, Prisma Access affected, Cloud NGFW not affected, the fixed-release main column and hotfix list, Threat IDs 510056/510059/510060 with content 9183-10399, SSL decryption needed only for management traffic, no protection for the Authentication Portal, and Prisma Access fixes 12.1.10-h7, 11.2.7-h26 and 10.2.10-h46 with default vulnerability profiles. Source: advisory JSON and HTML.
- CVE-2026-0343: High 8.6, not exploited, same fixed releases. Source: advisory.
- PHP2Shell (CVE-2026-109618 and CVE-2026-109619): KEV lists both under vendorProject "PHP Group" (added 26 Oct 2026), and the notes don't mention Palo Alto. Palo Alto's own advisory confirms PAN-OS 10.2 to 12.2 on firewalls and Panorama are affected through the management web interface. It's rated Critical 9.2 with "Active exploitation has been observed targeting the Palo Alto Networks management interface exposed to the internet". Fixed in 12.2.4-h1, 12.1.10-h3, 11.2.16-h1, 11.1.16-h4 and 10.2.18-h13. It lists Prisma Access, GlobalProtect App, Cortex XDR Agent, Cortex Cloud, Prisma SD-WAN and Strata Cloud Manager as unaffected. Unit 42 uses the "PHP2Shell" name and gives the ~.02% of installed base figure, with each customer contacted individually. Sources: KEV JSON; https://security.paloaltonetworks.com/CVE-2026-109618 ; https://unit42.paloaltonetworks.com/cve-2026-109618-cve-2026-109619/
- CVE-2026-0322: High 8.6, very limited exploitation; fixed in 12.2.4, 12.1.10-h2, 11.2.16, 11.1.16-h3 and 10.2.18-h12; Threat IDs 510046/510047 need DP routing and decryption; no workaround. Source: advisory.
- CVE-2026-0257: High 7.8, published 13 May, limited exploit attempts; the cookie settings, certificate workaround and one-time re-authentication match; fixed in 12.1.7, 11.2.12, 11.1.15 and 10.2.18-h6; Prisma Access 10.2.10-h36 and 11.2.7-h13; Panorama and Cloud NGFW not affected. Source: advisory.
- CVE-2026-0300: Critical 9.3, published 2026-05-05T23:00Z (6 May AEST); the conditions, workarounds and Threat ID 510019 (11.1+) match; fixed in 12.1.7, 11.2.12, 11.1.15 and 10.2.18-h6; the timeline shows release dates added from 13 May. Unit 42 confirms CL-STA-1132, attempts from 9 April, RCE a week later, crash-log clearing, AD enumeration with the service account, and EarthWorm and ReverseSocks5. Sources: advisory; https://unit42.paloaltonetworks.com/captive-portal-zero-day/
- Older KEV rows (0111, 0108, 3393, 9474 incl. WildFire, 0012, Expedition 1.2.96/1.2.92, 3400 CVSS 10, 0028, 15944, 2020-2021, 2019-1579): products, impacts and listed fixed releases all appear in each advisory's fixed list. Sources: advisories.
- Earlier campaigns: MidnightEclipse (cron job every minute, configuration copied to a web folder), Palo Alto's note on persistence PoCs, Lunar Peek (18 Nov report, 19 Nov public details, web shells, C2 tools and miners), the February 2025 chain, and Expedition EoL on 31 Dec 2024. Sources: Unit 42 briefs; CVE-2024-3400, CVE-2025-0108 and PAN-SA-2025-0001 advisories.

### Other advisories
- Table rows 0330, 0328, 0310, 0288, 0283, 0265, 0263 and 0227 match on date, rating, score, impact and conditions. 0227 exploit maturity is POC. None is known to be exploited. Source: advisories.
- Brotli CVE-2026-111497: KEV 27 Oct 2026 under Google; affects only 11.2, 12.1 and 12.2 with Brotli inspection and decryption; not the management interface; no known exploitation. NGINX CVE-2026-123633/123007: published 21 Nov; HTTP/2 option only; 10.2 and 11.1 not affected. Source: advisories and KEV.
- GlobalProtect app: Windows and macOS 6.3.3-h16 (6.3.3-1199) and 6.2.8-h15 (6.2.8-1084), and Linux 6.3.3-h15, cover every 2026 app advisory (0249, 0250, 0251, 0267, 0295 to 0299, 0307, 0314, 0315 and 0324). 0251 is POC. None is in KEV. Source: advisories.
- Cortex: 0232 (content 2120), 0230 (8.9.0, 8.7.101-CE, 8.3.102-CE), 0304 (Broker VM 32.0.52) and 0231 (30.0.49) match, including the automatic-upgrade guidance. None is exploited, and none is in KEV. Source: advisories.
- Prisma Access Agent had high-rated advisories every month from May to September 2026. Source: advisory list.
- Prisma SD-WAN 0244 and 0243 (May 2026, High) match: fixed in 6.5.3-b15, 6.4.3-b8 and 6.3.6-b10; 6.1 and 5.6 not affected; IPv6 condition. Source: advisories.

### Guidance and alerts
- Essential Eight: patches for internet-facing network device OSs within 48 hours when the vendor rates a flaw critical or a working exploit exists, at every maturity level. Source: https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model
- The CSP path Products > Assets > All Assets > Remediation Required, tag PAN-SA-2024-0015 and the last-seen timestamp. Source: https://security.paloaltonetworks.com/CVE-2024-0012
- PAN-OS Shield: 12.2.2 and later, off by default, for GlobalProtect firewalls, and an ATP licence isn't strictly required. Source: https://docs.paloaltonetworks.com/ngfw/administration/security-settings/panos-shield
- The admin access best practices (dedicated management network, Permitted IP Addresses, HTTPS and SSH only) match the cited doc.
- ASD "Critical vulnerabilities in PHP" (critical, 21 Oct 2026) doesn't name Palo Alto. ASD "Vulnerabilities are moving quickly, so patch, protect, prevent" (critical, 17 Nov 2026) matches on the 48-hour exploitation, exposure and unsupported-systems points. WA SOC 20260603004 covers CVE-2026-0257. CISA "Critical Vulnerabilities in PHP Require Immediate Patching" is dated 2026/10/21 (read with a fetch agent, because curl is blocked); it doesn't name Palo Alto.

### End of life
- PAN-OS EoL table, including 10.2 extended support to 31 Mar 2027 and the last-supported-OS rule. Source: EoL summary.
- Hardware table, every row (including the PA-5200 11.1 note, PA-5450, PA-400 series and PA-7000). Source: hardware EoL page.
- GlobalProtect 6.3 and 6.2 dates, Cortex XDR agent table including the 7.9.103 CE note, the Cloud Services plugin table, Prisma SD-WAN ION release table and footnotes, and the ION hardware table. Sources: EoL summary; hardware EoL page.

### add-ons-paloalto.md
- These subscription rows match "Subscriptions You Can Use With the Firewall": Threat Prevention, Advanced Threat Prevention, Advanced URL Filtering (URL Filtering no longer sold standalone), WildFire (basic with TP, WF-500 needs WildFire) and Advanced WildFire, DNS Security (needs TP) and Advanced DNS Security, Device Security, SaaS Security Inline (ACE needs it), Enterprise DLP, GlobalProtect Gateway licence, and Strata Logging Service (required or highly recommended for Cortex XDR, Device Security and Prisma Access). Source: https://docs.paloaltonetworks.com/ngfw/administration/subscriptions/all-subscriptions
- Enterprise, Medical and OT Device Security variants exist; Advanced IP Defense blocks attacker infrastructure and direct-to-IP connections; AI Access Security and AutoFocus exist. Sources: paloaltonetworks.com device-security, medical-device-security and security-subscriptions pages; docs.paloaltonetworks.com/ai-access-security.
- ATP Plus and Frontier Virtual Patching were introduced with PAN-OS 12.2. Source: FVP blog.
- Cortex XDR variants (ONE, Pro EP, EP Cloud) and the ITDR, Forensics and Host Insights add-ons; XSIAM tiers (NG-SIEM, Enterprise with one XDR agent per endpoint, Premium with cloud posture, runtime and TI); Cortex Cloud licensing (annual, protected workloads; Runtime includes posture scanning on the same asset). Sources: cortex-docs licence pages (.md versions).
- Prisma Access and Prisma SD-WAN licences include access to SCM. Source: SCM support page. Prisma SD-WAN is licensed by bandwidth and deployment models. Source: https://www.paloaltonetworks.com/sase/sd-wan FAQ.
- SCM: two tiers since October 2024; Essentials replaced AIOps for NGFW Free; Pro includes ADEM and SLS with one-year retention and unlimited storage; AIOps for NGFW Premium end of sale 8 May 2025; supports NGFW (including Software NGFW credits), Prisma Access managed by Panorama or SCM (Panorama-managed means configuration stays in Panorama while SCM monitors), and Prisma SD-WAN; Panorama-managed NGFW monitoring tied to AIOps for NGFW Premium and telemetry. Sources: SCM support, licences and AIOps pages.
- SCM best practices: daily Best Practices dashboard mapped to CIS CSC with PDF and scheduled email; Compliance Center (NIST CSF 2.0); Best Practice Scores, Field Checks and Assessment; the list of checked objects; Config Cleanup (unused objects and policy rules), Policy Optimizer and Policy Analyzer; Feature Adoption and CDSS Adoption. Source: built-in best practices page.
- "Secure the security tools" checklist: replacing the default admin with a single local superuser, MFA via RADIUS or SAML, Admin Role Profiles, administrator activity tracking and system log forwarding (admin best practices doc). Cortex predefined roles (Investigator, Responder, Viewer), copy to create custom roles, SBAC for users and API keys, SAML 2.0 with IdP MFA and conditional access, and console/API IP restrictions. Settings > Configurations > General > Security Settings: approved domains and IP ranges, 1-24 hour session expiry with inactivity logout, Deactivate Inactive User. API keys: Advanced level with replay protection, comment and expiration date. Management Audit Logs can be forwarded. SCM service account secret is shown only once; identity federation with a SAML IdP. Panorama was affected by most 2026 management interface flaws (0322, 0342, 0343, PHP, 0330, 0310, 0265). M-200 and M-600 EoL 15 Feb 2029. Sources: cited Cortex, Common Services and admin docs; advisories; hardware EoL page.
