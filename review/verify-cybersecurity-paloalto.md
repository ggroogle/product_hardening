# Verification log: cybersecurity-paloalto.md

Checked on 2026-12-12 against: the live CISA KEV JSON feed (dateReleased 2026-12-11), Palo Alto advisory JSON (security.paloaltonetworks.com/json/CVE-…), the PAN-OS Administrator's Guide PDF (Last Revised 25 Sep 2026), the Panorama Administrator's Guide PDF (10 Apr 2026), the GlobalProtect Administrator's Guide PDF (11 Mar 2026), the Internet Gateway BP PDF (9 Sep 2025), the DoS and Zone Protection BP PDF (20 Jul 2026), the Panorama BP PDF, the Administrative Access Best Practices HTML pages, the Palo Alto EoL summary and hardware EoL pages, the Strata Cloud Manager and Common Services TechDocs, and the ASD Essential Eight maturity model. File edited: `guide/content/cybersecurity-paloalto.md`. I didn't change any headings, anchors, front matter or internal links.

## Changes (13)

1. **NGFW > Patch and lifecycle, EoL bullet**
   - Old: "PAN-OS 10.1 and earlier are past end of life."
   - New: "PAN-OS 11.0, 10.1 and earlier are past end of life."
   - Reason: PAN-OS 11.0 reached end of life on 17 November 2024. The old wording implied it was still supported.
   - Evidence: https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary

2. **NGFW > Patch and lifecycle, hardware bullet**
   - Old: "31 January 2028 for the PA-220, 31 August 2028 …"
   - New: "31 January 2028 for the PA-220 (31 January 2030 for the PA-220R), 31 August 2028 …"
   - Reason: The bullet names the PA-220R but gave only the PA-220 date. The PA-220R's hardware EoL is 31 Jan 2030, with PAN-OS 10.2 extended support until then.
   - Evidence: https://www.paloaltonetworks.com/services/support/end-of-life-announcements/hardware-end-of-life-dates

3. **NGFW > Harden, master key**
   - Old: "From PAN-OS 12.2.2, commits stop 60 days after the firewall detects the default key."
   - New: "From PAN-OS 12.2.2, commits fail once a grace period (60 days by default) ends after the firewall detects the default key."
   - Reason: The grace period can be set from 60 to 120 days. 60 is only the default.
   - Evidence: https://docs.paloaltonetworks.com/ngfw/administration/certificate-management/master-key-encryption/configure-master-key/configure-the-master-key-panorama-and-pan-os and the Panorama Admin Guide, "Default Master Key Replacement"

4. **NGFW > Harden, HA1 encryption**
   - Old: "Palo Alto describes it as the way to secure the link when the peers aren't directly connected."
   - New: "Palo Alto says this is typically used to secure the link when the peers aren't directly connected."
   - Reason: The guide says "This is typically used to secure the link if the two firewalls are not directly connected". The old wording overstated it.
   - Evidence: PAN-OS Administrator's Guide (Configure Active/Passive HA, HA1 Encryption Enabled step) https://docs.paloaltonetworks.com/content/dam/techdocs/en_US/pdf/ngfw/ngfw-administration.pdf

5. **NGFW > Harden, credential phishing**
   - Old: "for malicious and high-risk URL categories"
   - New: "for known-bad URL categories such as phishing and malware"
   - Reason: The Internet Gateway BP says to block Site Access and User Credential Submission for known-bad categories (malware, command-and-control, phishing, ransomware and so on). For risk categories it says to alert first, then block. It doesn't say to block "high-risk".
   - Evidence: https://docs.paloaltonetworks.com/content/dam/techdocs/en_US/pdf/best-practices/internet-gateway-best-practices/internet-gateway-best-practices.pdf (URL Filtering best practices)

6. **NGFW > Lock down administration, Interface Mgmt bullet**
   - Old: "Turn off Response Pages on interfaces in untrusted zones, and don't expose the User-ID Authentication Portal to them."
   - New: "… don't expose the User-ID Authentication Portal to them, and disable the portal if you don't use it."
   - Reason: Added the advisory's second mitigation, which the bullet left out (an omission fix).
   - Evidence: https://security.paloaltonetworks.com/CVE-2026-0300 (Workarounds: "Disable User-ID Authentication Portal if not required")

