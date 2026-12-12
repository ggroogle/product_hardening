# Data Centre section findings

Scope: slides 12, 13, 15, 16, 17. Checked 2026-12-12 against cisco.com and sec.cloudapps.cisco.com.

## Findings

### [slide 16] Mixed Nexus Dashboard doc versions; 4.2.x is now a vulnerable train
**Severity:** outdated
**Finding:** The certificates article exists at 4.3.1 ("Managing Certificates in your Nexus Dashboard, Release 4.3.1"). The Critical advisory cisco-sa-hardening-ndw1-psFvnrg (16 Sep 2026, CVSS 9.9, no workarounds) says 4.2 and earlier must migrate; the first fixed release is 4.3.1.175. The users article's exact title is "Configuring Users, Roles, and Security, Release 4.3.1".
**Suggested fix:** Cite both at 4.3.1. Use "Upgrade Nexus Dashboard to 4.3.1.175 or later (cisco-sa-hardening-ndw1-psFvnrg)".
**Evidence:** https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-certificates.html ; https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/configuring-users-and-security.html ; https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-ndw1-psFvnrg

### [slide 16] "Nexus Dashboard Hardening Guide" does not appear to exist
**Severity:** unverifiable
**Finding:** No Cisco document has this title. The nearest is the "Cisco ACI Hardening" white paper (APIC and fabric), plus the ND 4.3.1 security articles.
**Suggested fix:** Replace it with "Cisco ACI Hardening".
**Evidence:** https://www.cisco.com/c/en/us/td/docs/dcn/whitepapers/cisco-aci-hardening.html

### [slides 12, 16] Nexus Dashboard admin authentication is stated two different ways
**Severity:** inconsistency
**Finding:** ND 4.3.1 realms are LDAP (with SSL), RADIUS, TACACS+, OIDC (Okta), Microsoft Entra ID and Multi-cluster. "Only Cisco Duo as MFA client" is supported, and Duo works through the OIDC IdP, not natively on LDAP.
**Suggested fix:** Both slides: "Sign admins in through an OIDC IdP (Okta or Entra ID) with Duo MFA, or through TACACS+ (ISE) or LDAP over SSL; map roles by AV pair."
**Evidence:** https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/configuring-users-and-security.html

### [slide 12] "Keep VRFs in enforced mode" is an ACI/APIC setting, not a Nexus Dashboard one
**Severity:** wording
**Suggested fix:** "Keep ACI VRFs in enforced mode (the default)."
**Evidence:** https://www.cisco.com/c/en/us/products/collateral/networking/cloud-networking/application-centric-infrastructure/contract-guide.html

### [slide 12] "Use out-of-band management only" is ambiguous
**Severity:** wording
**Finding:** ND has management and data interfaces, and the data network must reach the fabrics.
**Suggested fix:** "Keep ND and APIC management interfaces on an isolated out-of-band management network."

### [slides 12, 13, 15] Live Protect scope is narrower than stated
**Severity:** error
**Finding:**
- **Platforms and licence:** Supported only on N9300/N9200 fixed switches with ≥24 GB RAM, N9300 Smart and N9400 (10.6(2)F list). The agent is built in from 10.6(1)F, and an Essentials licence or higher is required.
- **Per-shield support:** Each shield lists its own supported models (e.g. LP00031 lists N9K-C9804/C9808 as "affected but unsupported").
- **Deployment:** Shields can be deployed from the switch CLI/API (`nxsecure`), not only from ND.
- **ND prerequisites:** ND deployment needs managed-mode fabrics, telemetry, and Intersight connectivity or an air-gapped upload.
- **Reboot:** "No reboot" is confirmed.
**Suggested fix:** Slide 13: "Shields supported Nexus 9000 models (NX-OS 10.6(1)F+, Essentials licence) from new CVEs without a reboot. Deploy from the switch CLI/API or Nexus Dashboard. Retire once patched." Slides 12 and 15: "Where the model supports it, enable Live Protect…".
**Evidence:** https://www.cisco.com/c/en/us/products/collateral/ios-nx-os-software/nx-os-software/solution-overview-nx-os-live-protect.html ; https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus9000/106x/release-notes/release-notes-nxos-live-protect-shield-1063.html ; https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/device-security-advisories.html

### [slide 16] "Push Live Protect shields across the fabric" is not confirmed for ACI
**Severity:** unverifiable
**Finding:** The ND doc says Live Protect is supported "on fabrics deployed in managed mode only" (NX-OS) and doesn't mention ACI.
**Suggested fix:** "Push Live Protect shields to eligible switches in ND-managed (NX-OS) fabrics." Confirm ACI support with Cisco.

