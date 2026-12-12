---
title: Firewalls (Secure Firewall, ASA and Management Center)
vendor: cisco
practice: security
order: 14
---

Secure Firewall Threat Defense (FTD), Secure Firewall ASA, Firepower hardware and Management Center (FMC), at the edge or internal. VPN headends: also use the [remote access VPN](cisco-remote-access-vpn.html) checklist.

::: warning
**Under active, sustained attack.** ArcaneDoor has exploited ASA and FTD since 2024, continuing into 2025; in 2026, VPN denial-of-service flaws and three Management Center web interface flaws were exploited. The FIRESTARTER backdoor can survive the September 2025 fixes on some Firepower and Secure Firewall hardware. Fixed releases: [Current threats](current-threats-cisco.html#cybersecurity); history: [Continued Attacks Against Cisco Firewalls](https://sec.cloudapps.cisco.com/security/center/resources/asa_ftd_continued_attacks).
:::

## Patch

::: checklist
- **Patch every exploited ASA, FTD, FXOS and Management Center flaw.** Fixed release in the latest Cisco advisories, CISA KEV entries first: [Current threats](current-threats-cisco.html#cybersecurity).
- **Patch Management Center as fast as the firewalls.** Three FMC web interface flaws exploited in 2026, one by Interlock ransomware. A compromised FMC can push policy to every firewall.
- **Run Cisco's compromise checks on every firewall.** Per the [ED 25-03 advisory](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-persist-CISAED25-03); image signature checks alone won't find an implant below the ASA or FTD image. Reimage affected Firepower and Secure Firewall hardware as the advisory directs.
- **Positive check: reimage and rotate every credential.** Treat the config as untrusted; rotate all passwords, certificates and keys. `reload` doesn't clear the implant; a cold power removal does.
- **Replace every ASA 5500-X.** All models passed last date of support by 31 August 2026.
- **Subscribe the firewall team to Cisco PSIRT alerts.** ASA, FTD, FXOS and Management Center.
- **Back up Management Center off the appliance and test a restore.** Scheduled backups copied to secured storage, or [Backup Assure](add-ons-cisco.html#backup-assure) (third-party). The FMC hardening guide doesn't recommend automatic remote backup storage on a hardened system: that connection can't be secured.
:::

## Management access

::: checklist
- **Dedicated management interface and network.** Off the data interfaces and user networks.
- **No ASDM, SSH or HTTPS management on outside interfaces.** ASA: limit the `http` and `ssh` permit commands to management subnets.
- **Management Center web interface on the management network only.** Never internet or user networks.
- **Disable Telnet and HTTP management; minimum TLS 1.2.**
- **Central admin auth with MFA (Cisco ISE, Cisco Duo).** ASA: TACACS+, with accounting as a command log. FMC web interface: SAML SSO (e.g. Duo, FMC 6.7+), LDAP or RADIUS; FTD: LDAP or RADIUS. Named logins; remove shared local accounts.
- **One vaulted break-glass local account.** Only when central auth is unavailable.
:::

## Hardening

::: checklist
- **Control-plane ACL to block known bad sources from VPN services.** ASA: `access-group <acl> in interface outside control-plane`; FTD needs FlexConfig. Filters only traffic to the firewall itself (e.g. IKE, VPN); no implicit deny.
- **Remove any-any and unused rules; deny by default.** Every rule has an owner and business reason.
- **Filter outbound as well as inbound.**
- **SNMPv3 only; disable unused services.** Remove SNMPv1 and v2c communities.
- **Encrypt stored passwords and the failover key (ASA master passphrase).** `key config-key password-encryption`, then `password encryption aes`.
:::

## Monitoring

::: checklist
- **Intrusion prevention, malware protection and Talos feeds on every access control policy (FTD).**
- **Enable VPN threat detection against password spraying.** Releases and syslog IDs: [remote access VPN](cisco-remote-access-vpn.html).
- **NTP, and syslog to your SIEM (Splunk).**
- **Alert on admin logins, config changes and unexpected reboots.** Unexpected reloads have signalled exploitation in recent attacks.
- **Quarterly: review rules and admin accounts.** Remove stale rules and leavers' accounts.
:::

::: sources
**Sources:** [Cisco Secure Firewall Threat Defense Hardening Guide, Version 10.0](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/threat_defense/cisco-secure-firewall-threat-defense-hardening-guide-v10.html) · [Secure Firewall Management Center Hardening Guide 10.0](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/management_center/cisco-secure-firewall-management-center-hardening-guide-v10.html) · [Cisco Firewall Best Practices](https://sec.cloudapps.cisco.com/security/center/resources/firewall_best_practices) (ASA) · [NSA Cisco Firepower Hardening Guide](https://media.defense.gov/2023/Aug/02/2003272858/-1/-1/0/CTR_CISCO_FIREPOWER_HARDENING_GUIDE.PDF) · [Continued Attacks Against Cisco Firewalls](https://sec.cloudapps.cisco.com/security/center/resources/asa_ftd_continued_attacks) · [Cisco advisory cisco-sa-asaftd-persist-CISAED25-03](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-persist-CISAED25-03) · [CISA ED 25-03: Identify and Mitigate Potential Compromise of Cisco Devices](https://www.cisa.gov/news-events/directives/ed-25-03-identify-and-mitigate-potential-compromise-cisco-devices)
:::
