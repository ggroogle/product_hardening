---
title: Cisco security appliances
short: Cisco security appliances
order: 32
eyebrow: Cybersecurity · Cisco
description: Hardening checklists for Cisco Secure Firewall, ASA, Management Center, remote access VPN, Secure Email Gateway and Secure Web Appliance.
---

Your firewalls, VPN headends, email gateways and web proxies sit at the edge of your network and face the internet. That makes them a favoured target: a compromised edge device puts the attacker inside your network, often with access to credentials, traffic and configuration that let them move further. Attackers have exploited unpatched flaws in Cisco firewalls since 2024, and in Cisco email gateways since late 2025.

Patch internet-facing appliances first, then work through the rest of each checklist. Start with the at-a-glance table below, add the security add-ons that fit your environment, then use the product checklists to review each appliance. Specific fixed releases and advisories change often, so they are kept on the [current threats](current-threats-cisco.html#cybersecurity) page rather than in these checklists.

## At a glance {#at-a-glance}

| Environment | Start with |
|---|---|
| [Firewalls](#firewall) | Patch every exploited ASA, FTD and Management Center flaw, and run Cisco's compromise checks.<br>Block ASDM, SSH and the Management Center web interface from the internet.<br>Authenticate admins centrally with MFA, not shared local accounts.<br>Replace every ASA 5500-X; all models are past end of support.<br>Back up Management Center and test a restore. |
| [Remote access VPN](#remote-access-vpn) | Require MFA on every connection.<br>Enable VPN threat detection to block password spraying.<br>Lock the default connection profiles.<br>Check device posture before granting access. |
| [Email gateway](#email-gateway) | Upgrade AsyncOS and the Anti-Spam engine to the fixed releases.<br>Keep the admin portal and spam quarantine off the internet.<br>Verify SPF, DKIM and DMARC on inbound mail.<br>Put admins on SSO with MFA.<br>Replace x90 hardware past end of support. |
| [Web appliance](#web-appliance) | Restrict the admin interface to the management network.<br>Authenticate users; never run an open proxy.<br>Inspect HTTPS where your policy allows.<br>Run a supported AsyncOS release with current fixes. |

## Security add-ons {#add-ons}

Deploy these wherever you run Cisco firewalls or gateways. Duo, ISE and Splunk also protect your network, data centre and collaboration systems, so one deployment covers all four areas.

| Add-on | What it does here |
|---|---|
| [Cisco Duo](add-ons-cisco.html#duo) | Enforces MFA on every VPN connection and every firewall and gateway admin login. |
| [Cisco ISE](add-ons-cisco.html#ise) | Checks VPN users' device posture. Centralises firewall admin authentication: TACACS+ for ASA, RADIUS for Management Center and FTD. |
| [Cisco Secure Access](add-ons-cisco.html#secure-access) | Replaces the internet-facing VPN with zero trust access. |
| [Secure Email Threat Defense](add-ons-cisco.html#email-threat-defense) | Protects Microsoft 365 (and, in gateway mode, Google Workspace) mail from the cloud, alongside or instead of the gateway. |
| [Cisco XDR](add-ons-cisco.html#xdr) | Correlates firewall, email and endpoint alerts into one incident. |
| [Splunk](add-ons-cisco.html#splunk) | Centralises firewall, VPN and email logs. Alerts on attack patterns. |
| [Backup Assure](add-ons-cisco.html#backup-assure) (third-party) | A backup appliance from Backup Assure Pty Ltd, not a Cisco product. Backs up Secure Firewall Management Center and validates each backup, alongside Management Center's own scheduled backups. |

If you can, move remote access to zero trust access (Cisco Secure Access) and take the VPN off your internet-facing firewall.

## Firewalls (Secure Firewall, ASA and Management Center) {#firewall}

This checklist covers Cisco Secure Firewall Threat Defense (FTD), Secure Firewall ASA and Firepower hardware, and the Secure Firewall Management Center (FMC) that manages them. Apply it to every firewall, whether it sits at the internet edge or inside your network. If your firewalls also terminate remote access VPN, work through the [remote access VPN](#remote-access-vpn) checklist as well.

::: warning
**Cisco firewalls are under active, sustained attack.** The ArcaneDoor campaign has exploited ASA and FTD since 2024 and continued into 2025. In 2026 attackers also exploited VPN denial-of-service flaws and three Management Center web interface flaws, one of them used by Interlock ransomware. A persistence backdoor that Cisco calls FIRESTARTER can survive the September 2025 fixes on some Firepower and Secure Firewall hardware. See [current threats](current-threats-cisco.html#cybersecurity) for the fixed releases and Cisco's [Continued Attacks Against Cisco Firewalls](https://sec.cloudapps.cisco.com/security/center/resources/asa_ftd_continued_attacks) page for the full history.
:::

::: sources
**Sources:** [Cisco Secure Firewall Threat Defense Hardening Guide, Version 10.0](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/threat_defense/cisco-secure-firewall-threat-defense-hardening-guide-v10.html) · [Secure Firewall Management Center Hardening Guide 10.0](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/management_center/cisco-secure-firewall-management-center-hardening-guide-v10.html) · [Cisco Firewall Best Practices](https://sec.cloudapps.cisco.com/security/center/resources/firewall_best_practices) (ASA) · [NSA Cisco Firepower Hardening Guide](https://media.defense.gov/2023/Aug/02/2003272858/-1/-1/0/CTR_CISCO_FIREPOWER_HARDENING_GUIDE.PDF) · [Continued Attacks Against Cisco Firewalls](https://sec.cloudapps.cisco.com/security/center/resources/asa_ftd_continued_attacks) · [Cisco advisory cisco-sa-asaftd-persist-CISAED25-03](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-persist-CISAED25-03) · [CISA ED 25-03: Identify and Mitigate Potential Compromise of Cisco Devices](https://www.cisa.gov/news-events/directives/ed-25-03-identify-and-mitigate-potential-compromise-cisco-devices)
:::

### Patch and lifecycle

::: checklist
- **Patch every exploited ASA, FTD, FXOS and Management Center flaw.** Upgrade to the fixed release in the latest Cisco advisories, starting with every flaw on CISA's Known Exploited Vulnerabilities list. See [current threats](current-threats-cisco.html#cybersecurity).
- **Patch Management Center as fast as the firewalls.** Attackers exploited three Management Center flaws in 2026, all through its web interface. A compromised Management Center can push policy to every firewall it manages.
- **Run Cisco's compromise checks on every firewall.** Follow the checks in Cisco's [ED 25-03 advisory](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-persist-CISAED25-03); verifying image signatures alone won't find an implant that persists below the ASA or FTD image. Reimage affected Firepower and Secure Firewall hardware as the advisory directs.
- **If a check is positive, reimage and rotate every credential.** Treat the device's configuration as untrusted, and rotate all passwords, certificates and keys. A `reload` doesn't clear the implant; a cold power removal does.
- **Replace every ASA 5500-X.** All models passed their last date of support by 31 August 2026, so none will receive fixes for new flaws.
- **Subscribe your firewall team to Cisco PSIRT alerts.** Cover ASA, FTD, FXOS and Management Center so you hear about new advisories the day they are published.
- **Back up Management Center off the appliance and test a restore.** Schedule regular Management Center backups and copy them to secured storage, or use a validated backup tool such as [Backup Assure](add-ons-cisco.html#backup-assure) (third-party). Cisco's Management Center hardening guide doesn't recommend automatic remote backup storage on a hardened system, because that connection can't be secured.
:::

### Lock down management

::: checklist
- **Manage firewalls through a dedicated management interface and network.** Keep management traffic off the data interfaces and away from user networks.
- **Block ASDM, SSH and HTTPS management on outside interfaces.** On ASA, management access is controlled by the `http` and `ssh` permit commands; limit them to your management subnets.
- **Keep the Management Center web interface on the management network only.** Never expose it to the internet or to user networks; the 2026 Management Center attacks came through the web interface.
- **Disable Telnet and HTTP management; set TLS 1.2 as the minimum.** Allow only encrypted management protocols.
- **Authenticate admins centrally with MFA (Cisco ISE and Cisco Duo).** Use TACACS+ on ASA. Management Center and FTD support only LDAP or RADIUS for external admin authentication. Central authentication gives each admin a named login, and removes shared local accounts. On ASA, TACACS+ accounting also gives you a command log.
- **Keep one break-glass local account in a vault.** Use it only when central authentication is unavailable.
:::

### Harden the configuration

::: checklist
- **Block known bad sources from reaching VPN services with a control-plane ACL.** On ASA, apply it with `access-group <acl> in interface outside control-plane`; on FTD it needs FlexConfig. It filters only traffic to the firewall itself, such as IKE and VPN, and has no implicit deny.
- **Remove any-any and unused rules; deny by default.** Every rule should have an owner and a business reason.
- **Filter outbound traffic as well as inbound.** Outbound rules limit what an attacker can reach or send out from a compromised host.
- **Use SNMPv3 only and turn off unused services.** Remove SNMPv1 and v2c communities and any service you don't use.
- **Encrypt stored passwords and the failover link.** On ASA, set a master passphrase so stored passwords and the failover key are encrypted.
:::

### Monitor and detect

::: checklist
- **Turn on intrusion prevention, malware protection and Talos threat intelligence feeds (FTD).** Check that every access control policy uses them.
- **Enable VPN threat detection to block password spraying.** See the [remote access VPN](#remote-access-vpn) checklist for the minimum releases and syslog IDs.
- **Sync time with NTP and send syslog to your SIEM (Splunk).** Accurate timestamps and off-box logs are essential when you investigate an incident.
- **Alert on admin logins, configuration changes and unexpected reboots.** Unexpected reloads have been a sign of exploitation in recent attacks on Cisco firewalls.
- **Review rules and admin accounts every quarter.** Remove stale rules and accounts belonging to people who have left or changed roles.
:::

## Remote access VPN {#remote-access-vpn}

This checklist covers remote access VPN on ASA and FTD headends using Cisco Secure Client (formerly AnyConnect). VPN headends face the internet by design, so attackers target them with password spraying and with exploits against the SSL VPN web server. If you can, replace the VPN with zero trust access ([Cisco Secure Access](add-ons-cisco.html#secure-access)).

::: warning
**ASA and FTD VPN headends are being actively attacked.** Attackers run large password spray campaigns against VPN login pages, and in 2026 they exploited denial-of-service flaws in the VPN, one of them triggered through secondary authentication on the default connection profiles. See [current threats](current-threats-cisco.html#cybersecurity) for the fixed releases and interim mitigations.
:::

::: sources
**Sources:** [Mitigate Password Spray Attacks on Remote VPN Secure Firewall](https://www.cisco.com/c/en/us/support/docs/security/secure-firewall-threat-defense/221806-password-spray-attacks-impacting-custome.html) · [Implement Hardening Measures for Secure Client AnyConnect VPN](https://www.cisco.com/c/en/us/support/docs/security/secure-client/221880-implement-hardening-measures-for-secure.html) · [Cisco Secure Firewall Threat Defense Hardening Guide, Version 10.0](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/threat_defense/cisco-secure-firewall-threat-defense-hardening-guide-v10.html)
:::

### Patch and exposure

::: checklist
- **Upgrade every VPN headend to the fixed release for each VPN advisory.** Use the fixed release in the latest Cisco advisories; see [current threats](current-threats-cisco.html#cybersecurity).
- **Run a release with VPN threat detection; replace hardware that can't.** It needs ASA 9.16(4)67, 9.17(1)45, 9.18(4)40, 9.19(1)37, 9.20(3), 9.22(1.1) or later, or FTD 7.0.6.3, 7.2.9, 7.4.2.1, 7.6.0 or later (FTD 7.1 and 7.3 don't have it). ASA 5512-X, 5515-X and 5585-X stop at 9.12, and 5525-X, 5545-X and 5555-X at 9.14, so they can't run it.
- **Run ASA 9.17 or later and disable VPN services you don't need.** The clientless SSL VPN portal was removed in ASA 9.17(1), and FTD never had it. Disable SSL VPN and IKEv2 client services on any interface that doesn't need them.
- **Block known bad sources with a control-plane ACL.** It stops listed sources from reaching VPN services on the firewall; on FTD it needs FlexConfig.
- **Hide the connection profile list from the login page.** Remove group aliases and give each profile a group URL instead. On ASA, `no tunnel-group-list enable` removes the list.
- **Keep Cisco Secure Client current on every endpoint.** Update the client along with the headend so endpoints get Cisco's fixes too.
:::

### Authenticate users

::: checklist
- **Require MFA on every VPN connection (Cisco Duo).** MFA stops a sprayed or stolen password from being enough to connect.
- **Use certificate authentication for managed devices.** A device certificate proves the connection comes from a device you manage.
- **Lock the DefaultRAGroup and DefaultWEBVPNGroup connection profiles.** Set them to certificate-only authentication (or point them at a sinkhole AAA server), and remove any secondary authentication from them.
- **Turn off HostScan/Secure Firewall Posture on the unused default profiles.** This stops unauthenticated attackers from making the headend run endpoint scans and exhausting its resources. Cisco marks this step optional.
- **Remove VPN access from users who no longer need it.** Tie VPN access to group membership so it ends when someone leaves or changes role.
- **Limit each user to one session at a time.** A second simultaneous session from the same account is a sign of a stolen credential.
:::

### Control access

::: checklist
- **Check device posture before granting access (Cisco ISE).** Only let devices that meet your security baseline connect to the network.
- **Give each group access only to the apps it needs.** Use per-group access lists instead of full network access.
- **Set idle and maximum session timeouts.** Close sessions that are left open or run longer than a working day.
- **Set TLS 1.2 as the minimum and remove weak ciphers.** These are device-wide settings, not per connection profile: `ssl server-version` and `ssl cipher` on ASA, and the SSL platform settings on FTD.
:::

### Monitor and detect

::: checklist
- **Enable VPN threat detection to shun repeat failures.** It automatically blocks sources that exceed the failed-authentication thresholds.
- **Alert on bursts of failed logins (syslog 113005, 113015, 716039).** 113015 covers only the local user database; RADIUS, LDAP and SAML rejections log as 113005 and WebVPN group rejections as 716039. Log them at level 6 (informational).
- **Send VPN syslog and session records to your SIEM (Splunk).** Keep enough history to trace a compromised account's sessions.
- **Investigate any unexpected reload of the headend.** Recent attacks on Cisco VPN headends have caused reloads.
- **Review VPN users and connection profiles every quarter.** Remove unused profiles and users who no longer need access.
:::

## Email gateway {#email-gateway}

This checklist covers Cisco Secure Email Gateway (formerly ESA) and Secure Email and Web Manager (formerly SMA), whether hardware or virtual. If your mail is in Microsoft 365, you can add or replace gateway protection with [Secure Email Threat Defense](add-ons-cisco.html#email-threat-defense).

::: warning
**Secure Email Gateway is being actively exploited.** Attackers exploited three flaws between September and December 2026, all on CISA's Known Exploited Vulnerabilities list. Two give an unauthenticated attacker root access and need an AsyncOS upgrade; the third needs an Anti-Spam engine update. Updating only one leaves you exposed. In December 2025, a flaw exploited through spam quarantine exposed to the internet also hit Secure Email and Web Manager. See [current threats](current-threats-cisco.html#cybersecurity) for the fixed releases.
:::

::: sources
**Sources:** [Cisco advisory cisco-sa-esa-inj-2bLVGmhX](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-inj-2bLVGmhX) · [Cisco advisory cisco-sa-esa-afw-zqYJkjxp](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-afw-zqYJkjxp) · [Cisco advisory cisco-sa-esa-code-inj-8zUTerfW](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW) · [Secure Email Gateway and Secure Email and Web Manager Security Hardening Release (cisco-sa-hardening-esa-dfCrfXkm)](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-hardening-esa-dfCrfXkm.html) · Hardening recommendations in [Cisco advisory cisco-sa-sma-attack-N9bf4](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sma-attack-N9bf4) · [Configuration Best Practices for CES/ESA (TechNote 210890)](https://cisco.com/c/en/us/support/docs/security/cloud-email-security/210890-Configuration-Best-Practices-for-CES-ESA.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
:::

### Patch and lifecycle

::: checklist
- **Upgrade AsyncOS to the fixed release on every gateway.** Use the fixed release in the latest Cisco advisories; see [current threats](current-threats-cisco.html#cybersecurity). If your AsyncOS train has no fixed release, move to one that does.
- **Update the Anti-Spam engine to the fixed release.** Run `antispamupdate ironport|multiscan force`; it needs no reboot. This is a separate fix from the AsyncOS upgrade, and you need both.
- **Check each gateway for Cisco's compromise indicators.** Each exploited-flaw advisory lists log searches that reveal compromise; run them on every gateway.
- **Patch Secure Email and Web Manager as well.** It has its own fixes in Cisco's hardening releases and was hit by the exploited spam quarantine flaw in December 2025.
- **Replace x90 hardware (C190, C390, C690, M190, M390 and M690).** Support ended 30 September 2025, so these appliances get no fixes for the 2026 flaws. See Cisco's [end-of-life notice](https://www.cisco.com/c/en/us/products/collateral/security/email-security-appliance/eos-eol-notice-c51-742450.html).
- **Back up the configuration off the appliance.** Save the configuration file to a secure location after every change.
:::

### Lock down management

::: checklist
- **Separate the mail and management interfaces.** Put management on its own interface and network.
- **Keep the admin portal and spam quarantine off the internet.** Spam quarantine exposed to the internet was the entry point for the December 2025 attack on gateways and Secure Email and Web Manager.
- **Allow only HTTPS and SSH for management; disable HTTP and FTP.** Check every interface, not just the management one.
- **Sign in admins with SAML SSO and MFA (Cisco Duo).** The gateway supports SAML 2.0 with Duo as the identity provider.
- **Change the default admin password and give each admin a named account.** Named accounts make every change traceable to a person.
:::

### Harden mail policy

::: checklist
- **Put the gateway behind a filtering firewall.** Allow only trusted hosts to reach anything other than mail delivery.
- **Verify SPF, DKIM and DMARC on inbound mail.** These checks are part of Cisco's recommended configuration and catch spoofed senders.
- **Restrict relaying to your own domains and hosts.** An open relay will be found and abused.
- **Enable file analysis and outbreak filters.** They catch malicious attachments and links that reputation checks miss.
- **Throttle low- and no-reputation senders in the Host Access Table.** Send the `SUSPECTLIST` sender group to the `THROTTLED` policy. The default `UNKNOWNLIST` group uses `ACCEPTED`, not `THROTTLED`.
:::

### Monitor and detect

::: checklist
- **Send mail and audit logs to an external SIEM (Splunk).** Logs kept only on the appliance can be altered by an attacker who gains root.
- **Alert on admin logins and configuration changes.** Investigate any change you can't match to a planned task.
- **Alert on quarantine releases and new content filters.** Attackers use both to let malicious mail through.
- **Keep logs long enough to investigate an incident.** Attacks are often found weeks after they start.
- **Review admin accounts and mail policy every quarter.** Remove stale accounts and policy exceptions.
:::

## Web appliance {#web-appliance}

This checklist covers Cisco Secure Web Appliance (formerly WSA), hardware or virtual. A web proxy sees all your users' web traffic and often holds the key used to decrypt it, so lock down its management and run it as an authenticated, decrypting proxy.

::: sources
**Sources:** [Cisco Secure Web Appliance Best Practices](https://www.cisco.com/c/en/us/support/docs/security/secure-web-appliance/220375-use-secure-web-appliance-best-practices.html) · [User Guide for AsyncOS 16.0 for Cisco Secure Web Appliance](https://www.cisco.com/c/en/us/td/docs/security/wsa/wsa-16-0/user-guide/swa-userguide-16-0.html)
:::

### Patch and lifecycle

::: checklist
- **Upgrade AsyncOS to a supported, fixed release.** Use the fixed release in the latest Cisco advisories; see [current threats](current-threats-cisco.html#cybersecurity).
- **Keep URL, reputation and malware engines updating.** Check that automatic updates succeed; stale engines miss new threats.
- **Replace x90 S-Series hardware and plan x95 and x96 refreshes.** Support for the S190, S390 and S690 ended 30 June 2024. x95 support ends 31 March 2029. x96 support ends 30 June 2031; it is replaced by the S198, S398 and S698.
- **Subscribe your web appliance team to Cisco PSIRT alerts for Secure Web Appliance.** You'll hear about new advisories the day they are published.
- **Back up the configuration off the appliance.** Save the configuration file to a secure location after every change.
:::

### Lock down management

::: checklist
- **Manage the appliance only through the M1 management interface.** Put M1 on a dedicated management network and enable split routing.
- **Keep the admin portal off the proxy interfaces.** Users should never be able to reach the admin portal from the networks they browse from.
- **Allow only HTTPS and SSH for management; disable HTTP and FTP.** Allow only encrypted management protocols.
- **Authenticate admins centrally with MFA (Cisco Duo).** Central authentication gives each admin a named login and removes shared accounts.
- **Change the default admin password and give each admin a named account.** Named accounts make every change traceable to a person.
:::

### Harden the proxy

::: checklist
- **Require user authentication; never run an open proxy.** Every request should be tied to a user, so policy and logs work per person.
- **Prefer Kerberos; never use basic authentication without credential encryption.** NTLM can remain as a fallback for devices that aren't domain-joined.
- **Decrypt HTTPS; pass through only trusted sites.** Traffic you don't decrypt can't be inspected, so keep the pass-through list short.
- **Generate the decryption key on the appliance; sign its CSR with your enterprise CA.** Never move the key off the appliance, and don't deploy a self-signed root.
- **Drop or block invalid and revoked server certificates; never leave them on Monitor.** Set each invalid-certificate option to at least Decrypt so users see a block page and the error is logged. Drop revoked certificates.
:::

### Monitor and detect

::: checklist
- **Send access logs to your SIEM (Splunk) in W3C format.** The Splunk Add-on for Cisco WSA reads W3C access logs as `cisco:wsa:w3c`.
- **Track the share of HTTPS traffic decrypted.** A falling share means more traffic is passing uninspected.
- **Alert on malware blocks and policy bypass attempts.** Repeated blocks from one user or device can point to an infection.
- **Alert on admin logins and configuration changes.** Investigate any change you can't match to a planned task.
- **Review policies and bypass lists every quarter.** Remove bypass entries that are no longer needed.
:::