### [slide 15] Live Protect release notes cited by a generic name
**Severity:** wording
**Finding:** There is one release note per shield ("Release Notes for NX-OS Live Protect Shield-LPnnnnn").
**Suggested fix:** Link the Nexus 9000 release notes index: https://www.cisco.com/c/en/us/support/switches/nexus-9000-series-switches/products-release-notes-list.html

### [slide 15] October 2026 NX-OS Security Hardening Release is not mentioned
**Severity:** gap
**Finding:** cisco-sa-hardening-nxosw1-cWzSbtR (7 Oct 2026) is Critical (CVSS 9.8), has no workarounds, and applies regardless of configuration. Fixed releases:
- Standalone Nexus 3000/9000: 10.3(10), 10.4(8), 10.5(6), 10.6(4)
- ACI-mode N9K: 16.0(9h), 16.1(6g), 16.2(3g)
- Also affected: Nexus 7000 and MDS
- UCS 6300–6600 FIs and X-Series Direct 9108: UCSM 4.3(6j)/6.0(2e) and IMM builds
**Suggested fix:**
- Slide 15: "Upgrade to at least the fixed release in cisco-sa-hardening-nxosw1-cWzSbtR (e.g. 10.6(4))".
- Slide 16: add the ACI fixed releases.
- Slide 17: add the FI fixed releases.
**Evidence:** https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-hardening-nxosw1-cWzSbtR.html

### [slide 15] Guest Shell missing from the disable-if-unused list
**Severity:** gap
**Finding:** Guest Shell has been abused in real NX-OS intrusions; CISA countermeasure CM0148 is to disable it.
**Suggested fix:** "Disable NX-API, Bash, Guest Shell and Telnet where unused."
**Evidence:** https://www.cisa.gov/eviction-strategies-tool/info-countermeasures/CM0148

### [slide 15] "Apply the strict CoPP profile": strict is already the default
**Severity:** wording
**Suggested fix:** "Keep the default strict CoPP profile (or a tested custom copy) and watch for drops."
**Evidence:** https://sec.cloudapps.cisco.com/security/center/resources/securing_nx_os.html

### [slide 16] "Remove ciphers older than TLS 1.2" mixes protocol and cipher settings
**Severity:** wording
**Finding:** ND 4.3.1 has a separate minimum TLS version (TLSv1.2 by default, with a TLSv1.3 option) and SSL cipher list. SSH ciphers, MACs and KEX are also configurable.
**Suggested fix:** "Keep minimum TLS at 1.2 (1.3 where clients allow), trim weak TLS and SSH ciphers."

### [slide 17] "Intersight-only control" is a real setting under a different name, with side effects
**Severity:** wording
**Finding:** The setting is the CIMC Device Connector option "Configuration from Intersight only" (Configuration Lockout).
- **Scope:** Standalone C-Series servers claimed in Intersight only, and only when Access Mode is "Allow Control". It doesn't apply to UCSM-managed servers; FI-attached IMM servers are already Intersight-managed.
- **Side effects:** Turning it on ends existing sessions, and local admins become effectively read-only (User role). This conflicts with "Keep one break-glass local admin" unless the guide explains that break-glass is then for recovery and viewing.
**Suggested fix:** "On standalone C-Series claimed in Intersight, enable Device Connector 'Configuration from Intersight only'."
**Evidence:** https://www.cisco.com/c/en/us/products/collateral/cloud-systems-management/intersight/compute-intersight-hardening-guide-wp.html

### [slide 17] KVM and virtual media alerting is not a documented native control
**Severity:** unverifiable
**Finding:** The hardening guides document vKVM, Virtual Media, IPMI and SoL policies you can turn off, not session alerting. The Intersight syslog policy forwards only the SEL; CIMC remote syslog has a secure option.
**Suggested fix:** "Disable vKVM, tunneled vKVM and virtual media where unused. Forward CIMC logs over secure syslog and alert on KVM and vMedia use."
**Evidence:** https://www.cisco.com/c/en/us/products/collateral/servers-unified-computing/compute-security-hardening-guide-standalone-wp.html

### [slide 17] Source list is vague and leaves out the UCS Manager guide
**Severity:** wording
**Suggested fix:** Add "Cisco Compute UCS Manager Hardening Guide" (V2.1, 22 May 2026). Rename the IPMI source "IPMI Security Vulnerabilities". Show versions: Standalone V2.0 and Intersight V2.2 (both 3 Jun 2026).
**Evidence:** https://www.cisco.com/c/en/us/products/collateral/servers-unified-computing/compute-ucs-manager-hardening-guide.html ; https://sec.cloudapps.cisco.com/security/center/resources/ipmi_vulnerabilities.html

