# Cisco fact-check of writer-added text

Checked 2026-12-12 against live cisco.com, sec.cloudapps.cisco.com, documentation.meraki.com and help.webex.com sources.

Scope: network.md, data-centre.md, security.md and collaboration.md. Every checklist bullet, table cell and callout was compared with the deck (review/deck-text.md) and the findings files. Claims already listed under "Verified claims" or in a finding's "Suggested fix" were treated as verified. Anything else (commands, setting names, defaults, licences, releases, dates, capabilities) was checked live.

Totals: 78 claim groups checked, about 110 individual facts. 69 groups were confirmed (10 checked live in this pass, 59 against the findings files). 9 were changed, 7 of them after a live check. 9 edits in 3 files. Headings, anchors, cross-page links and front matter were not changed.

## Changes

### 1. security.md: FMC and FTD don't support TACACS+ for admin login (Firewalls > Lock down management)
- **Old:** "**Authenticate admins centrally with MFA (Cisco ISE TACACS+ and Cisco Duo).** Central authentication gives each admin a named login and a command log, and removes shared local accounts."
- **New:** "**Authenticate admins centrally with MFA (Cisco ISE and Cisco Duo).** Use TACACS+ on ASA. Management Center and FTD support only LDAP or RADIUS for external admin authentication. Central authentication gives each admin a named login, and removes shared local accounts. On ASA, TACACS+ accounting also gives you a command log."
- **Reason:** Cisco documents external admin authentication on Management Center and FTD as LDAP or RADIUS only, and TACACS+ is not offered. As first written, the bullet sent FTD and FMC users looking for a setting that doesn't exist. Command accounting through TACACS+ applies only to ASA. (The deck had the same wording; the findings did not catch it.)
- **Evidence:** https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/management_center/cisco-secure-firewall-management-center-hardening-guide-v10.html ("The system queries an external LDAP or RADIUS authentication server…") ; https://www.cisco.com/c/en/us/support/docs/security-vpn/remote-authentication-dial-user-service-radius/221009-configure-fmc-and-ftd-external-authentic.html ; corroborated by https://community.cisco.com/t5/network-security/does-ftd-support-tacacs/m-p/5365649 (Jan 2026)

### 2. security.md: ISE add-on row (Security add-ons table)
- **Old:** "Checks VPN users' device posture. Centralises firewall admin authentication through TACACS+."
- **New:** "Checks VPN users' device posture. Centralises firewall admin authentication: TACACS+ for ASA, RADIUS for Management Center and FTD."
- **Reason:** The same issue as change 1.
- **Evidence:** as change 1.

### 3. security.md: Management Center backup method (Firewalls > Patch and lifecycle)
- **Old:** "Use Management Center's scheduled backups to a remote server, or a validated backup tool such as [Backup Assure](add-ons.html#backup-assure) (third-party)."
- **New:** "Schedule regular Management Center backups and copy them to secured storage, or use a validated backup tool such as [Backup Assure](add-ons.html#backup-assure) (third-party). Cisco's Management Center hardening guide doesn't recommend automatic remote backup storage on a hardened system, because that connection can't be secured."
- **Reason:** Cisco's FMC 10.0 hardening guide says of automatic remote backup storage: "Using this feature is not recommended for a hardened system because the connection between the Firewall Management Center and the remote storage device cannot be secured." The guide was recommending the opposite.
- **Evidence:** https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/management_center/cisco-secure-firewall-management-center-hardening-guide-v10.html

