# Email and Web findings

Checked 2026-12-12 against Cisco advisories (sec.cloudapps.cisco.com), CVE.org records, the CISA KEV feed (catalog 2026.12.11), and Cisco/Splunk docs.

**The three CVE IDs on slide 19 are real.** They look unusual, but all three are published CVE records assigned by Cisco's CNA. All three affect Cisco Secure Email Gateway and all three are in CISA KEV (added 2026-09-14, 2026-10-14 and 2026-12-09). The headline "three exploited flaws since September" is correct. The problems are in the remediation advice and the sources listed.

## Findings

### [slide 19] Email gateway row only fixes the December flaw
**Severity:** gap
**Deck says:** "Run Anti-Spam engine 3.13.3-118 or later. Keep admin and quarantine pages off the internet. Enforce SPF, DKIM and DMARC. Put admins on SSO with MFA."
**Finding:** Anti-Spam engine 3.13.3-118 fixes only CVE-2026-131530 (December). The two other exploited flaws on the same slide each give an unauthenticated attacker root access, and both need an AsyncOS upgrade:
- CVE-2026-76461 (September, SQL injection, CVSS 9.8)
- CVE-2026-76519 (October, AMP file write, CVSS 9.8)

The fixed releases are 15.5.5-014 (with Retro Remediation Engine 4.0.2 or later) or 16.5.0-780. CVE-2026-76519 is also fixed by Content Scanner Tools 25.3.0.5525 or later. AsyncOS 16.0 has no fixed release for CVE-2026-76519, so Cisco says to migrate to 16.5.0-780. As written, a customer who follows this row stays exposed to two KEV-listed root-level flaws.
**Suggested fix:** "Upgrade AsyncOS to 16.5.0-780 (or 15.5.5-014) and run Anti-Spam engine 3.13.3-118 or later. Keep admin and quarantine pages off the internet. Enforce SPF, DKIM and DMARC. Put admins on SSO with MFA."
**Evidence:** https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-inj-2bLVGmhX ; https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-afw-zqYJkjxp ; https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW

### [slide 19] Source line gives CVE IDs but no advisory IDs
**Severity:** wording
**Deck says:** "Source: Cisco security advisories for CVE-2026-76461 (Sept), CVE-2026-76519 (Oct) and CVE-2026-131530 (Dec 2026)"
**Finding:** The CVEs, months and products are correct, but a public guide should name or link the advisories themselves:
- cisco-sa-esa-inj-2bLVGmhX (14 Sep 2026, CVE-2026-76461)
- cisco-sa-esa-afw-zqYJkjxp (14 Oct 2026, CVE-2026-76519)
- cisco-sa-esa-code-inj-8zUTerfW (9 Dec 2026, CVE-2026-131530)

CVE-2026-131530 has a CVSS score of 6.5, but Cisco rates its impact Critical because it is part of an exploit chain that leads to root.
**Suggested fix:** "Source: Cisco advisories cisco-sa-esa-inj-2bLVGmhX (CVE-2026-76461, Sep 2026), cisco-sa-esa-afw-zqYJkjxp (CVE-2026-76519, Oct 2026) and cisco-sa-esa-code-inj-8zUTerfW (CVE-2026-131530, Dec 2026); CISA KEV."
**Evidence:** https://cveawg.mitre.org/api/cve/CVE-2026-76461 ; https://cveawg.mitre.org/api/cve/CVE-2026-76519 ; https://cveawg.mitre.org/api/cve/CVE-2026-131530 ; https://www.cisa.gov/known-exploited-vulnerabilities-catalog

### [slide 24] Cited source doesn't support the AsyncOS and Secure Email and Web Manager patching bullets
**Severity:** inconsistency
**Deck says:** Sources: "Cisco advisory cisco-sa-esa-code-inj-8zUTerfW (December 2026)". Bullets: "Upgrade AsyncOS to a fixed release on every gateway" and "Patch Secure Email and Web Manager as well".
**Finding:** The December advisory is fixed by an Anti-Spam engine update alone, with no AsyncOS upgrade or restart, and it says Secure Email and Web Manager is not affected. A reader who checks the only advisory cited will find it contradicts two bullets. Both bullets are correct, but their support is in other advisories:
- The AsyncOS upgrade comes from the September and October advisories.
- The Secure Email and Web Manager patch comes from the September 2026 Security Hardening Release (cisco-sa-hardening-esa-dfCrfXkm), which fixes it in 15.5.5-006 and 16.5.0-429. Secure Email and Web Manager was also hit by the exploited CVE-2025-20393 (cisco-sa-sma-attack-N9bf4).
**Suggested fix:** Add sources cisco-sa-esa-inj-2bLVGmhX, cisco-sa-esa-afw-zqYJkjxp and cisco-sa-hardening-esa-dfCrfXkm. Make the bullets specific:
- "Upgrade AsyncOS to 16.5.0-780 (or 15.5.5-014); 16.0 has no fix"
- "Patch Secure Email and Web Manager to 16.5.0-429 (or 15.5.5-006)"
**Evidence:** https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW ; https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-hardening-esa-dfCrfXkm.html ; https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sma-attack-N9bf4

