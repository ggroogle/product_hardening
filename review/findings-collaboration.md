# Collaboration section findings

Scope: slides 27, 28, 30–35. Checked 2026-12-12 against live sources.

## Findings

### [slide 34] RoomOS 11 API Reference Guide is out of date
**Severity:** outdated
**Finding:** RoomOS now uses year-based versions. The newest API guide is "Cisco Board, Desk, and Room Series API Reference Guide (RoomOS 26.2)" (D15556.01, 03-2026). The newest release is 26.10.1.8 (27 Oct 2026). There is also a live reference at roomos.cisco.com/xapi.
**Suggested fix:** Cite the RoomOS 26.2 guide, or link the command reference list or roomos.cisco.com/xapi.
**Evidence:** https://www.cisco.com/c/dam/en/us/td/docs/telepresence/endpoint/roomos-2602/api-reference-guide-roomos-2602.pdf ; https://help.webex.com/en-us/article/6ger7db

### [slide 34] No RoomOS setting turns off the PC port on desk devices
**Severity:** error
**Deck says:** "Turn off the PC port on desk devices if unused"
**Finding:** The RoomOS 26.2 API has no PC-port setting; traffic can't pass between the LAN port and the peripheral ports anyway. "Disable PC port" is a Unified CM setting for Cisco IP desk phones (78xx/88xx/98xx). The old NetworkPort 2 Mode setting was for DX70/DX80 on CE software.
**Suggested fix:** "Disable the PC port on Cisco IP desk phones (Unified CM product-specific configuration) if unused". For RoomOS devices: "Shut unused switch ports and enforce 802.1X". Consider adding the IP phone line to slides 30 and 32.
**Evidence:** RoomOS 26.2 API guide (Ethernet ports) ; https://community.cisco.com/t5/telepresence-and-video-infrastructure/cisco-webex-desk-mini-nr-disable-pc-port/td-p/4820771

### [slide 34] Certificates article title is wrong
**Severity:** wording
**Suggested fix:** "Add certificates on Board, Desk, and Room Series devices" — https://help.webex.com/en-us/article/n959q76

### [slide 34] Admin passphrase is already mandatory on current RoomOS
**Severity:** wording
**Finding:** Current RoomOS requires a passphrase at first sign-in, so a blank passphrase is mainly a risk on older software.
**Suggested fix:** "Set a strong, unique admin passphrase on every device (mandatory on current RoomOS; check older devices)".

### [slide 31] CVE-2026-20184 action applies only to SSO with trust anchors, and dates the guide
**Severity:** wording
**Finding:** The CVE is real: Cisco Webex Services Certificate Validation Vulnerability (cisco-sa-webex-cui-cert-8jSZYhWL), CVSS 9.8, 15 Apr 2026, in Control Hub SSO. Cisco fixed it in the cloud. Uploading a new IdP SAML certificate is needed only for orgs whose SSO uses **trust anchors**.
**Suggested fix:** "If Control Hub SSO uses trust anchors, confirm a new IdP SAML certificate was uploaded (cisco-sa-webex-cui-cert-8jSZYhWL)". A more general version: "Rotate the IdP signing certificate before expiry and after any IdP advisory".
**Evidence:** https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-webex-cui-cert-8jSZYhWL ; https://nvd.nist.gov/vuln/detail/CVE-2026-20184

### [slide 31] The voicemail PIN lockout can't be configured in Webex Calling
**Severity:** wording
**Finding:** Admins can set PIN rules (length 6–30, no repeats or sequences, history, expiry), but the lockout is fixed at 3 attempts.
**Suggested fix:** "Set voicemail PIN rules (length, no repeats or sequences, expiry); the 3-attempt lockout is automatic".
**Evidence:** https://help.webex.com/en-us/article/WBX9000036514 ; https://help.webex.com/en-us/article/hc69wk