### 4. security.md: VPN TLS settings are device-wide (Remote access VPN > Control access)
- **Old:** "**Set TLS 1.2 as the minimum and remove weak ciphers.** Apply the same settings to every connection profile."
- **New:** "**Set TLS 1.2 as the minimum and remove weak ciphers.** These are device-wide settings, not per connection profile: `ssl server-version` and `ssl cipher` on ASA, and the SSL platform settings on FTD."
- **Reason:** On ASA, the minimum TLS version and cipher list are global configuration commands, not connection profile (tunnel-group) settings. On FTD they are set in platform settings.
- **Evidence:** https://www.cisco.com/c/en/us/td/docs/security/asa/asa-cli-reference/S/asa-command-ref-S/so-st-commands.html (ssl server-version, global configuration mode) ; https://www.cisco.com/c/en/us/td/docs/security/asa/asa919/configuration/vpn/asa-919-vpn-config/vpn-params.html

### 5. security.md: x90 Secure Email and Web Manager models were ambiguous (Email gateway > Patch and lifecycle)
- **Old:** "**Replace x90 hardware (C190, C390, C690 and M-series).**"
- **New:** "**Replace x90 hardware (C190, C390, C690, M190, M390 and M690).**"
- **Reason:** The EOL notice covers only the M190, M390 and M690 (including the X, 1G and 10G variants). "M-series" would also take in M195, M395 and M695, which are still supported.
- **Evidence:** https://www.cisco.com/c/en/us/products/collateral/security/email-security-appliance/eos-eol-notice-c51-742450.html

### 6. security.md: start date of the email gateway attacks (page intro)
- **Old:** "Cisco firewalls and email gateways have both been targeted by attackers exploiting unpatched flaws since 2024."
- **New:** "Attackers have exploited unpatched flaws in Cisco firewalls since 2024, and in Cisco email gateways since late 2025."
- **Reason:** Firewall exploitation (ArcaneDoor) began in 2024. The first exploited email gateway flaw in this period, CVE-2025-20393, dates from November–December 2025. The old wording dated both to 2024.
- **Evidence:** https://sec.cloudapps.cisco.com/security/center/resources/asa_ftd_continued_attacks ; https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sma-attack-N9bf4

### 7. collaboration.md: CUBE default trust setting misnamed (Calling edge > Stop toll fraud)
- **Old:** "**Keep silent-discard and the IP trust list enabled.** `silent-discard untrusted` and the `ip address trusted list` are on by default; check no one has turned them off."
- **New:** "**Keep silent-discard and IP address trust checking enabled.** `silent-discard untrusted` and `ip address trusted authenticate` are on by default; check no one has turned them off. Add any extra SIP peers with `ip address trusted list`."
- **Reason:** The default behaviour is IP address trust authentication, with trust taken from dial-peer session targets and server groups. `ip address trusted list` is where you add extra peers by hand; it isn't a setting that is "on" by default. Cisco warns against `no ip address trusted authenticate`, and silent discard is the default.
- **Evidence:** https://www.cisco.com/c/en/us/support/docs/unified-communications/unified-border-element/220380-cisco-guide-to-harden-cisco-unified-bord.html

### 8. data-centre.md: overstated plural (Standalone Nexus > Patch and lifecycle)
- **Old:** "Recent NX-OS hardening advisories have had no workarounds, so upgrading is the fix."
- **New:** "Cisco's October 2026 NX-OS hardening release has no workarounds, so upgrading is the fix."
- **Reason:** Only one NX-OS Security Hardening Release (cisco-sa-hardening-nxosw1-cWzSbtR, 7 Oct 2026) is documented, so the plural was unsupported.
- **Evidence:** https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-hardening-nxosw1-cWzSbtR.html

### 9. data-centre.md: impractical timing for the CIMC password change (UCS > Lock down management)
- **Old:** "**Change every CIMC default password.** Do this before a server is connected to any network."
- **New:** "**Change every CIMC default password.** Do this at first setup, before CIMC is reachable from a shared network."
- **Reason:** Cisco's guide says to change default passwords and never leave them blank, but gives no "before any network" rule. CIMC is usually first reached over its management network, so the old wording couldn't be followed literally. The new wording keeps the intent.
- **Evidence:** https://www.cisco.com/c/en/us/products/collateral/servers-unified-computing/compute-security-hardening-guide-standalone-wp.html ("make sure that any default passwords are changed…"; "Should not be blank for local user and admin accounts")

