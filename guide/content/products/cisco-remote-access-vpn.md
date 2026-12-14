---
title: Remote access VPN
vendor: cisco
practice: security
order: 15
---

ASA and FTD remote access VPN headends with Cisco Secure Client (formerly AnyConnect). Where you can, replace the VPN with zero trust access ([Cisco Secure Access](add-ons-cisco.html#secure-access)).

::: warning
**Actively attacked.** Large password spray campaigns against VPN login pages; in 2026, exploited VPN denial-of-service flaws, one triggered through secondary authentication on the default connection profiles. Fixed releases and interim mitigations: [Current threats](current-threats-cisco.html#cybersecurity).
:::

## Discover

::: checklist
- **List every VPN headend, release and public address.** Management Center: Devices > Device Management; ASA and FTD: `show version`.
- **List which interfaces run VPN services.** ASA: `show running-config webvpn`, `show running-config crypto ikev2`.
- **Know who is connected.** `show vpn-sessiondb anyconnect`.
- **Find VPN portals exposed by mistake.** External scan of your public ranges for SSL VPN and IKE. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Check headend releases against every VPN advisory.** Cisco Software Checker (ASA, FTD), or the [openVuln API](https://developer.cisco.com/docs/psirt/).
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#cybersecurity). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Upgrade every headend to the fixed release for each VPN advisory.** Fixed releases: [Current threats](current-threats-cisco.html#cybersecurity).
- **Run a release with VPN threat detection; replace hardware that can't.** ASA 9.16(4)67, 9.17(1)45, 9.18(4)40, 9.19(1)37, 9.20(3), 9.22(1.1) or later; FTD 7.0.6.3, 7.2.9, 7.4.2.1, 7.6.0 or later (not FTD 7.1 or 7.3). ASA 5512-X, 5515-X and 5585-X stop at 9.12; 5525-X, 5545-X and 5555-X at 9.14.
- **ASA 9.17+; disable VPN services you don't need.** Clientless SSL VPN portal removed in ASA 9.17(1); FTD never had it. Disable SSL VPN and IKEv2 client services on interfaces that don't need them.
- **Control-plane ACL to block known bad sources from VPN services.** FTD needs FlexConfig. Syntax: [firewall checklist](cisco-firewall.html).
- **Hide the connection profile list.** Group URLs instead of group aliases. ASA, under `tunnel-group <name> webvpn-attributes`: `no group-alias <name>`, `group-url https://<fqdn>/<name> enable`; under `webvpn`: `no tunnel-group-list enable`. FTD: connection profile Aliases tab.
- **Keep Cisco Secure Client current on every endpoint.** Update it with the headend.
- **Pre-approve an emergency change: headends are internet-facing.** 48 hours. [Essential Eight timeframes](framework.html#e8).
- **FTD HA pairs: upgrade the standby first (Management Center wizard).** Administration > Upgrades & updates > Product Upgrades. See [Network firmware and appliance updates](patch-network-firmware.html).
:::

## Harden

### User authentication

::: checklist
- **MFA on every VPN connection (Cisco Duo).**
- **Certificate authentication for managed devices.**
- **Lock DefaultRAGroup and DefaultWEBVPNGroup.** Certificate-only (or a sinkhole AAA server) and no secondary authentication. ASA: `authentication certificate` under `tunnel-group <DefaultRAGroup|DefaultWEBVPNGroup> webvpn-attributes`.
- **Optional (per Cisco): turn off HostScan/Secure Firewall Posture on the unused default profiles.** ASA: `without-csd`. Stops unauthenticated attackers forcing endpoint scans that exhaust the headend.
- **Tie VPN access to group membership.** Access ends when someone leaves or changes role.
- **One session per user.** ASA group policy: `vpn-simultaneous-logins 1`. A second simultaneous session signals a stolen credential.
:::

### Access control

::: checklist
- **Check device posture before granting access (Cisco ISE).**
- **Per-group access lists to only the apps each group needs.** Not full network access.
- **Idle and maximum session timeouts.** ASA group policy: `vpn-idle-timeout`, `vpn-session-timeout`. No longer than a working day.
- **Minimum TLS 1.2; remove weak ciphers.** Device-wide, not per profile: ASA `ssl server-version` and `ssl cipher`; FTD SSL platform settings.
:::

### Drift

::: checklist
- **Compare connection profiles and group policies with the baseline on a schedule.** ASA: `show running-config tunnel-group`, `show running-config group-policy`; FTD: Compare Policies and Deploy > Deployment History. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
:::

## Validate

::: checklist
- **Enable VPN threat detection to shun repeat failures.** ASA: `threat-detection service invalid-vpn-access`, `threat-detection service remote-access-client-initiations hold-down <minutes> threshold <count>`, `threat-detection service remote-access-authentication hold-down <minutes> threshold <count>`.
- **Alert on bursts of failed logins (syslog 113005, 113015, 716039) at level 6 (informational).** 113015: local user database only; RADIUS, LDAP and SAML rejections: 113005; WebVPN group rejections: 716039.
- **VPN syslog and session records to your SIEM (Splunk).** Enough history to trace a compromised account's sessions.
- **Investigate any unexpected headend reload.** Recent attacks have caused reloads.
- **Quarterly: review VPN users and connection profiles.**
- **After each patch window, confirm every headend runs the fixed release.** `show version`; Devices > Device Management.
- **After each upgrade, confirm the default profiles are still locked.** `show run tunnel-group` for DefaultRAGroup and DefaultWEBVPNGroup.
- **Rescan the VPN addresses from the internet.** See [Exposure validation](validate-exposure-tenable.html).
:::

::: sources
**Sources:** [Mitigate Password Spray Attacks on Remote VPN Secure Firewall](https://www.cisco.com/c/en/us/support/docs/security/secure-firewall-threat-defense/221806-password-spray-attacks-impacting-custome.html) · [Implement Hardening Measures for Secure Client AnyConnect VPN](https://www.cisco.com/c/en/us/support/docs/security/secure-client/221880-implement-hardening-measures-for-secure.html) · [Cisco Secure Firewall Threat Defense Hardening Guide, Version 10.0](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/threat_defense/cisco-secure-firewall-threat-defense-hardening-guide-v10.html)
· [Threat Defense Upgrade Guide for Management Center 10.0: Upgrade Threat Defense](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/upgrade/management-center/100/upgrade-management-center-10-0/upgrade-threat-defense.html) · [Verify ASA Remote Access VPN Configuration](https://docs.manage.security.cisco.com/t_verify-remote-access-vpn-configuration-of-asa.html) · [View Deployment History](https://docs.manage.security.cisco.com/cdfmc/t_view_deployment_history.html) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model)
:::