7. **Panorama > Harden, migration push**
   - Old: "**Remove local configuration …** Push with Merge with Candidate Config, … so local settings not in Panorama are deleted."
   - New: "**Override local configuration …** Push with Merge with Device Candidate Config, … so Panorama's template values overwrite conflicting local settings."
   - Reason: The option is named "Merge with Device Candidate Config". The guide says the push "overwrites any local Network and Device settings" and that Force Template Values overwrites local settings "in the event of conflicting values". It says nothing about deleting them.
   - Evidence: Panorama Administrator's Guide, Transition a Firewall to Panorama Management, Step 6 https://docs.paloaltonetworks.com/content/dam/techdocs/en_US/pdf/panorama/panorama-administration.pdf

8. **Subscriptions table, Strata Cloud Manager row**
   - Old: "Strata Cloud Manager Essentials (included with NGFW) or Pro; AIOps for NGFW"
   - New: "Strata Cloud Manager Essentials (free with NGFW) or Pro (these replace AIOps for NGFW)"
   - Reason: AIOps for NGFW Free and Premium are legacy licences. Premium reached end of sale on 8 May 2025, and both map to Essentials or Pro. Essentials is "free with the purchase of NGFW and Prisma Access".
   - Evidence: https://docs.paloaltonetworks.com/strata-cloud-manager/activation-and-onboarding/strata-cloud-manager-licenses-and-support

9. **Subscriptions table, GlobalProtect row**
   - Old: "IPv6 connections"
   - New: "IPv6 on external gateways"
   - Reason: The licence is needed only for IPv6 on external gateways. Internal-gateway IPv6 hasn't needed it since app 4.1.3.
   - Evidence: https://docs.paloaltonetworks.com/globalprotect/activation-and-onboarding/your-globalprotect-license

10. **GlobalProtect > Patch and exposure, first bullet**
    - Old: "**Patch GlobalProtect flaws on your firewalls within 48 hours.**"
    - New: "**Patch critical or exploited GlobalProtect flaws on your firewalls within 48 hours.**"
    - Reason: The bullet is mapped to Essential Eight "patch operating systems", whose 48-hour rule applies only to vulnerabilities the vendor rates critical or that have working exploits. Others get two weeks.
    - Evidence: https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model

11–13. **"Most attacked" (at-a-glance GlobalProtect row, GlobalProtect intro, GlobalProtect warning title)**
    - Old: "it is the most attacked Palo Alto service" / "which makes them the most attacked Palo Alto service" / "**GlobalProtect is the most attacked Palo Alto service.**"
    - New: "one of the most attacked Palo Alto services" (in all three places)
    - Reason: No source supports this superlative. The KEV feed lists at least as many exploited PAN-OS management interface flaws (CVE-2017-15944, CVE-2024-0012, CVE-2024-9474, CVE-2025-0108, CVE-2025-0111, CVE-2026-0322) as GlobalProtect ones (CVE-2019-1579, CVE-2024-3400, CVE-2026-0257).
    - Evidence: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json

## Confirmed claims