## Claims checked and confirmed

### Checked live in this pass
- IOS XE bundle boot mode is discontinued after Release 27.01; install mode is the only option after that (bulletin updated 31 Mar 2026). https://www.cisco.com/c/en/us/products/collateral/ios-nx-os-software/ios-xe-17/ios-xe-bundle-boot-pb.html
- ISE 3.3 native Duo MFA covers TACACS+ admin access and VPN (RADIUS), push or phone only. https://www.cisco.com/c/en/us/support/docs/security/identity-services-engine-33/221232-configure-ise-3-3-native-multi-factor-au.html
- The email gateway AMP file-write advisory includes compromise checks (`grep "System Security" system_logs`). So does each of the three exploited-flaw advisories, which supports "Each exploited-flaw advisory lists log searches". https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-afw-zqYJkjxp
- Email gateway fixed releases for that flaw are 15.5.5-014 and 16.5.0-780; 16.0 must migrate; Secure Email and Web Manager is not affected. https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-afw-zqYJkjxp
- The C190/C390/C690 last date of support is 30 Sep 2025. https://www.cisco.com/c/en/us/products/collateral/security/email-security-appliance/eos-eol-notice-c51-742450.html
- CUBE silently discards calls that fail the IP trust check by default (`silent-discard untrusted`). https://www.cisco.com/c/en/us/support/docs/unified-communications/unified-border-element/220380-cisco-guide-to-harden-cisco-unified-bord.html
- CUBE guidance is to disable UDP/TCP 5060 once TLS is used on all legs, and to route known number ranges, not catch-all patterns. Same URL.
- The FMC hardening guide recommends regular backups (Administration > Advanced > Backup & Restore) and restricting management access to specific IP addresses. https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/management_center/cisco-secure-firewall-management-center-hardening-guide-v10.html
- On ASA, `ssl server-version` is a global configuration command. https://www.cisco.com/c/en/us/td/docs/security/asa/asa-cli-reference/S/asa-command-ref-S/so-st-commands.html
- The UCS standalone hardening guide says to change default passwords and covers secure boot with a hardware root of trust. https://www.cisco.com/c/en/us/products/collateral/servers-unified-computing/compute-security-hardening-guide-standalone-wp.html

