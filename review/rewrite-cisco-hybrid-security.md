# Rewrite log: Cisco hybrid cloud and security product pages (December 2026 format)

Date: 2026-12-12. Pre-rewrite copies: /tmp/claude-1000/s/042437175325/scratchpad/orig/ (scratchpad, may be cleared).

General changes on every page: scope intro cut to one or two lines; `::: note` Live Protect boxes removed and "Check with Cisco for current device support." folded into the Live Protect control; groups renamed to Patch / Management access or Admin access / Hardening / Monitoring; "why" sentences cut; all links and `::: sources` blocks kept unchanged. No E8 mappings existed on these pages.

## Control counts

| File | Before | After | Merged / removed |
|---|---|---|---|
| cisco-nexus-standalone.md | 20 | 20 | None |
| cisco-nexus-dashboard.md | 20 | 20 | None. "Lock down the cluster" renamed "Cluster" (product-specific group); "Control admin access" is "Admin access". |
| cisco-ucs.md | 21 | 21 | None |
| cisco-firewall.md | 23 | 23 | None. Interlock ransomware fact moved from the warning into the "Patch Management Center" control, to keep the warning short. |
| cisco-remote-access-vpn.md | 21 | 21 | None |
| cisco-email-gateway.md | 21 | 21 | None |
| cisco-web-appliance.md | 20 | 20 | None |
| **Total** | **146** | **146** | |

Context sentences dropped (no control lost): remote-access-vpn intro "VPN headends face the internet by design, so attackers target them with password spraying and with exploits against the SSL VPN web server" (password spraying stays in the warning); email-gateway "Spam quarantine exposed to the internet was the entry point for the December 2025 attack" (now only in the warning).

## Added commands, paths and links (need expert review)

| File | Added | Evidence |
|---|---|---|
| cisco-nexus-standalone.md | `show policy-map interface control-plane` (CoPP drops) | Standard NX-OS syntax |
| cisco-nexus-standalone.md | `no feature nxapi`, `no feature bash-shell`, `guestshell destroy`, `no feature telnet` | Standard NX-OS syntax |
| cisco-nexus-standalone.md | `nxapi use-vrf management` | Standard NX-OS syntax |
| cisco-firewall.md | `key config-key password-encryption`, then `password encryption aes` (ASA master passphrase) | Standard ASA syntax |
| cisco-remote-access-vpn.md | `no group-alias <name>`, `group-url https://<fqdn>/<name> enable` | https://www.cisco.com/c/en/us/support/docs/security/secure-client/221880-implement-hardening-measures-for-secure.html |
| cisco-remote-access-vpn.md | `authentication certificate` under `tunnel-group <DefaultRAGroup\|DefaultWEBVPNGroup> webvpn-attributes` | Same Cisco page (221880) |
| cisco-remote-access-vpn.md | `without-csd` (turn off HostScan on default profiles) | Same Cisco page (221880) |
| cisco-remote-access-vpn.md | `vpn-simultaneous-logins 1` (group policy) | Standard ASA syntax |
| cisco-remote-access-vpn.md | `vpn-idle-timeout`, `vpn-session-timeout` (group policy) | Standard ASA syntax |
| cisco-remote-access-vpn.md | `threat-detection service invalid-vpn-access`; `threat-detection service remote-access-client-initiations hold-down <minutes> threshold <count>`; `threat-detection service remote-access-authentication hold-down <minutes> threshold <count>` | https://www.cisco.com/c/en/us/td/docs/security/asa/asa922/configuration/firewall/asa-922-firewall-config/conns-threat.html |
| cisco-remote-access-vpn.md | Cross-link to [firewall checklist](cisco-firewall.html) for the control-plane ACL syntax | Link only; the syntax is on that page |
| cisco-email-gateway.md | `System Administration > Configuration File` (backup) | Standard AsyncOS (Secure Email Gateway) GUI path |
| cisco-email-gateway.md | `Mail Policies > HAT Overview` (SUSPECTLIST/THROTTLED) | Standard AsyncOS (Secure Email Gateway) GUI path |
| cisco-web-appliance.md | `System Administration > Configuration File` (backup) | Standard AsyncOS (Secure Web Appliance) GUI path |
| cisco-web-appliance.md | `Security Services > HTTPS Proxy` (decryption) | Standard AsyncOS (Secure Web Appliance) GUI path |

Total: 15 additions (14 commands or paths, 1 cross-link).

## Possible errors in the original (flagged, not fixed)

1. **cisco-firewall.md, central admin auth:** "Management Center and FTD support only LDAP or RADIUS for external admin authentication." Management Center also supports SAML 2.0 SSO for its web interface (since 6.7), which is the usual way to add Duo MFA. The "only" claim may be too strong for the FMC web UI. Kept as written.
2. **cisco-web-appliance.md, invalid certificates:** "Set each invalid-certificate option to at least Decrypt so users see a block page." Check against the Secure Web Appliance best practices doc that Decrypt (rather than Drop) is what produces the end-user notification page. Kept as written.
3. **cisco-web-appliance.md, x90 end of support:** S190/S390/S690 support "ended 30 June 2024", while the email page gives 30 September 2025 for C/M x90. A different date may be correct, but it's worth a recheck against the S-Series EoL notice. Kept as written.
4. **cisco-nexus-standalone.md, ISE + Duo:** "ISE 3.3 Patch 1 and later support Duo MFA natively for TACACS+ (push or phone only)". Native Duo integration in ISE 3.3 was introduced mainly for RADIUS flows. Confirm that TACACS+ device admin is covered. Kept as written.