### [slide 24] "Cisco hardening recommendations for Secure Email Gateway" is not a standalone document
**Severity:** unverifiable
**Deck says:** Source: "Cisco hardening recommendations for Secure Email Gateway"
**Finding:** No Cisco document has this title. Cisco's hardening recommendations are a section of the exploited-flaw advisories (cisco-sa-sma-attack-N9bf4 and cisco-sa-esa-code-inj-8zUTerfW). That section covers:
- blocking internet access, or allowing only trusted hosts
- separating mail and management interfaces
- putting the appliance behind a filtering firewall
- disabling HTTP and FTP
- SAML or LDAP authentication
- changing the default admin password
- TLS
- sending logs to an external server

The closest TechNote, 210890 (Configuration Best Practices for CES/ESA), covers mail policy, not appliance hardening.
**Suggested fix:** Cite "Hardening recommendations in Cisco advisories cisco-sa-sma-attack-N9bf4 and cisco-sa-esa-code-inj-8zUTerfW". Optionally add TechNote 210890 for the mail-policy bullets.
**Evidence:** https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sma-attack-N9bf4 ; https://cisco.com/c/en/us/support/docs/security/cloud-email-security/210890-Configuration-Best-Practices-for-CES-ESA.html

### [slides 19, 24] No mention of the earlier spam quarantine exploit (CVE-2025-20393)
**Severity:** gap
**Finding:** CVE-2025-20393 (CVSS 10.0, Dec 2025, threat actor UAT-9686, in KEV since 2025-12-17) was a fourth exploited AsyncOS flaw within 12 months. It hit both the email gateway and Secure Email and Web Manager, and it could only be exploited when Spam Quarantine was reachable from the internet. It is the concrete reason behind the "quarantine off the internet" bullet.
**Suggested fix:** Add: "Spam quarantine exposed to the internet was the entry point for CVE-2025-20393 (Dec 2025), which also hit Secure Email and Web Manager."
**Evidence:** https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sma-attack-N9bf4

### [slide 24] Host Access Table bullet: "unknown senders" is ambiguous
**Severity:** wording
**Deck says:** "Throttle unknown senders in the Host Access Table"
**Finding:** In AsyncOS, UNKNOWNLIST is a default sender group that uses the ACCEPTED policy, not THROTTLED. Cisco's gold configuration throttles low- and no-reputation senders instead (the SUSPECTLIST group goes to THROTTLED).
**Suggested fix:** "Throttle low- and no-reputation senders (SUSPECTLIST → THROTTLED) in the Host Access Table"
**Evidence:** https://cisco.com/c/en/us/support/docs/security/cloud-email-security/210890-Configuration-Best-Practices-for-CES-ESA.html

### [slides 24, 25] Telnet is probably no longer offered on current AsyncOS
**Severity:** wording
**Deck says:** "Disable HTTP, FTP and Telnet …"
**Finding:** Cisco's advisories tell you to disable HTTP and FTP but don't mention Telnet. Newer AsyncOS releases reportedly no longer offer a Telnet server; I couldn't find a release note confirming it.
**Suggested fix:** "Allow only HTTPS and SSH for management; disable HTTP and FTP"
**Evidence:** https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW

### [slide 24] No hardware lifecycle bullet for the email gateway
**Severity:** gap
**Finding:** The x90 email gateway hardware (C190/C390/C690 and M-series) reached last date of support on 30 Sep 2025, so it gets no fixes for the 2026 flaws.
**Suggested fix:** Add "Replace C-Series (x90) gateways past end of support" under PATCH AND LIFECYCLE.
**Evidence:** https://www.cisco.com/c/en/us/products/collateral/security/email-security-appliance/eos-eol-notice-c51-742450.html

### [slide 25] Decryption key bullet leaves out the enterprise CA step
**Severity:** wording
**Deck says:** "Generate the decryption key on the appliance"
**Finding:** This is correct: Cisco says keys must be generated on the appliance and never moved. But Cisco also says the appliance's CSR should be signed by an in-house or Active Directory CA. Without that step, readers may deploy a self-signed root.
**Suggested fix:** "Generate the decryption key on the appliance; sign its CSR with your enterprise CA"
**Evidence:** https://www.cisco.com/c/en/us/support/docs/security/secure-web-appliance/220375-use-secure-web-appliance-best-practices.html

### [slide 25] Invalid certificate bullet misses the "never Monitor" point
**Severity:** wording
**Deck says:** "Drop connections with invalid server certificates"
**Finding:** This matches Cisco, but Cisco also says every invalid-certificate option must be set to at least Decrypt (never Monitor) so a block page shows and the error is logged. Revoked certificates must be dropped.
**Suggested fix:** "Drop or block invalid and revoked server certificates; never leave them on Monitor"
**Evidence:** same Best Practices URL