### Confirmed against the findings files (already verified there)
Network (findings-network.md, findings-products.md):
- The 3650 LDoS is 31 Oct 2026, 3850 copper/PoE 31 Oct 2025, 3850 fibre 30 Apr 2027 and 2960-X 31 Oct 2027; there is no hardened 16.12. https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-iosxe-V8NMuMZJ
- The 2960-X runs classic IOS 15.x. Same findings.
- The August 2026 IOS XE hardening release is Critical, with no workarounds. https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-iosxe-V8NMuMZJ
- `show software authenticity`, type 9 (scrypt), SSHv2, SNMPv3, authenticated NTP and `no vstack` are in the IOS XE hardening guide. https://sec.cloudapps.cisco.com/security/center/resources/IOS_XE_hardening
- `no ip http server`, `no ip http secure-server` and the `ip http (secure-)active-session-modules none` commands with an access-class are correct, and the web UI was the 2023 attack vector. https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-iosxe-webui-privesc-j22SaA4z.html
- Catalyst 9000 attaches `system-cpp-policy` by default. findings-network.md
- IOS XE `archive` (path plus write-memory) is a native backup option. findings-products.md
- Live Protect on IOS XE covers C9350/C9550/C9610 on 26.2.1+ with Network Essentials. Standalone switches load shields manually from software.cisco.com. https://www.ciscolive.com/c/dam/r/ciscolive/global-event/docs/2026/pdf/BRKENS-2615.pdf
- Live Protect is supported on Catalyst 9800 controllers on 26.2.1. https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/26-2/release-notes/rn-26-2-x-9800.html
- Catalyst Center 3.3.1 is a controlled-availability release that supports Live Protect. https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/release-notes/cisco-catalyst-center-release-notes-3-3-x.html
- Catalyst Center security guide items are confirmed: private network, interface separation, CA certificate, HTTPS proxy, SFTP compatibility mode, disaster recovery, legacy devices and weak ciphers, Security Advisories, and audit logs to syslog. https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/dna-center/hardening_guide/b_cisco_catalyst_center_security_best_practices_guide.html
- Catalyst Center supports ISE external authentication over TACACS+/RADIUS, SUPER-ADMIN-ROLE and a backup encryption passphrase. Same URL and findings-products.md.
- Meraki Dashboard device-config IOS XE upgrades require install mode, are limited to 50 switches, and have no ISSU/xFSU or rollback. https://documentation.meraki.com/Switching/Cloud_Management_with_IOS_XE/Operate_and_Maintain/Schedule_and_Monitor_IOS_XE_Firmware_Upgrades_for_Device_Config_Mode_Switches
- Cloud Monitoring for Catalyst reached end of service on 31 Mar 2026. https://documentation.meraki.com/Cloud_Monitoring_for_Catalyst/End-of-Service_for_cloud_monitoring_and_onboarding_application
- In Meraki, Live Protect is early access and beta, needs Cloud Config, covers C9350/C9550, is included in Essentials, and sits under Security > Security Advisories > Live Protect Shields. https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide
- The Meraki tunnel advisory affects 9200/9300/MS390/CW9800H1, has no workarounds and is checked with `show meraki connect brief`. https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-iosxe_infodis-6J847uEB
- Meraki security settings (except idle timeout) don't apply to SAML admins, and two full org admins are recommended. https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Menu/Organization_Settings
- Converting a switch to Cloud Config removes the CLI config and reverting needs Meraki Support; DHCP Guard and DAI are network-wide on "DHCP servers & ARP"; STP guard is set per port. findings-network.md
- The Meraki API is on by default and can't be disabled. The org-wide API IP restriction is bypassed by OAuth. Keys never expire, with at most two per admin. https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/How_to_Use_the_Cisco_Meraki_Dashboard_API
- MX Threat Protection needs the Advanced Security or Secure SD-WAN Plus licence. https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/Content_Filtering_and_Threat_Protection/Threat_Protection
- The local status page password is set under Network-wide > General and is required for networks created after 1 Aug 2025. findings-network.md

