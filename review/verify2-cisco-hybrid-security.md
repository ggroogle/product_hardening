# Verification log: Cisco hybrid cloud and security product pages (second pass)

Date: 2026-12-12. Scope: cisco-nexus-standalone.md, cisco-nexus-dashboard.md, cisco-ucs.md, cisco-firewall.md, cisco-remote-access-vpn.md, cisco-email-gateway.md, cisco-web-appliance.md (guide/content/products/). Compared against the pre-rewrite text at commit 55dc9de and the rewrite log review/rewrite-cisco-hybrid-security.md. build.py not run.

## Changes made

| File | Old → new | Reason | Evidence |
|---|---|---|---|
| cisco-nexus-standalone.md | `show nxsecure log` → `show nxsecure policy status` (Hits column), `show nxsecure log <policy-id>` | `show nxsecure log` takes a policy ID; hit counts come from `show nxsecure policy status`. | https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus9000/106x/configuration/security/cisco-nexus-9000-series-nx-os-security-configuration-guide-release-106x/m-secure-nx-os-with-live-protect.html |
| cisco-firewall.md | "image signature checks won't find an implant" → "image signature checks alone won't find an implant" | Condensing dropped "alone" from the original. Without it, the line says signature checks are useless. | Original text (55dc9de); https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-persist-CISAED25-03 |
| cisco-firewall.md | "FMC and FTD: LDAP or RADIUS only." → "FMC web interface: SAML SSO (e.g. Duo, FMC 6.7+), LDAP or RADIUS; FTD: LDAP or RADIUS." | Flag 1 was right. FMC supports SAML SSO from 6.7 (Administration > Users > Single Sign-On), with Duo as the IdP. | https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/usecase/b_enable-saml-sso-for-fmc-using-duo.html |
| cisco-remote-access-vpn.md | "Group URLs instead of group aliases: `no group-alias <name>`, `group-url https://<fqdn>/<name> enable`. ASA: `no tunnel-group-list enable`." → "Group URLs instead of group aliases. ASA, under `tunnel-group <name> webvpn-attributes`: `no group-alias <name>`, `group-url https://<fqdn>/<name> enable`; under `webvpn`: `no tunnel-group-list enable`. FTD: connection profile Aliases tab." | The command syntax was right, but the line gave no config mode. It also implied the alias commands apply to FTD as written, when FTD makes this change in FMC. | https://www.cisco.com/c/en/us/support/docs/security/secure-client/221880-implement-hardening-measures-for-secure.html; https://www.cisco.com/c/en/us/support/docs/security/asa-5500-x-series-next-generation-firewalls/98580-enable-group-dropdown.html |
| cisco-email-gateway.md | `antispamupdate ironport\|multiscan force` → `antispamupdate ironport force` (Intelligent Multi-Scan: `antispamupdate multiscan force`) | The advisory gives two separate commands. The pipe form fails if pasted as written. | https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW |

## Added items from the rewrite log: verified