### [slide 25] Authentication bullet overstates Cisco's position on NTLM
**Severity:** wording
**Deck says:** "Use Kerberos, not NTLM or basic authentication"
**Finding:** Cisco prefers Kerberos and says basic authentication must not be used (or only with credential encryption). Cisco does not prohibit NTLM, which is often needed as a fallback for devices that are not domain-joined.
**Suggested fix:** "Prefer Kerberos; never use basic authentication without credential encryption"
**Evidence:** same Best Practices URL

### [slide 25] "Subscribe every appliance to Cisco PSIRT alerts" isn't possible as written
**Severity:** wording
**Finding:** People subscribe to alerts, not appliances.
**Suggested fix:** "Subscribe the web appliance team to Cisco PSIRT alerts for Secure Web Appliance"

### [slide 25] S-Series end-of-support bullet is not specific
**Severity:** gap
**Finding:** End-of-support dates by model:
- x90 (S190/S390/S690): last date of support 30 Jun 2024. These are past support.
- x95: last date of support 31 Mar 2029.
- x96: end of sale 17 Jun 2026, last date of support 30 Jun 2031. Replaced by S198/S398/S698.
**Suggested fix:** "Replace x90 S-Series (support ended June 2024); plan x95 and x96 refreshes"
**Evidence:** https://www.cisco.com/c/en/us/products/collateral/security/web-security-appliance/secure-web-x95-hardware-app-eol.html ; https://www.cisco.com/c/en/us/products/collateral/security/web-security-appliance/secure-web-x96-hardware-app-eol.html

## Verified claims
- CVE-2026-76461: Secure Email Gateway SQL injection, root access, CVSS 9.8, 14 Sep 2026, in KEV. https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-inj-2bLVGmhX
- CVE-2026-76519: Secure Email Gateway AMP arbitrary file write, CVSS 9.8, 14 Oct 2026, in KEV. https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-afw-zqYJkjxp
- CVE-2026-131530: Secure Email Gateway Anti-Spam engine code injection, CVSS 6.5 (Cisco rates it Critical), 9 Dec 2026, in KEV. https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW
- "Three exploited flaws since September" is correct; KEV lists exactly these three Secure Email Gateway entries from Sep–Dec 2026.
- Anti-Spam engine 3.13.3-118 or later is the correct fix for CVE-2026-131530. It is applied with `antispamupdate ironport|multiscan force`, needs no reboot and has no workarounds.
- Compromise indicators exist: `grep "System Security" system_logs` (CVE-2026-131530); `grep -i "COPY.*TO PROGRAM"` in mail_logs (CVE-2026-76461).
- Secure Email and Web Manager patching is valid through cisco-sa-hardening-esa-dfCrfXkm (15.5.5-006 / 16.5.0-429).
- Interface separation, trusted-host-only access, disabling HTTP and FTP, SAML or LDAP authentication, changing the default admin and external logging are all Cisco advisory hardening recommendations.
- Secure Email Gateway supports SAML 2.0 SSO for admins, with Duo as the identity provider. https://www.cisco.com/c/en/us/support/docs/security/cloud-email-security/226137-configure-duo-idp-saml-sso-for-esa-and.html
- SPF, DKIM and DMARC verification, outbreak filters and file analysis are in Cisco's gold configuration (TechNote 210890).
- Secure Web Appliance: M1 goes on a dedicated management network with split routing enabled. This supports both the "M1 only" and "admin portal off proxy interfaces" bullets.
- AsyncOS 16.0 is the newest Secure Web Appliance user guide; 16.5 exists only for the email gateway and Secure Email and Web Manager.
- The Splunk Add-on for Cisco WSA supports W3C access logs (cisco:wsa:w3c). https://docs.splunk.com/Documentation/AddOns/latest/CiscoWSA/Datatypes
- Cisco is not aware of exploitation against Secure Web Appliance in the 2025–26 campaigns.

## Source URLs
| Deck source title | Official URL |
|---|---|
| Advisory for CVE-2026-76461 (Sept) | https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-inj-2bLVGmhX |
| Advisory for CVE-2026-76519 (Oct) | https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-afw-zqYJkjxp |
| cisco-sa-esa-code-inj-8zUTerfW (CVE-2026-131530, Dec) | https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW |
| (add) Secure Email Gateway and Secure Email and Web Manager Security Hardening Release, Sep 2026 | https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-hardening-esa-dfCrfXkm.html |
| Cisco hardening recommendations for Secure Email Gateway | Not a standalone doc. Use https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sma-attack-N9bf4 ; mail policy: https://cisco.com/c/en/us/support/docs/security/cloud-email-security/210890-Configuration-Best-Practices-for-CES-ESA.html |
| Cisco Secure Web Appliance Best Practices | https://www.cisco.com/c/en/us/support/docs/security/secure-web-appliance/220375-use-secure-web-appliance-best-practices.html |
| User Guide for AsyncOS 16.0 for Cisco Secure Web Appliance | https://www.cisco.com/c/en/us/td/docs/security/wsa/wsa-16-0/user-guide/swa-userguide-16-0.html |