Data centre (findings-datacentre.md, findings-products.md):
- NX-OS Live Protect needs 10.6(1)F+ and Essentials. The 10.6(2)F platform list, `nxsecure` and `show nxsecure log` are confirmed. In Nexus Dashboard it needs managed-mode fabrics, telemetry and Intersight or an air-gapped upload. https://www.cisco.com/c/en/us/products/collateral/ios-nx-os-software/nx-os-software/solution-overview-nx-os-live-protect.html ; https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/device-security-advisories.html
- Bash is a separate feature and off by default; NX-API can bind to the management VRF and uses TLSv1.2 by default; strict CoPP is the default. https://sec.cloudapps.cisco.com/security/center/resources/securing_nx_os.html
- CISA CM0148 (disable Guest Shell). https://www.cisa.gov/eviction-strategies-tool/info-countermeasures/CM0148
- Nexus Dashboard 4.2 and earlier must migrate. Fixed release is 4.3.1.175. https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-ndw1-psFvnrg
- ND 4.3.1 auth realms are confirmed: Duo is the only MFA client, through OIDC. Also confirmed: Verify Peer Certificate, TLS 1.2 minimum with a 1.3 option, 20-minute web session timeout, CyberArk credential store, and encrypted remote backups. https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/configuring-users-and-security.html
- APIC supports Duo MFA from 5.0(1), and ACI VRFs are enforced by default. https://www.cisco.com/c/en/us/td/docs/dcn/whitepapers/cisco-aci-hardening.html
- The NX-OS October 2026 hardening release also covers ACI-mode switches and UCS fabric interconnects. https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-hardening-nxosw1-cWzSbtR.html
- The CIMC auth bypass gives an unauthenticated attacker Admin access. https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-cimc-auth-bypass-AgG2BxTn.html
- Cisco recommends disabling IPMI over LAN and cipher suite 0. https://sec.cloudapps.cisco.com/security/center/resources/ipmi_vulnerabilities.html
- Intersight: "Configuration from Intersight only" needs Allow Control and ends sessions, after which local users are effectively read-only. The Intersight syslog policy sends SEL only. Duo works through the Authentication Proxy, and RBAC and audit logs are available. https://www.cisco.com/c/en/us/products/collateral/cloud-systems-management/intersight/compute-intersight-hardening-guide-wp.html
- UCS Manager supports Duo through the Authentication Proxy and LDAP/RADIUS/TACACS+. https://www.cisco.com/c/en/us/products/collateral/servers-unified-computing/compute-ucs-manager-hardening-guide.html
- Hypershield provides L3/L4 segmentation in N9300 Smart Switch DPUs. https://www.cisco.com/c/en/us/td/docs/security/hypershield/release-notes/Cisco-Hypershield-Release-notes.html

Security (findings-firewall-vpn.md, findings-email-web.md):
- ArcaneDoor ran 2024–2025, with 2026 VPN DoS flaws and three exploited FMC flaws (one used by Interlock). FIRESTARTER survives the Sept 2025 fixes, and a cold power removal clears it but `reload` doesn't. https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-persist-CISAED25-03
- Every ASA 5500-X passed LDoS by 31 Aug 2026. https://www.cisco.com/c/en/us/products/collateral/security/asa-5500-series-next-generation-firewalls/eos-eol-notice-c51-744798.html
- The VPN threat detection minimum releases and the 5500-X software ceilings (9.12/9.14) are confirmed; syslog 113005/113015/716039 are logged at level 6. https://www.cisco.com/c/en/us/support/docs/security/secure-firewall-threat-defense/221806-password-spray-attacks-impacting-custome.html
- Control-plane ACL syntax: on FTD it needs FlexConfig, it filters to-the-box traffic and has no implicit deny. ASA `http`/`ssh` permits are confirmed. findings-firewall-vpn.md
- The clientless portal was removed in ASA 9.17(1). https://www.cisco.com/c/en/us/td/docs/security/asa/compatibility/asa-vpn-compatibility.html
- Default profile guidance is confirmed: certificate-only or a sinkhole, no secondary authentication, and HostScan off (optional). `no tunnel-group-list enable`, group URLs and simultaneous-login limits are also confirmed. https://www.cisco.com/c/en/us/support/docs/security/secure-client/221880-implement-hardening-measures-for-secure.html
- The ASA master passphrase encrypts stored passwords and the failover key. https://sec.cloudapps.cisco.com/security/center/resources/firewall_best_practices
- Email gateway: three KEV-listed flaws Sep–Dec 2026, two of them root-level needing AsyncOS and one needing the Anti-Spam engine. `antispamupdate … force` needs no reboot. https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW
- The Dec 2025 spam quarantine exploit also hit Secure Email and Web Manager, and Cisco's hardening recommendations come from that advisory. https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sma-attack-N9bf4
- The email gateway supports SAML 2.0 with Duo as the IdP. https://www.cisco.com/c/en/us/support/docs/security/cloud-email-security/226137-configure-duo-idp-saml-sso-for-esa-and.html
- Host Access Table: SUSPECTLIST maps to THROTTLED and UNKNOWNLIST to ACCEPTED; SPF/DKIM/DMARC and outbreak filters are in the gold configuration. https://cisco.com/c/en/us/support/docs/security/cloud-email-security/210890-Configuration-Best-Practices-for-CES-ESA.html
- Secure Web Appliance: M1 with split routing, on-box key generation with an enterprise CA, invalid certificates set to at least Decrypt, Kerberos preferred, and basic auth only with encryption. https://www.cisco.com/c/en/us/support/docs/security/secure-web-appliance/220375-use-secure-web-appliance-best-practices.html
- S-Series LDoS: x90 on 30 Jun 2024, x95 on 31 Mar 2029, and x96 on 30 Jun 2031 (replaced by S198/S398/S698). https://www.cisco.com/c/en/us/products/collateral/security/web-security-appliance/secure-web-x96-hardware-app-eol.html
- The Splunk add-on uses the `cisco:wsa:w3c` sourcetype. https://docs.splunk.com/Documentation/AddOns/latest/CiscoWSA/Datatypes
- Secure Email Threat Defense has a gateway mode for Google Workspace. https://www.cisco.com/c/en/us/products/collateral/security/cloud-email-security/secure-email-threat-defense-ds.html

