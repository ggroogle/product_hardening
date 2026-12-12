# Verification 2: reference pages and blocked links

Checked 12 December 2026 against live vendor pages, fetched directly. Scope:
- add-ons-cisco.md, add-ons-microsoft.md and add-ons-paloalto.md
- glossary.md
- the General section of sources.md
- the home page text (index.md and sitefinder.py)
- every link in content/**/*.md that returns 403 to automated checks

`build.py` was not run.

## Link check results

- `check_external_links.py` (content/*.md only): 196 links, 0 broken, 19 returned 403.
- Re-run over content/**/*.md, including products/, using the same `status()` function (script: /tmp/claude-1000/s/042437175325/scratchpad/scripts/allstatus.py): 504 links. 458 returned 200 and 46 returned 403. Nothing else failed.

## Changes

1. **add-ons-cisco.md: Splunk add-on names**
   - Old: "Cisco and community add-ons on Splunkbase cover most of these sources, including the [Cisco Catalyst Add-on](…/app/7538) and the [Webex Add-on](…/app/8365)."
   - New: "Add-ons on Splunkbase from Cisco and Splunk cover most of these sources, including the [Cisco Enterprise Networking Add-on for Splunk](…/app/7538) and the [Webex Add-on for Splunk](…/app/8365)."
   - Reason: Splunkbase app 7538 is now called "Cisco Enterprise Networking Add-on for Splunk" (publisher Cisco Systems, Inc.). App 8365 is "Webex Add-on for Splunk", published by Splunk Field Solutions, not by Cisco or the community.
   - Evidence: https://splunkbase.splunk.com/app/7538 · https://splunkbase.splunk.com/app/8365
2. **add-ons-cisco.md: Secure Network Analytics flow sources**
   - Old: "…NetFlow, IPFIX and Encrypted Traffic Analytics records from Catalyst and Meraki MS switches."
   - New: "…NetFlow, IPFIX and Encrypted Traffic Analytics records from Catalyst switches. In Meraki Dashboard, only the MS390 and Catalyst switches export flows, and only the MS390 and Catalyst 9300 export Encrypted Traffic Analytics."
   - Reason: Meraki documents flow export only for the MS390 and Catalyst models. Only the MS390 and 9300 export ETA. Classic MS switches aren't listed.
   - Evidence: https://documentation.meraki.com/MS/Monitoring_and_Reporting/MS_NetFlow_and_Encrypted_Traffic_Analytics
3. **add-ons-cisco.md: Secure Email Threat Defense**
   - Old: "It scans inbound, outbound and internal Microsoft 365 mail through the Microsoft Graph API, alongside or instead of an email gateway. Its gateway mode also supports Google Workspace and on-premises Exchange."
   - New: "Its Essentials tier uses journaling and Microsoft APIs to detect threats in inbound and internal Microsoft 365 mail (outbound for visibility only) and remediate them, alongside or instead of an email gateway. Its Advantage tier sits in the mail flow, inspects mail before delivery, and supports any mail server, including Microsoft 365, Google Workspace and on-premises Exchange."
   - Reason: the current data sheet has two tiers. Essentials uses journaling plus Microsoft APIs, and covers outbound mail for visibility only. Advantage is the gateway deployment. The data sheet doesn't mention the Graph API.
   - Evidence: https://www.cisco.com/c/en/us/products/collateral/security/cloud-email-security/secure-email-threat-defense-ds.html
4. **add-ons-microsoft.md: emergency access accounts** (Secure the security tools)
   - Old: "…Exclude them from Conditional Access policies that block sign-in, store the credentials securely…"
   - New: "…Give them Global Administrator as a permanent active assignment, not eligible. Exclude them from Conditional Access policies that block or restrict sign-in, store the credentials securely…"
   - Reason: Microsoft says to make the emergency accounts' Global Administrator assignment permanent active in PIM. Without this, the previous item ("make admin roles eligible, not permanent") could be applied to them too. The CA exclusion covers policies that "block or restrict" sign-in.
   - Evidence: https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access
5. **glossary.md: Cortex XDR / XSIAM**
   - Old: "Palo Alto Networks' endpoint detection and response (XDR) and security operations (XSIAM) platforms."
   - New: "Palo Alto Networks' extended detection and response platform, built on its endpoint agent (XDR), and its security operations platform (XSIAM)."
   - Reason: XDR stands for extended detection and response, not endpoint detection and response.
   - Evidence: https://cortex-docs.paloaltonetworks.com/cortex-xdr/learn-about-cortex-xdr/cortex-xdr-license-plan
6. **glossary.md: SCuBA**
   - Change: added "and Google Workspace".
   - Reason: SCuBA publishes baselines for both (ScubaGear and ScubaGoggles).
   - Evidence: https://www.cisa.gov/resources-tools/services/secure-cloud-business-applications-scuba-project
7. **glossary.md: Strata Cloud Manager**
   - Change: added "and Prisma SD-WAN".
   - Reason: SCM supports NGFW, Prisma Access and Prisma SD-WAN.
   - Evidence: https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/overview/whats-supported
8. **products/cisco-catalyst-standalone.md, lines 20 and 56 (link URL only)**
   - Old: `https://www.cisco.com/c/en/us/about/security-center/ios-xe-integrity-assurance.html`
   - New: `https://sec.cloudapps.cisco.com/security/center/resources/ios_xe_integrity_assurance.html`
   - Reason: the old URL returns 301, then 302 via tools.cisco.com, before reaching this URL. The new URL returns 200 and the page is "Cisco IOS XE Software Integrity Assurance".
   - Evidence: the new URL itself.
9. **products/cisco-email-gateway.md, line 56 (link text only)**
   - Old: "Configuration Best Practices for CES/ESA (TechNote 210890)"
   - New: "Configure Cloud Gateway Gold Configuration (TechNote 210890)"
   - Reason: Cisco has renamed the document. The URL is unchanged, and the content is still the CES/ESA gold configuration (best practices).
   - Evidence: https://cisco.com/c/en/us/support/docs/security/cloud-email-security/210890-Configuration-Best-Practices-for-CES-ESA.html

## 403 links (46) and results

Each link was opened with a web fetch tool, which got through where curl got 403. "OK" means the page loads and its title matches the link text.

| # | URL | Where | Result |
|---|---|---|---|
| 1 | cisco.com …/221232-configure-ise-3-3-native-multi-factor-au.html | add-ons-cisco 34 | OK. "Configure ISE 3.3 Native Multifactor Authentication with Duo". Confirms Patch 1, TACACS+ and VPN, push and phone call |
| 2 | cisco.com …/solution-overview-nx-os-live-protect.html | add-ons-cisco 68 | OK. NX-OS Live Protect solution overview: N9300, N9200 (≥24 GB), Smart Switches, N9400; 10.6(1)F; Essentials or higher; CLI/API and Nexus Dashboard |
| 3 | cisco.com …/cisco-catalyst-center-release-notes-3-3-x.html | add-ons-cisco 68 | OK. "Release Notes for Cisco Catalyst Center, Release 3.3.1". Live Protect is a 3.3.1 feature |
| 4 | cisco.com/c/en/us/support/security/stealthwatch/series.html | add-ons-cisco 94 | OK. "Cisco Secure Network Analytics" |
| 5 | cisco.com/site/…/secure-workload/index.html | add-ons-cisco 100 | OK. "Cisco Secure Workload" (zero trust microsegmentation) |
| 6 | cisco.com/site/…/hypershield/index.html | add-ons-cisco 106 | OK. "Cisco Hypershield": stateful L3/L4 on N9300 Smart Switches, Cisco Cloud Control |
| 7 | cisco.com …/Cisco-Hypershield-Release-notes.html | add-ons-cisco 106 | OK. "Hypershield - Release notes" (v10.0.0): DPU enforcement on Smart Switches |
| 8 | cisco.com/site/…/secure-access/index.html | add-ons-cisco 112 | OK. "Cisco Secure Access": SSE, ZTNA, VPNaaS |
| 9 | cisco.com …/secure-email-threat-defense-ds.html | add-ons-cisco 118 | OK. "Cisco Secure Email Threat Defense Data Sheet". Content led to change 3 |
| 10 | cisco.com …/xdr-ds.html | add-ons-cisco 124 | OK. "Cisco XDR Data Sheet": endpoint, network, firewall, email, identity, DNS |
| 11 | cisa.gov/known-exploited-vulnerabilities-catalog | current-threats-cisco 9; current-threats-microsoft 9, 243; sources 27; cisco-email-gateway 56 | OK. "Known Exploited Vulnerabilities Catalog" |
| 12 | cisco.com …/cisco-sa-hardening-nxosw1-cWzSbtR.html | current-threats-cisco 50 | OK. "Cisco NX-OS Software Security Hardening Release: October 2026" (7 Oct 2026) |
| 13 | cisco.com …/cisco-sa-cimc-auth-bypass-AgG2BxTn.html | current-threats-cisco 60 | OK. CIMC Authentication Bypass (1 Apr 2026) |
| 14 | cisa.gov …/ed-25-03-identify-and-mitigate-potential-compromise-cisco-devices | current-threats-cisco 85; cisco-firewall 58 | OK. "ED 25-03: Identify and Mitigate Potential Compromise of Cisco Devices" |
| 15 | cisco.com …/cisco-sa-hardening-esa-dfCrfXkm.html | current-threats-cisco 105; cisco-email-gateway 56 | OK. "…Security Hardening Release: September 2026". SEWM fixes 16.5.0-429 and 15.5.5-006 confirmed |
| 16 | cisco.com …/cisco-sa-cucm-ssh-m4UBdpE7.html | current-threats-cisco 131 | OK. Unified CM Static SSH Credentials (2 Jul 2025) |
| 17 | cisa.gov …/ed-25-02-mitigate-microsoft-exchange-vulnerability | current-threats-microsoft 132 | OK. "ED 25-02: Mitigate Microsoft Exchange Vulnerability" |
| 18 | cisa.gov …/2026/10/21/critical-vulnerabilities-php-require-immediate-patching | current-threats-paloalto 173 | OK. "Critical Vulnerabilities in PHP Require Immediate Patching" (CVE-2026-109618/109619) |
| 19 | cisco.com …/220380-cisco-guide-to-harden-cisco-unified-bord.html | cisco-calling-edge 57 | OK. Title matches |
| 20 | cisco.com …/exwy_b_cisco-expressway-administrator-guide-x155.html | cisco-calling-edge 57 | OK. "Cisco Expressway Administrator Guide (X15.5)" |
| 21 | cisco.com …/b_cisco_catalyst_center_security_best_practices_guide.html | cisco-catalyst-center 53 | OK. "Cisco Catalyst Center Security Best Practices Guide" |
| 22 | cisco.com …/cisco-catalyst-center-admin-guide-3-3-x.html | cisco-catalyst-center 53 | OK. "Cisco Catalyst Center Administrator Guide, Release 3.3.x" |
| 23 | cisco.com/c/en/us/about/security-center/ios-xe-integrity-assurance.html | cisco-catalyst-standalone 20, 56 | **Fixed** (change 8). Redirected twice; now points to the final sec.cloudapps URL |
| 24 | cisco.com …/cucm_b_security-guide-release-15.html | cisco-dedicated-instance 57; cisco-unified-cm 56 | OK. Title matches |
| 25 | cisco.com …/eos-eol-notice-c51-742450.html | cisco-email-gateway 21 | OK. x90 EoS/EoL notice: ESA/SMA last support 30 Sep 2025, matching the guide |
| 26 | cisco.com …/210890-Configuration-Best-Practices-for-CES-ESA.html | cisco-email-gateway 56 | **Link text fixed** (change 9). Page now titled "Configure Cloud Gateway Gold Configuration" |
| 27 | cisco.com …/cisco-secure-firewall-threat-defense-hardening-guide-v10.html | cisco-firewall 58; cisco-remote-access-vpn 56 | OK. Version 10.0 |
| 28 | cisco.com …/cisco-secure-firewall-management-center-hardening-guide-v10.html | cisco-firewall 58 | OK. Version 10.0 |
| 29 | media.defense.gov …/CTR_CISCO_FIREPOWER_HARDENING_GUIDE.PDF | cisco-firewall 58 | **Blocked even to the web fetch tool (403, Akamai).** Search results list this exact URL as "CTR CISCO FIREPOWER HARDENING GUIDE", and NSA's 2 Aug 2023 press release points to it. Likely fine, but check by hand in a browser |
| 30 | cisco.com …/nd/4x/articles-431/configuring-users-and-security.html | cisco-nexus-dashboard 51 | OK. Release 4.3.1 |
| 31 | cisco.com …/nd/4x/articles-431/managing-certificates.html | cisco-nexus-dashboard 51 | OK. Release 4.3.1 |
| 32 | cisco.com …/whitepapers/cisco-aci-hardening.html | cisco-nexus-dashboard 51 | OK. "Cisco ACI Hardening" |
| 33 | cisa.gov/eviction-strategies-tool/info-countermeasures/CM0148 | cisco-nexus-standalone 34 | OK. "Disable Cisco Open NX-OS Guest Shell (CM0148)" |
| 34 | cisco.com …/nexus-9000-series-nx-os-security-configuration-guide-release-106x.html | cisco-nexus-standalone 51 | OK. Release 10.6(x) |
| 35 | cisco.com …/nexus-9000-series-switches/products-release-notes-list.html | cisco-nexus-standalone 51 | OK. Includes the Live Protect Shield release notes |
| 36 | cisco.com …/221806-password-spray-attacks-impacting-custome.html | cisco-remote-access-vpn 56 | OK. Title matches |
| 37 | cisco.com …/221880-implement-hardening-measures-for-secure.html | cisco-remote-access-vpn 56 | OK. Title matches |
| 38 | cisco.com …/compute-security-hardening-guide-standalone-wp.html | cisco-ucs 52 | OK. Title matches ("… White Paper") |
| 39 | cisco.com …/compute-intersight-hardening-guide-wp.html | cisco-ucs 52 | OK. Title matches ("… White Paper") |
| 40 | cisco.com …/compute-ucs-manager-hardening-guide.html | cisco-ucs 52 | OK. Title matches |
| 41 | cisco.com/c/dam/…/PA/overview/15x/clbpa15x.pdf | cisco-unified-cm 56 | OK. PDF loads: "Preferred Architecture for Cisco Collaboration Release 15 On-Premises Deployments, Design Overview" (Nov 2024) |
| 42 | cisco.com/c/dam/…/roomos-2602/api-reference-guide-roomos-2602.pdf | cisco-video-devices 50 | OK. The 20 MB PDF loads (too large to parse). Cisco's command reference list gives this exact path as "Cisco Board, Desk, and Room Series API Reference Guide (RoomOS 26.2)" |
| 43 | cisco.com …/220375-use-secure-web-appliance-best-practices.html | cisco-web-appliance 51 | OK. "Use Secure Web Appliance Best Practices" |
| 44 | cisco.com …/swa-userguide-16-0.html | cisco-web-appliance 51 | OK. "User Guide for AsyncOS 16.0 for Cisco Secure Web Appliance (General Deployment)" |
| 45 | live.paloaltonetworks.com/t5/Customer-Resources/Support-PAN-OS-Software-Release-Guidance/ta-p/258304 | paloalto-ngfw 18, 63 | **Unresolved.** It returns 403 to the web fetch tool too (LIVEcommunity bot protection), and with lower-case path segments. It can't be confirmed automatically, so check it by hand in a browser |
| 46 | cisa.gov/…/secure-cloud-business-applications-scuba-project | sources 28 | OK. "Secure Cloud Business Applications (SCuBA)" |

## Confirmed (no change)

### add-ons-cisco.md
- **Duo and ISE.** ISE 3.3 Patch 1 native Duo for TACACS+ and VPN (push and phone call). The Duo for ISE doc covers VPN and TACACS+.
- **Live Protect.**
  - NX-OS: platforms, 10.6(1)F, Essentials or higher, CLI/API and Nexus Dashboard.
  - Meraki: Cloud Config, early access/beta, Essentials entitlement, C9350/C9550 on 26.2.1+, Monitoring/Enforcing modes.
  - Catalyst Center: 3.3.1 adds Live Protect with Monitor and Enforce modes.
- **Hypershield, Secure Workload, Secure Access, XDR.** As described.
- **Pro Pack.** Hybrid Data Security, Bring Your Own Main Key and custom security settings, per help.webex.com np3c1rm.
- **Extended Security Pack.** Talos ClamAV malware scanning (help.webex.com yr6g4bb). Cloudlock DLP is from the Control Hub ESP data sheet.
- **Backup Assure.** Every claim is on backupassure.io:
  - Legal name "Backup Assure Pty. Ltd." (ABN 14 677 374 597, on the /privacy page); "built in Melbourne, Australia" (/about).
  - Data#3 listed as a distribution partner (home page).
  - OVA virtual appliance; "validates every backup using application-aware checks"; "Know your backups will actually restore" (/products).
  - Platforms: Catalyst Center, ISE, ACI (APIC), CUCM, Unity, UCCX, FMC and Nexus Dashboard (home page).
  - It's labelled third-party in the table, the heading and a note.
- **Secure the security tools checklist.** Generic and accurate. Nothing to change.

### add-ons-microsoft.md
- **Entra licensing (live page, updated 17 Nov 2026):**
  - P1 in M365 E3/E5/E7/F1/F3, Business Premium and EMS E3.
  - P2 in E5/E7, Defender Suite (formerly M365 E5 Security) and EMS E5.
  - Entra Suite contents, its P1 prerequisite and its inclusion in E7.
  - Custom roles need P1. P1 covers Connect Health and SSPR writeback.
  - Who needs P2 or ID Governance for PIM.
  - Access reviews need ID Governance.
  - CA and PIM lapse behaviour. Entra Connect is free.
- **July 2026 packaging page:**
  - E3 and O365 E3 gain Defender for Office P1.
  - E3 gains Intune Plan 2, Remote Help and Advanced Analytics.
  - E5 adds EPM, Cloud PKI, Enterprise App Management and Security Copilot.
  - Prices take effect 1 July 2026; rollout complete by 1 August 2026.
- **Defender service description:**
  - Defender for Business: up to 300 users; Business Servers add-on capped at 60.
  - DfE P1 in E3; P2 in E5, Windows E5 and Defender Suite.
  - MDO P1/P2 licences and feature split.
  - MDO licensing terms (shared mailboxes, SPO/ODB/Teams, Safe Links).
  - MDI includes "Defender for Identity for Users".
  - MDCA is in Purview Suite.
- **Sentinel billing:** commitment tiers start at 100 GB/day; lower only every 31 days; 90 days free retention; data lake meters; free sources (including Entra ID Protection alerts); paid raw logs; 31-day 10 GB/day trial.
- **Sentinel portal move:** the Azure portal retires after 31 March 2027. Moving to Defender costs nothing extra, even without E5.
- **Purview Audit:** Standard is on by default with 180 days. Premium keeps Entra ID, Exchange, OneDrive and SharePoint records for one year, and adds retention policies, intelligent insights and higher API bandwidth. Ten-year retention is a per-user add-on.
- **Secure Score:** up to 10 points per action with partial scoring; the security-defaults recommendations; "Resolved through alternative mitigation"; role permissions; URBAC Exposure Management (read) and (manage).
- **Secure the security tools checklist:** Sentinel Responder/Contributor at resource-group scope. The Entra Connect hardening matches Microsoft's list: control plane (Tier 0), restrict admin, deny NTLM, disable soft match and hard match takeover.

### add-ons-paloalto.md
- **Firewall subscriptions** (TechDocs "Subscriptions you can use with the firewall"): URL Filtering isn't sold standalone; basic WildFire comes with TP; DNS Security needs TP; ADNS detects hijacked and misconfigured domains; SaaS Inline is required for ACE; Enterprise DLP; GlobalProtect Gateway licence per gateway for HIP and other features.
- **CDSS page:** Advanced IP Defense, and Enterprise, Medical and OT Device Security.
- **Frontier Virtual Patching:** ATP Plus, PAN-OS 12.2.
- **PAN-OS Shield:** 12.2.2+, off by default; ATP not required; app-only content works; GlobalProtect management-plane control traffic.
- **Cortex licences:**
  - Cortex XDR variants: ONE, Pro EP, EP Cloud; add-ons ITDR, Forensics, Host Insights.
  - XSIAM tiers: NG-SIEM, Enterprise, Premium. Enterprise Plus also exists for existing customers only; it's omitted, which is acceptable.
  - Cortex Cloud plans: annual, by protected workloads; Runtime includes posture scanning.
- **Strata Cloud Manager:**
  - Licences: Essentials free with NGFW/Prisma Access; Pro includes SLS with one-year retention and unlimited storage; AIOps Premium end of sale 8 May 2025; phased migration from March 2025; Essentials needs SLS for Log Viewer, Command Center and Reports.
  - Supported products and the Panorama-managed Prisma Access behaviour; AIOps for NGFW Premium for Panorama-managed firewalls.
  - Built-in best practices: daily CIS-mapped report, PDF and email; Compliance Center (NIST CSF 2.0); Scores, Field Checks and Assessment; Config Cleanup, Policy Optimizer and Policy Analyzer; Feature and CDSS Adoption.
- **Secure the security tools checklist:**
  - Cortex XDR path Settings > Configurations > General > Security Settings; 1–24 h session expiry; inactivity logout; approved IPs and domains; inactive-user deactivation.
  - API key Advanced level (replay protection), expiry and comment.
  - M-200/M-600 EoL 15 Feb 2029.
- **Previous pass:** review/verify-paloalto-threats-subscriptions.md also verified the advisory-dependent rows the same day. They weren't re-checked line by line.

### glossary.md
- All 78 definitions read. Current names are correct: Entra ID (formerly Azure AD), App Control for Business (formerly WDAC), Cortex Cloud (formerly Prisma Cloud), Prisma SD-WAN (formerly CloudGenix), Defender XDR, Purview and Secure Firewall Threat Defense.
- Catalyst Center appears only as "Catalyst Center" (no "DNA Center" anywhere in the glossary).
- Only the three definitions listed under Changes needed fixing.

### sources.md General section
All 8 links resolve to the page their title names:
- cyber.gov.au: "Essential Eight" (200 via curl)
- ASD's Blueprint for Secure Cloud
- Cisco Security Advisories
- Cisco Software Checker: a JS app at Cisco's documented URL, page title "Cisco Security", 200
- MSRC: "Security Update Guide"
- Palo Alto Networks Security Advisories
- CISA KEV
- CISA SCuBA

### Home page (index.md, sitefinder.py)
- The lede ("Practical checklists to secure your Cisco, Microsoft and Palo Alto Networks environments, organised by Data#3 practice.") is accurate.
- Every placeholder example is findable:
  - GlobalProtect: products/paloalto-globalprotect.md
  - LAPS: glossary and Windows pages
  - CVE-2024-3400: current-threats-paloalto.md
- The count "990 controls" is generated, not hard-coded.
- The meta description ("based on vendor and Australian Government guidance") isn't visible on the page. It's true, although the guide also cites CISA and NSA. Left as is.

## Unresolved

1. **LIVEcommunity "Support PAN-OS Software Release Guidance"** (products/paloalto-ngfw.md lines 18 and 63). It returns 403 to every automated client. Open it in a browser to confirm it still loads at ta-p/258304.
2. **NSA Cisco Firepower Hardening Guide PDF** (products/cisco-firewall.md line 58). It returns 403 to every automated client. Search results and NSA's press release confirm the URL. Confirm in a browser.
3. **Hypershield models in add-ons-cisco.md** ("N9324C-SE1U and N9348Y2C6D-SE1U"). Neither the release notes nor the product page names these models; they come from the earlier findings (review/findings-products.md). Confirm against the N9300 Smart Switch data sheet, or drop the model numbers.
4. **check_external_links.py only scans content/*.md, not content/products/*.md.** Change `CONTENT.glob("*.md")` to `CONTENT.rglob("*.md")` so product pages are checked too. Not changed here.