### [slide 32] Dedicated Instance customers don't approve upgrade windows
**Severity:** error
**Deck says:** "Approve Cisco upgrade windows without delay"
**Finding:**
- Cisco sets fixed regional maintenance windows with at least 10 days' notice.
- Partners should respond within 2–3 days if a window conflicts, and can reschedule a UC application upgrade once (at least a week ahead) through a service request.
- Infrastructure maintenance and urgent security fixes can't be moved.
- Partners and customers may not scan Dedicated Instance for vulnerabilities.
**Suggested fix:** "Respond to Cisco upgrade notices within 2–3 days; don't defer security upgrades; enrol for Control Hub Maintenance and Outages alerts".
**Evidence:** https://help.webex.com/en-us/article/ntqlhe1/Partner-operations-guide

### [slides 27, 32] Patching responsibility line leaves out Dedicated Instance and cloud-registered devices
**Severity:** inconsistency
**Suggested fix:** "Cisco patches Webex cloud services, Dedicated Instance applications and cloud-registered devices. You (or your managed service provider) patch on-prem servers, gateways and on-prem-registered devices."

### [slides 27, 35] Expressway call policy wording reverses the toll-fraud direction
**Severity:** error
**Deck says:** "Block unknown callers from the PSTN with call policy"
**Finding:** Expressway call policy stops unauthenticated callers **from the internet** (through Expressway-E) from reaching PSTN or internal number patterns. Expressway doesn't connect to the PSTN; CUBE does.
**Suggested fix:** "Use Expressway call policy and search rules so unauthenticated callers can't reach PSTN or internal number patterns".
**Evidence:** https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/expressway/admin_guide/X15-5/exwy_b_cisco-expressway-administrator-guide-x155/exwy_m_dial-plan-and-call-processing.html