- KEV: four PAN-OS CVEs were added in 2026: CVE-2026-0300 (6 May, Auth Portal out-of-bounds write, unauthenticated root code execution), CVE-2026-0257 (29 May, GlobalProtect auth bypass, ransomware use "Known"), CVE-2026-0322 (14 Oct, management interface code injection) and CVE-2026-0342 (10 Dec, SAML improper signature verification). Source: KEV JSON.
- KEV marks CVE-2024-3400 (GlobalProtect command injection) and CVE-2024-0012 with CVE-2024-9474 (the chained management interface flaws) as used in ransomware campaigns ("Known"). Source: KEV JSON.
- CVE-2026-0257 is triggered by authentication override cookies. Its workarounds are a dedicated cookie certificate (don't reuse the portal or gateway certificate) or disabling the cookies. Source: https://security.paloaltonetworks.com/CVE-2026-0257
- CVE-2026-0342 is a DoS/SSRF in SAML that hits GlobalProtect, the management interface (firewall and Panorama), Captive Portal and Authentication policy. Repeated attempts reboot the firewall into maintenance mode. Source: https://security.paloaltonetworks.com/CVE-2026-0342
- The CVE-2026-0322 advisory says restricting management access to trusted internal IPs minimises risk, and that Panorama is affected. Source: https://security.paloaltonetworks.com/CVE-2026-0322
- The CVE-2026-0300 advisory says to disable Response Pages on untrusted-zone interfaces and restrict the Auth Portal to trusted zones. Source: https://security.paloaltonetworks.com/CVE-2026-0300
- PAN-OS EoL dates: 10.2 extended to 31 Mar 2027; 11.1 and 11.2 extended to 31 Aug 2027; 12.1 to 28 Aug 2029; 12.2 to 30 Jul 2030. Source: EoL summary.
- Hardware: PA-220/220R last OS 10.2 (PA-220 EoL 31 Jan 2028); PA-800 and PA-3200 last OS 11.1 (EoL 31 Aug 2029 and 31 Aug 2028); PA-5200 last OS 11.2 (EoL 31 Aug 2028); M-500 EoL 28 Feb 2025; M-200/M-600 last OS 11.2, EoL 15 Feb 2029, replaced by M-300/M-700. Source: hardware EoL page.
- GlobalProtect app: 6.0 and 6.1 EoL 31 Dec 2025, with 6.0 FIPS-CC and 6.1 iOS/Android/ChromeOS extended to 31 Dec 2026; 6.2 EoL 30 Jun 2027. Source: EoL summary.
- A daily System log warning starts 30 days before a licence expires. Source: PAN-OS Admin Guide, "What Happens When Licenses Expire?"
- You can't update PAN-OS without a valid Support licence. Source: PAN-OS Admin Guide, Activate your Support license.
- Threat Prevention includes built-in EDLs. Advanced Threat Prevention adds inline cloud detection of evasive and unknown C2. URL Filtering is no longer sold standalone. Basic WildFire is included with Threat Prevention. Advanced WildFire uses Intelligent Run-time Memory Analysis. DNS Security needs Threat Prevention. Advanced DNS Security detects hijacked and misconfigured domains. GlobalProtect portals and gateways without HIP checks need no licence. Source: https://docs.paloaltonetworks.com/ngfw/administration/subscriptions/all-subscriptions
- SCM Pro includes Strata Logging Service with one year of retention. Built-in best practices give scores, failed checks, field-level checks, and rulebase, profile and authentication checks. Sources: SCM licences page and https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/overview/built-in-best-practices
- Admin auth supports local, SSH key, certificate, SAML, RADIUS, TACACS+, LDAP and Kerberos. MFA for the web interface is RADIUS and SAML only. SAML can't be used for the CLI. Sources: Administrative Authentication page; https://docs.paloaltonetworks.com/ngfw/administration/authentication/authentication-types/multi-factor-authentication ; PAN-OS SAML docs.
- GlobalProtect MFA works through RADIUS and SAML only. Source: MFA page above.
- Admin Access BP covers all of these: bastion host; routing MGT traffic through a DP port with a Vulnerability Protection profile; allowing only HTTPS and SSH (no HTTP or Telnet); Permitted IPs limited to the bastion and management network; replacing `admin` with a Dynamic Superuser and storing it as the only local account; MFA through RADIUS or SAML; Idle Timeout, Failed Attempts, Lockout Time and API Key Lifetime; Admin Activity Tracking; Commit Description; TLSv1.2 minimum; enterprise CA certificate; maintenance actions (remove leavers from groups and Permitted IPs); monitoring for unusual logins, new accounts and unscheduled commits; Dashboard login activity indicators. Source: Plan/Deploy/Maintain pages under https://docs.paloaltonetworks.com/best-practices/10-1/administrative-access-best-practices
- Custom Admin Role profiles don't pick up new features automatically. Source: PAN-OS and Panorama admin role docs.
- Expire all API Keys revokes keys. Minimum Password Complexity is set in Device > Setup > Management. Management certificate digest should be sha256 or higher. The SSL/TLS Service Profile is selected under General Settings. Source: PAN-OS Admin Guide.
- Master key: Device > Master Key and Diagnostics; Lifetime two years or less; on expiry the device reboots into maintenance mode and needs a factory reset. Source: master key page.
- HA key export path and HA1 Encryption Enabled. Source: PAN-OS Admin Guide.
- Export named configuration snapshot, and "Palo Alto Networks recommends that you back up any important configuration to a host external to the firewall". Source: PAN-OS Admin Guide, "Save and Export Firewall Configurations".
- A Log Forwarding profile named `default` is auto-selected for new rules and zones. Syslog over SSL supports only TLSv1.2. Admin Activity audit logs go only to syslog and aren't stored locally. GlobalProtect authentication events stay in System logs. Source: PAN-OS Admin Guide.
- Internet Gateway BP covers these: the `Palo Alto Networks - Known malicious IP addresses` EDL deny rules (inbound and outbound, with logging); a security profile group named `default`; `application-default`; Policy Optimizer; Log at Session End on `interzone-default`; decrypt everything except financial-services, health-and-medicine and government; credential phishing protection with User-ID credential detection. Source: Internet Gateway BP PDF.
- DoS BP: a dedicated DDoS device in front of the firewall, Zone Protection per zone, and classified DoS Protection for critical servers. Source: DoS and Zone Protection BP PDF.
- Panorama: Scheduled Config Export (daily; Panorama and all firewall running configs; SCP or FTP; not synced between HA peers); master key deployment (commit pending changes first, disable Config Sync on HA); Customize Secure Server Communication and Allow Custom Certificate Only; device certificate install for all managed firewalls; Panorama > Admin Roles and Panorama > Access Domain; Collector Log Forwarding. Source: Panorama Admin Guide.
- Panorama BP: use-case templates (admins, RBAC); device group and template admins instead of superuser; permitted IP lists. Source: Panorama BP PDF.
- SCM: Common Services > Identity & Access > Identity Federations (SAML). Superuser and Multitenant Superuser should be given "only to users or service accounts that require unrestricted access". Audit Logs are under System Settings. Sources: Common Services TechDocs; SCM System Settings: Audit Logs.
- GlobalProtect: Portal Login Page Disable "to prevent unauthorized attempts to authenticate"; Clientless VPN bypasses the Same Origin Policy and "should never be used to access multiple different websites"; Allow Transparently; Device > GlobalProtect Client; typical cookie lifetimes of 24 hours (gateway) and 15 days (portal); Allow Authentication with User Credentials OR Client Certificate defaults to No (AND required); Block login for quarantined devices; Login Lifetime and Inactivity Logout in Connection Settings; HIP rechecked hourly; `corp-vpn` zone; Monitor > Logs > GlobalProtect. Source: GlobalProtect Admin Guide PDF.
- Essential Eight: 48 hours (critical or exploited) and two weeks (other) for internet-facing network device OS patches; MFA events and privileged access events centrally logged. Source: ASD maturity model.
- Source lines: every TechDocs, EoL, advisory and ASD link resolves and its page title matches. The "last revised" dates match the PDFs (PAN-OS Sep 2026, Panorama Apr 2026, GlobalProtect Mar 2026). The LIVE release guidance and CISA catalog pages block automated fetches (403), but their URLs and titles are correct, and community and KB pages confirm the release guidance lists TAC-preferred releases.

## Omissions flagged (not added)

1. **Customer Support Portal check for exposed management interfaces.** Palo Alto's advisory tells customers to check CSP > Products > Assets > All Assets > Remediation Required for devices its internet scans found with an internet-facing management interface. It also warns that a management profile on an interface hosting a GlobalProtect portal or gateway exposes the management web interface (typically on port 4443). Source: https://security.paloaltonetworks.com/CVE-2024-0012
2. **Expedition migration tool.** Three Expedition flaws are on KEV (CVE-2024-5910, CVE-2024-9463, CVE-2024-9465). Expedition stores firewall credentials and API keys. current-threats-paloalto.md already covers this (EoL 31 Dec 2024, shut it down, rotate credentials). Consider a one-line pointer from the NGFW checklist. Source: KEV JSON; https://security.paloaltonetworks.com/CVE-2024-5910

A third omission, the CVE-2026-0300 mitigation to disable the Authentication Portal if it isn't needed, was fixed in place (see change 6).