### [slide 17] Critical 2026 CIMC advisories not reflected
**Severity:** gap
**Finding:**
- CVE-2026-20093 (cisco-sa-cimc-auth-bypass-AgG2BxTn, 1 Apr 2026, CVSS 9.8) lets an unauthenticated attacker gain Admin over HTTP.
- CVE-2026-20200 (Aug 2026) allows root command execution and has a public PoC.
**Suggested fix:** "Patch CIMC for CVE-2026-20093 and CVE-2026-20200; never expose CIMC to user or internet networks."
**Evidence:** https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-cimc-auth-bypass-AgG2BxTn.html ; https://www.helpnetsecurity.com/2026/08/06/cisco-imc-cve-2026-20200-public-poc-exploit/

## Verified claims
- **NX-OS Software Hardening Guide:** exists (29 Sep 2025). https://sec.cloudapps.cisco.com/security/center/resources/securing_nx_os.html
- **Nexus 9000 NX-OS Security Configuration Guide 10.6(x):** exists (27 Apr 2026).
- **NX-API:** can be bound to the management VRF, and TLS is restricted to TLSv1.2 by default.
- **Bash:** a separate feature, off by default.
- **Live Protect hits:** logged per hit (`show nxsecure log`), which supports "treat hits as attack signals".
- **ND 4.3.1 features:**
  - CA-signed certificate replacement
  - "Verify Peer Certificate" at fabric onboarding
  - security domains
  - web session timeout (20 min default)
  - external credential store (e.g. CyberArk)
  - encrypted, schedulable remote backups
- **ACI VRFs:** enforced by default.
- **APIC:**
  - Duo MFA (from 5.0(1))
  - TACACS+, LDAP, RADIUS, SAML and OAuth 2.0
  - TACACS external logging (supports the slide 13 ISE command-log claim)
- **Standalone hardening guide** (V2.0): covers IPMI, replacing the self-signed certificate, and Secure Boot.
- **Intersight hardening guide** (V2.2): covers SAML SSO, MFA, Duo via the Authentication Proxy, RBAC, IPMI/SoL/vKVM/vMedia policies, and audit logs.
- **IPMI:** Cisco recommends disabling IPMI over LAN and cipher suite 0.
- **UCS Manager:** supports Duo through the Authentication Proxy, and LDAP/RADIUS/TACACS+.

## Source URLs
| Deck source title | Official title | URL |
|---|---|---|
| Cisco NX-OS Software Hardening Guide | same | https://sec.cloudapps.cisco.com/security/center/resources/securing_nx_os.html |
| Nexus 9000 NX-OS Security Configuration Guide 10.6(x) | Cisco Nexus 9000 Series NX-OS Security Configuration Guide, Release 10.6(x) | https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus9000/106x/configuration/security/cisco-nexus-9000-series-nx-os-security-configuration-guide-release-106x.html |
| NX-OS Live Protect shield release notes | per-shield release notes | https://www.cisco.com/c/en/us/support/switches/nexus-9000-series-switches/products-release-notes-list.html |
| ND Users, Roles and Security 4.3.1 | Configuring Users, Roles, and Security, Release 4.3.1 | https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/configuring-users-and-security.html |
| Managing Certificates in ND 4.2.1 | Managing Certificates in your Nexus Dashboard, Release 4.3.1 | https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-certificates.html |
| Nexus Dashboard Hardening Guide | not found → Cisco ACI Hardening | https://www.cisco.com/c/en/us/td/docs/dcn/whitepapers/cisco-aci-hardening.html |
| Compute Security Hardening Guide for Standalone Systems | V2.0 | https://www.cisco.com/c/en/us/products/collateral/servers-unified-computing/compute-security-hardening-guide-standalone-wp.html |
| Compute Intersight Hardening Guide | V2.2 | https://www.cisco.com/c/en/us/products/collateral/cloud-systems-management/intersight/compute-intersight-hardening-guide-wp.html |
| Cisco IPMI security guidance | IPMI Security Vulnerabilities | https://sec.cloudapps.cisco.com/security/center/resources/ipmi_vulnerabilities.html |
| (add) | Cisco Compute UCS Manager Hardening Guide (V2.1) | https://www.cisco.com/c/en/us/products/collateral/servers-unified-computing/compute-ucs-manager-hardening-guide.html |
| (add) | ND Security Hardening Release Sep 2026 | https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-ndw1-psFvnrg |
| (add) | NX-OS Security Hardening Release Oct 2026 | https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-hardening-nxosw1-cWzSbtR.html |
| (add) | CIMC auth bypass advisory (CVE-2026-20093) | https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-cimc-auth-bypass-AgG2BxTn.html |