| File | Item | Result | Evidence |
|---|---|---|---|
| nexus-standalone | `show policy-map interface control-plane` | Confirmed: "Display packet-level statistics for all classes that are part of the applied CoPP policy". Default is `copp-system-p-policy-strict`. | NX-OS 10.6 Security Config Guide, CoPP chapter (m-configuring-copp.html) |
| nexus-standalone | `no feature nxapi` | Confirmed ("Disables NX-API"). | NX-OS 10.6 Programmability Guide, NX-API CLI chapter (m-nx-api-cli.html) |
| nexus-standalone | `no feature bash-shell` (off by default) | Confirmed. Bash is enabled with `feature bash-shell`, which must be enabled explicitly. | Programmability Guide 10.6, Shells and Scripting (m-bash.html) |
| nexus-standalone | `guestshell destroy` | Confirmed ("Deactivates and uninstalls the Guest Shell"). Guest Shell is on by default on systems with more than 4 GB RAM. | Programmability Guide 10.6, Guest Shell (m-guest-shell.html); NX-OS Hardening Guide |
| nexus-standalone | `no feature telnet` | Confirmed. | https://sec.cloudapps.cisco.com/security/center/resources/securing_nx_os.html |
| nexus-standalone | `nxapi use-vrf management`; TLSv1.2 default | Confirmed. Syntax is `nxapi use-vrf <vrf>`, and "Beginning with Cisco NX-OS Release 9.3(2), only TLSv1.2 is enabled by default". | m-nx-api-cli.html |
| firewall | `key config-key password-encryption`, then `password encryption aes` | Confirmed. Full syntax is `key config-key password-encryption [new_passphrase [old_passphrase]]`. Failover is among the features protected. | https://www.cisco.com/c/en/us/td/docs/security/asa/asa924/configuration/general/asa-924-general-config/basic-hostname-pw.html |
| remote-access-vpn | `no group-alias <name>`, `group-url https://<fqdn>/<name> enable` | Confirmed (tunnel-group webvpn-attributes). Context added (see Changes). | 221880 |
| remote-access-vpn | `authentication certificate` under `tunnel-group DefaultRAGroup/DefaultWEBVPNGroup webvpn-attributes` | Confirmed verbatim. | 221880 |
| remote-access-vpn | `without-csd` | Confirmed verbatim (tunnel-group webvpn-attributes, no keyword). Cisco: "only necessary if you have Hostscan / Secure Firewall Posture". | 221880 |
| remote-access-vpn | `vpn-simultaneous-logins 1` | Confirmed. Syntax is `vpn-simultaneous-logins integer`; the default is 3. | https://www.cisco.com/c/en/us/td/docs/security/asa/asa922/configuration/vpn/asa-922-vpn-config/vpn-groups.html |
| remote-access-vpn | `vpn-idle-timeout`, `vpn-session-timeout` | Confirmed: `[no] vpn-idle-timeout {minutes \| none}`, `[no] vpn-session-timeout {minutes \| none}`. | vpn-groups.html (ASA 9.22) |
| remote-access-vpn | Three `threat-detection service` commands | Confirmed verbatim, including `hold-down minutes threshold count`. The feature arrived in 9.20(3). | https://www.cisco.com/c/en/us/td/docs/security/asa/asa922/configuration/firewall/asa-922-firewall-config/conns-threat.html |
| remote-access-vpn | Cross-link to cisco-firewall.html for control-plane ACL syntax | Confirmed. The firewall page has the syntax. | cisco-firewall.md |
| email-gateway | `System Administration > Configuration File` | Confirmed: the page exists on Secure Email Gateway and lists and loads saved configuration files. | https://www.cisco.com/c/en/us/support/docs/security/secure-email-virtual-gateway/220376-export-and-import-esa-hat-to-add-multipl.html |
| email-gateway | `Mail Policies > HAT Overview` | Confirmed. | 220376 |
| web-appliance | `System Administration > Configuration File` | Confirmed: "Saving the Appliance Configuration File", Step 1. Also holds Enable Config Backup. | https://www.cisco.com/c/en/us/td/docs/security/wsa/wsa-16-0/user-guide/swa-userguide-16-0/m-system-settings.html |
| web-appliance | `Security Services > HTTPS Proxy` | Confirmed ("navigate to Security Services and choose HTTPS Proxy"). | https://cisco.com/c/en/us/support/docs/security/secure-web-appliance/220474-configure-decryption-certificate-in-secu.html |

None of the 15 added items had to be removed.

## Flagged claims: resolved

1. **FMC/FTD "LDAP or RADIUS only".** Wrong for the FMC web interface, which also supports SAML SSO from 6.7. Text fixed (see Changes). The FMC hardening guide 10.0 mentions only LDAP and RADIUS, which is likely where the original claim came from.
2. **Secure Web Appliance invalid certificates at least Decrypt, so users see a block page.** Correct. Cisco says "All invalid certificate options must be set to at least Decrypt", "Revoked certificates must be dropped", "Monitor must not be used", and "Enabling Decrypt for EUN allows the SWA to present a block page". Source: https://www.cisco.com/c/en/us/support/docs/security/secure-web-appliance/220375-use-secure-web-appliance-best-practices.html
3. **S190/S390/S690 support ended 30 June 2024.** Correct. EoL notice C51-742450 gives 30 September 2025 for the x90 range, with an asterisk: the extension does not apply to WSA-S190/S390/S690, whose last date of support is 30 June 2024. The email page's 30 September 2025 for C/M x90 is also correct. The x95 date (31 March 2029) and the x96 date (30 June 2031, replaced by S198/S398/S698) were also confirmed. Sources: https://www.cisco.com/c/en/us/products/collateral/security/email-security-appliance/eos-eol-notice-c51-742450.html · https://www.cisco.com/c/en/us/products/collateral/security/web-security-appliance/secure-web-x95-hardware-app-eol.html · https://www.cisco.com/c/en/us/products/collateral/security/web-security-appliance/secure-web-x96-hardware-app-eol.html
4. **ISE 3.3 Patch 1 native Duo MFA for TACACS+ (push or phone only).** Correct. Cisco says: "From Version 3.3 Patch 1, ISE can be configured for native integrations with Duo services". The supported use cases are "VPN user authentication" and "TACACS+ admin access authentication", and "Only Duo push and phone are supported as a second-factor authentication method." Source: https://www.cisco.com/c/en/us/support/docs/security/identity-services-engine-33/221232-configure-ise-3-3-native-multi-factor-au.html