### [slides 27, 35] CUBE trusted list wording differs; Local Gateway needs Webex Calling ranges
**Severity:** inconsistency
**Finding:** The trusted list must include every legitimate SIP peer (CUCM, CVP, the carrier's SBC). A Webex Calling Local Gateway also needs the current Webex Calling signalling ranges.
**Suggested fix:** Slide 27: "Trust only known SIP peers (carrier, CUCM, Webex Calling) on CUBE". Slide 35: "Limit the CUBE/Local Gateway trusted list to carrier, CUCM and current Webex Calling ranges".
**Evidence:** https://www.cisco.com/c/en/us/support/docs/unified-communications/unified-border-element/220380-cisco-guide-to-harden-cisco-unified-bord.html ; https://help.webex.com/en-us/article/jr1i3r

### [slide 35] "Silently discard SIP from untrusted addresses" is the CUBE default
**Severity:** wording
**Suggested fix:** "Keep silent-discard untrusted and the IP trust list enabled (both default; check no one turned them off)".

### [slide 35] CUBE hardening guide title is truncated
**Severity:** wording
**Suggested fix:** "Cisco Guide to Harden Cisco Unified Border Element (CUBE) Enterprise Devices" (Document 220380).

### [slides 30, 32] CUCM security guide title is "Release 15 and SUs"
**Severity:** wording
**Suggested fix:** "Security Guide for Cisco Unified Communications Manager, Release 15 and SUs" — https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/security/15_0/cucm_b_security-guide-release-15.html

### [slide 30] "Cisco Collaboration Preferred Architecture" is not a single document
**Severity:** wording
**Suggested fix:** Cite "Preferred Architecture for Cisco Collaboration 15 On-Premises Deployments, Design Overview" — https://www.cisco.com/c/dam/en/us/td/docs/solutions/PA/overview/15x/clbpa15x.pdf (index: https://www.cisco.com/go/pa)

### [slide 33] Contact Center guide title is slightly wrong
**Severity:** wording
**Suggested fix:** "Webex Contact Center Set up and Administrator's Guide" — https://help.webex.com/en-us/article/n5595zd

### [slide 33] Digital-channel masking is on screen only
**Severity:** wording
**Finding:** Sensitive Data masking hides numbers on Agent Desktop only and "doesn't encrypt the data in the backend".
**Suggested fix:** "Mask card and account numbers on Agent Desktop and restrict chat/email attachments (masking doesn't remove data from logs)".
**Evidence:** https://help.webex.com/en-us/article/3srgv1

### [slide 28] Extended Security Pack description is incomplete
**Severity:** wording
**Finding:** It does scan for malware (Talos ClamAV), and it also includes Cisco Cloudlock DLP (CASB) for Webex.
**Suggested fix:** "Scans files shared in Webex App for malware and adds Cloudlock DLP (CASB) for Webex content".
**Evidence:** https://help.webex.com/en-us/article/yr6g4bb ; https://www.webex.com/content/dam/wbx/us/documents/pdf/Control_Hub_Extended_Security_Pack_Data_Sheet.pdf

### [slides 30, 32] Unity Connection default restriction tables use North American dial patterns
**Severity:** gap
**Finding:** The defaults assume a North American dial plan with access code 9. For Australian customers they must be rewritten for local patterns (0011 international, 19xx premium), or they block nothing. Also restrict the rerouting and out-of-dialog REFER calling search spaces on the CUCM trunk to Unity.
**Suggested fix:** "Rewrite Unity restriction tables for the local dial plan (block 0011, 19xx) and restrict the Unity trunk's rerouting CSS".
**Evidence:** https://community.cisco.com/t5/unified-communications-infrastructure/cuc-12-5-1-toll-fraud-prevention/td-p/5011226

### [slides 30, 32] Blocking off-net to off-net conferences works differently from transfers
**Severity:** wording
**Finding:** "Block OffNet to OffNet Transfer" is a service parameter (default False) and needs gateways and trunks marked on-net or off-net. Conferences have no equivalent; use "Drop Ad Hoc Conference = When No OnNet Parties Remain in the Conference".
**Suggested fix:** "Set Block OffNet to OffNet Transfer = True and Drop Ad Hoc Conference = When No OnNet Parties Remain".

### [slide 30] Mixed mode alone doesn't encrypt calls; SIP OAuth is the alternative for clients
**Severity:** wording
**Finding:** Calls are only encrypted once devices and trunks use encrypted profiles and SRTP. Mixed mode needs export-controlled functionality allowed in Smart Licensing. For Jabber and Webex App, SIP OAuth gives encryption without mixed mode or CAPF.
**Suggested fix:** "Enable mixed mode (or SIP OAuth for soft clients) and apply encrypted security profiles to phones and trunks".
**Evidence:** https://www.cisco.com/c/en/us/support/docs/unified-communications/jabber/215572-cisco-jabber-and-sip-oauth-mode.html

### [slide 35] Expressway MRA hardening is missing
**Severity:** gap
**Finding:** Mobile and Remote Access is usually the largest internet-facing surface on Expressway-E. Key controls:
- Authorise MRA by OAuth/SSO token.
- Keep a minimal HTTP allow list.
- Make sure automated protection covers MRA (the X15.5 guide has a section "Automated Protection in MRA Deployments").
**Suggested fix:** Add "Harden MRA: OAuth/SSO authorisation, minimal HTTP allow list, automated protection for MRA".
**Evidence:** https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/expressway/admin_guide/X15-5/exwy_b_cisco-expressway-administrator-guide-x155/exwy_m_network-and-system-settings.html

### [slide 30] A critical CUCM advisory worth naming
**Severity:** gap (optional)
**Finding:** CVE-2025-20309 (cisco-sa-cucm-ssh-m4UBdpE7, CVSS 10.0) left static root SSH credentials in CUCM 15.0.1.13010-1 to 13017-1 Engineering Special builds.
**Suggested fix:** "Confirm no CUCM 15 ES build is affected by CVE-2025-20309".
**Evidence:** https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-cucm-ssh-m4UBdpE7.html

## Verified claims
- **CVE-2026-20184:** real, Control Hub SSO, CVSS 9.8, 15 Apr 2026.
- **Pro Pack for Control Hub:** includes Hybrid Data Security, Bring Your Own Main Key and collaboration restrictions. https://help.webex.com/en-us/article/np3c1rm/Pro-Pack-For-Control-Hub
- **Extended Security Pack:** scans files for malware.
- **Control Hub:** idle timeouts, domain verify/claim and mandatory MFA all exist. https://help.webex.com/en-us/article/7uuvuz
- **Webex Calling outgoing permissions:**
  - International and Premium are blocked by default.
  - Each call type can be set to Allow, Block, Authorization Code or Auto-transfer.
  - Each has an "Allow transfer/forwards" toggle.
  - Up to 1,000 authorisation codes per location.
  - https://help.webex.com/en-us/article/nt2lz3d ; https://help.webex.com/en-us/article/q94e8c
- **Control Hub roles:** "User and device administrator" and "Location administrator" exist.
- **Webex Add-on for Splunk** (Splunkbase 8365) imports admin audit, sign-in audit and call history. https://splunkbase.splunk.com/app/8365
- **Webex Contact Center:** pause with auto-resume is in Tenant settings > Security (off by default). Dial plans restrict outdial numbers.
- **RoomOS settings:**
  - SIP ListenPort Off makes the device reachable only through the proxy, which supports "accept only from registrar".
  - HTTP Mode, AutoAnswer (default Off), SSH Mode, SNMP Mode and SettingsMenu Mode all exist.
- **Expressway:** has automated intrusion protection and defaults to TLS 1.2 minimum (X15.5).
- **CUBE hardening guide:** recommends an IP trusted list, silent discard, TLS 1.2, disabling 5060 once TLS is in use, TLS and SRTP on all legs, and routing known number ranges.
- **CUCM:** the "Block OffNet to OffNet Transfer" service parameter exists.
- **Cisco patching:** Cisco patches Dedicated Instance UC applications. Control Hub-registered RoomOS devices auto-update.

## Source URLs
| Deck source title | Official URL |
|---|---|
| Security Guide for CUCM, Release 15 and SUs | https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/security/15_0/cucm_b_security-guide-release-15.html |
| Preferred Architecture for Cisco Collaboration 15 On-Premises | https://www.cisco.com/c/dam/en/us/td/docs/solutions/PA/overview/15x/clbpa15x.pdf (index https://www.cisco.com/go/pa) |
| Configure call permissions in Control Hub | https://help.webex.com/en-us/article/q94e8c |
| Outgoing call permissions for Webex Calling locations | https://help.webex.com/en-us/article/nt2lz3d |
| Set up your organization in Control Hub | https://help.webex.com/en-us/article/7uuvuz |
| Dedicated Instance Partner operations guide | https://help.webex.com/en-us/article/ntqlhe1/Partner-operations-guide |
| Set up security for Webex Contact Center | https://help.webex.com/en-us/article/3srgv1 |
| Webex Contact Center Set up and Administrator's Guide | https://help.webex.com/en-us/article/n5595zd |
| Cisco Board, Desk, and Room Series API Reference Guide (RoomOS 26.2) | https://www.cisco.com/c/dam/en/us/td/docs/telepresence/endpoint/roomos-2602/api-reference-guide-roomos-2602.pdf |
| Add certificates on Board, Desk, and Room Series devices | https://help.webex.com/en-us/article/n959q76 |
| Cisco Guide to Harden CUBE Enterprise Devices | https://www.cisco.com/c/en/us/support/docs/unified-communications/unified-border-element/220380-cisco-guide-to-harden-cisco-unified-bord.html |
| Cisco Expressway Administrator Guide X15.5 | https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/expressway/admin_guide/X15-5/exwy_b_cisco-expressway-administrator-guide-x155.html |
| Pro Pack For Control Hub | https://help.webex.com/en-us/article/np3c1rm/Pro-Pack-For-Control-Hub |
| Anti-malware scanning of files in Webex App | https://help.webex.com/en-us/article/yr6g4bb |
| cisco-sa-webex-cui-cert-8jSZYhWL | https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-webex-cui-cert-8jSZYhWL |
| Configure Local Gateway on IOS XE for Webex Calling | https://help.webex.com/en-us/article/jr1i3r |