Collaboration (findings-collaboration.md):
- Mixed mode needs export-controlled functionality, and SIP OAuth works without mixed mode or CAPF. https://www.cisco.com/c/en/us/support/docs/unified-communications/jabber/215572-cisco-jabber-and-sip-oauth-mode.html
- Block OffNet to OffNet Transfer (default False) and Drop Ad Hoc Conference are confirmed; Unity Connection default tables assume NANP with access code 9. findings-collaboration.md
- Webex Calling: international and premium calls are blocked by default. Allow, Block, Authorization Code and Auto-transfer are the options, along with "Allow transfer/forwards" and 1,000 authorisation codes per location. https://help.webex.com/en-us/article/nt2lz3d
- Webex Calling voicemail PINs are 6–30 digits, with a fixed 3-attempt lockout. https://help.webex.com/en-us/article/WBX9000036514
- The IdP certificate action applies only with trust anchors. https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-webex-cui-cert-8jSZYhWL
- Dedicated Instance: at least 10 days' notice, respond within 2–3 days, one reschedule at least a week ahead, security fixes can't be moved, and no scanning. https://help.webex.com/en-us/article/ntqlhe1/Partner-operations-guide
- Webex Contact Center: pause/resume is under Tenant settings > Security (off by default), and masking is on-screen only. https://help.webex.com/en-us/article/3srgv1
- RoomOS: HTTP Mode, SSH Mode, SNMP Mode, SettingsMenu Mode, AutoAnswer (off by default) and SIP ListenPort Off are confirmed. A passphrase is mandatory on current releases and there is no PC-port setting. https://www.cisco.com/c/dam/en/us/td/docs/telepresence/endpoint/roomos-2602/api-reference-guide-roomos-2602.pdf
- Expressway: automated intrusion protection, the TLS 1.2 default in X15.5, and the "Automated Protection in MRA Deployments" section are confirmed. https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/expressway/admin_guide/X15-5/exwy_b_cisco-expressway-administrator-guide-x155.html
- Pro Pack (HDS, BYOK, restrictions) and Extended Security Pack (malware scanning and Cloudlock DLP) are confirmed. https://help.webex.com/en-us/article/np3c1rm/Pro-Pack-For-Control-Hub ; https://help.webex.com/en-us/article/yr6g4bb
- The Webex Add-on for Splunk imports admin audit, sign-in audit and call history. https://splunkbase.splunk.com/app/8365

## Left as is (judged reasonable, no Cisco-specific claim to verify)
Generic rationale and routine-practice bullets: quarterly reviews, alerting, break-glass accounts, Australian 0011/19xx patterns (from the finding's suggested fix), "Keep full administrators to two or three people", CUCM credential policy and auto-registration, and Agent Desktop idle timeouts.