## Other commands, paths and settings confirmed

- ASA `access-group <acl> in interface outside control-plane`; FTD needs FlexConfig from 7.0; no implicit deny. Sources: Cisco 221457, ASA access-list guide.
- ASA `no tunnel-group-list enable` is under `webvpn` mode. Source: Cisco 98580.
- ASA VPN threat detection minimum releases (9.16(4)67 … 9.22(1.1); FTD 7.0.6.3, 7.2.9, 7.4.2.1, 7.6.0; not 7.1/7.3). Syslog 113005/113015/716039, all level 6. Source: Cisco 221806.
- Anti-Spam engine update needs no reboot. Compromise check: `grep "System Security" system_logs`. Source: cisco-sa-esa-code-inj-8zUTerfW.
- Nexus Dashboard: "Verify Peer Certificate" option when adding a fabric, minimum TLS TLSv1.2 default with a TLSv1.3 option, separate SSL Ciphers field, 20-minute session timeout default, Duo as the only MFA client, AV-pair role mapping, CyberArk credential store. Source: ND 4.3.1 Configuring Users, Roles, and Security.
- NX-OS Live Protect: `nxsecure` CLI (`feature nxsecure`, `nxsecure policy …`). Source: NX-OS 10.6 Security Config Guide, Live Protect chapter.
- Intersight: SAML 2.0 SSO, Duo Authentication Proxy, and a syslog policy that covers only the SEL ("only the System Event Log (SEL) from the endpoint is covered in this policy"). Source: Intersight Hardening Guide. The Device Connector labels "Configuration from Intersight only" and "Allow Control" appear in Cisco's IMM configuration guide and IMM FI admin guide.
- CIMC secure remote syslog ("secure" checkbox). Source: Compute Standalone Hardening Guide.
- Secure Web Appliance: M1 on a dedicated network with split routing, Kerberos preferred, no basic auth without credential encryption, key generated on the appliance. Source: Cisco 220375.

## Meaning check

I compared all 146 controls with the 55dc9de text. Beyond the firewall "alone" fix above, the condensing kept the qualifiers ("where unused", "where the model supports it", "managed mode only", "(third-party)", "(FTD)", "Not for UCS Manager-managed servers", "Optional (per Cisco)", "local user database only") and the product scope. The Interlock ransomware fact moved from the firewall warning into the "Patch Management Center" control. That move is accurate, because the original tied Interlock to one of the three FMC flaws.

## Unresolved (for a human expert)

- **cisco-nexus-standalone.md and cisco-nexus-dashboard.md, Live Protect licence.** The 10.6 Security Config Guide says "Beginning with Release 10.6(2)F, Live Protect requires the NXOS_ESSENTIALS licence". It states no licence for 10.6(1)F. The pages say "Built into NX-OS 10.6(1)F+, needs an Essentials licence or higher". That is consistent with Cisco's solution overview but slightly broader than the config guide. Left as is.
- **cisco-nexus-dashboard.md, sign-in methods.** The ND 4.3.1 article lists local, LDAP, RADIUS and TACACS remote authentication, with OIDC (Okta/Entra ID) appearing only in the Duo MFA setup. The page lists "OIDC IdP … with Duo, TACACS+ (ISE) or LDAP over SSL" and leaves out RADIUS. The original said the same, so it was left unchanged. Consider adding RADIUS.
- **cisco-web-appliance.md, "NTLM can stay as fallback for non-domain-joined devices".** Not stated in Cisco 220375, which only says Kerberos is preferred over NTLMSSP. This is unchanged from the original and is not a syntax item, so it was left as is.
- **cisco-firewall.md, FTD control-plane ACL.** Cisco 221457 says FlexConfig is required "as of FMC/FTD Version 7.0". I found no newer native option, but recent FMC releases weren't checked exhaustively.
