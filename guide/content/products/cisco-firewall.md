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

## Discover

::: checklist
- **Keep a live inventory of every firewall, model and release.** Management Center: Devices > Device Management; ASA and FTD: `show version`.
- **List every interface that accepts management.** ASA: `show running-config http`, `show running-config ssh`, `show running-config telnet`.
- **Scan your public ranges for exposed management and VPN portals.** See [Attack surface and asset discovery](discover-attack-surface.html).
- **Track end of support per model.** See [End-of-life hardware and software review](discover-end-of-life.html).
:::

## Prioritise

::: checklist
- **Check ASA, FTD, FXOS and Management Center releases against each advisory.** Cisco Software Checker, or the [openVuln API](https://developer.cisco.com/docs/psirt/) by release.
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#cybersecurity). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Firewall Management Center, or Security Cloud Control (cloud-delivered FMC).** Threat defense: Administration > Upgrades & updates > Product Upgrades, with packages downloaded from Cisco, readiness checks and an HA-aware wizard; Cisco runs and updates the cloud-delivered FMC for you. ASA: Security Cloud Control bulk ASA and ASDM upgrade (up to 50 per job, now or scheduled). See [Patch and config automation](patch-automation.html).
- **Patch exploited flaws in hours, not weeks.** Prepare for upgrade copies packages and runs readiness checks outside the window, so only Start Upgrade waits for the change; HA pairs and clusters upgrade a standby or data node at a time; until then, the advisory's workaround and daily intrusion rule updates (Administration > Upgrades & updates > Content Updates > Rule Updates); a pre-approved emergency change for internet-facing firewalls: 48 hours. [Essential Eight timeframes](framework.html#e8). ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Patch every exploited ASA, FTD, FXOS and Management Center flaw.** Fixed release in the latest Cisco advisories, CISA KEV entries first: [Current threats](current-threats-cisco.html#cybersecurity).
- **Patch Management Center as fast as the firewalls.** Three FMC web interface flaws exploited in 2026, one by Interlock ransomware. A compromised FMC can push policy to every firewall.
- **Run Cisco's compromise checks on every firewall.** Per the [ED 25-03 advisory](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-persist-CISAED25-03); image signature checks alone won't find an implant below the ASA or FTD image. Reimage affected Firepower and Secure Firewall hardware as the advisory directs.
- **Positive check: reimage and rotate every credential.** Treat the config as untrusted; rotate all passwords, certificates and keys. `reload` doesn't clear the implant; a cold power removal does.
- **Replace every ASA 5500-X.** All models passed last date of support by 31 August 2026.
- **Subscribe the firewall team to Cisco PSIRT alerts.** ASA, FTD, FXOS and Management Center.
- **Back up Management Center off the appliance and test a restore.** Scheduled backups copied to secured storage, or [Backup Assure](add-ons-cisco.html#backup-assure) (third-party). The FMC hardening guide doesn't recommend automatic remote backup storage on a hardened system: that connection can't be secured.
- **Upgrade Management Center first, then devices.** It must run the same or newer version; back up to a secure remote location before and after.
- **Stage device upgrades with the wizard.** Administration > Upgrades & updates > Product Upgrades: Prepare for upgrade (copies packages, runs readiness checks); keep Enable revert after successful upgrade on (30 days for most upgrades). See [Network firmware and appliance updates](patch-network-firmware.html).
- **HA pairs and clusters: upgrade one unit at a time.** The wizard upgrades the standby first; clusters always upgrade a standby or data node. Snort restarts on the first deploy after an upgrade, briefly interrupting traffic.
:::

## Harden

### Management access

::: checklist
- **Dedicated management interface and network.** Off the data interfaces and user networks.
- **No ASDM, SSH or HTTPS management on outside interfaces.** ASA: limit the `http` and `ssh` permit commands to management subnets.
- **Management Center web interface on the management network only.** Never internet or user networks.
- **Disable Telnet and HTTP management; minimum TLS 1.2.**
- **Central admin auth with MFA (Cisco ISE, Cisco Duo).** ASA: TACACS+, with accounting as a command log. FMC web interface: SAML SSO (e.g. Duo, FMC 6.7+), LDAP or RADIUS; FTD: LDAP or RADIUS. Named logins; remove shared local accounts.
- **One vaulted break-glass local account.** Only when central auth is unavailable.
:::

### Configuration

::: checklist
- **Control-plane ACL to block known bad sources from VPN services.** ASA: `access-group <acl> in interface outside control-plane`; FTD needs FlexConfig. Filters only traffic to the firewall itself (e.g. IKE, VPN); no implicit deny.
- **Remove any-any and unused rules; deny by default.** Every rule has an owner and business reason.
- **Filter outbound as well as inbound.**
- **SNMPv3 only; disable unused services.** Remove SNMPv1 and v2c communities.
- **Encrypt stored passwords and the failover key (ASA master passphrase).** `key config-key password-encryption`, then `password encryption aes`.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Security Cloud Control (Policy Analyzer and Optimizer is in the base subscription).** Conflict detection polls ASA and on-premises Management Center every 10 minutes and flags out-of-band changes as Conflict Detected; Policy Analyzer and Optimizer flags duplicate, shadowed, redundant, expired, mergeable and overlapping rules in Management Center access control policies (NAT: fully shadowed and redundant only) every 24 hours. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Compare each policy with the running configuration on a schedule.** Policy management page > Compare Policies (saved policy or running configuration). See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Review every deployment against approved changes.** Deploy > Deployment History (compare versions, Generate Report); approvals: Administration > Configuration > Change Management.
- **Check ASA and threat defense against Cisco's hardening guides (Cisco IQ, Standard or Signature support tier).** Assessments > Overview: Security Hardening and Configuration findings by severity; rules update when Cisco updates its OS hardening guides; Signature adds generated fix configuration. Check with Cisco which of your devices it assesses.
- **Re-baseline after each major release.** Check the release notes and the threat defense and Management Center hardening guides for new or changed defaults; update the baseline.
- **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes rules kept against an analyser finding.
:::

## Validate

::: checklist
- **Intrusion prevention, malware protection and Talos feeds on every access control policy (FTD).**
- **Enable VPN threat detection against password spraying.** Releases and syslog IDs: [remote access VPN](cisco-remote-access-vpn.html).
- **NTP, and syslog to your SIEM (Splunk).**
- **Alert on admin logins, config changes and unexpected reboots.** Unexpected reloads have signalled exploitation in recent attacks.
- **Quarterly: review rules and admin accounts.** Remove stale rules and leavers' accounts.
- **After each patch window, confirm every firewall runs the fixed release.** `show version` on each ASA and FTD; Devices > Device Management.
- **Alert on any firewall not on the approved release.** Compare the device list with the approved release; rescan internet-facing addresses. See [Exposure validation](validate-exposure-tenable.html).
- **Re-validate the security posture on a schedule (Security Cloud Control, Cisco IQ).** Re-run Policy Analyzer and Optimizer, clear every Conflict Detected device and review Cisco IQ findings; analysis runs every 24 hours, set and record a review target; track the anomaly count.
:::

::: sources
**Sources:** [Cisco Secure Firewall Threat Defense Hardening Guide, Version 10.0](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/threat_defense/cisco-secure-firewall-threat-defense-hardening-guide-v10.html) · [Secure Firewall Management Center Hardening Guide 10.0](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/management_center/cisco-secure-firewall-management-center-hardening-guide-v10.html) · [Cisco Firewall Best Practices](https://sec.cloudapps.cisco.com/security/center/resources/firewall_best_practices) (ASA) · [NSA Cisco Firepower Hardening Guide](https://media.defense.gov/2023/Aug/02/2003272858/-1/-1/0/CTR_CISCO_FIREPOWER_HARDENING_GUIDE.PDF) · [Continued Attacks Against Cisco Firewalls](https://sec.cloudapps.cisco.com/security/center/resources/asa_ftd_continued_attacks) · [Cisco advisory cisco-sa-asaftd-persist-CISAED25-03](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-persist-CISAED25-03) · [CISA ED 25-03: Identify and Mitigate Potential Compromise of Cisco Devices](https://www.cisa.gov/news-events/directives/ed-25-03-identify-and-mitigate-potential-compromise-cisco-devices)
· [Threat Defense Upgrade Guide for Management Center 10.0: Planning](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/upgrade/management-center/100/upgrade-management-center-10-0/planning.html) · [Threat Defense Upgrade Guide for Management Center 10.0: Upgrade Threat Defense](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/upgrade/management-center/100/upgrade-management-center-10-0/upgrade-threat-defense.html) · [View Deployment History](https://docs.manage.security.cisco.com/cdfmc/t_view_deployment_history.html) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Overview of Cloud-Delivered Firewall Management Center](https://docs.manage.security.cisco.com/cdfmc/c-introduction-to-cloud-delivered-firewall-management-center.html) · [Upgrade ASA and ASDM on multiple devices in Security Cloud Control](https://docs.manage.security.cisco.com/t_bulk-asa-and-asdm-upgrade.html) · [Schedule Intrusion Rule Updates](https://docs.manage.security.cisco.com/cdfmc/t_schedule-intrusion-rule-updates.html) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Security Cloud Control: Out-of-Band Changes on Devices](https://docs.manage.security.cisco.com/c-out-of-band-changes-on-devices.html) · [Security Cloud Control: About Policy Analyzer and Optimizer](https://docs.manage.security.cisco.com/c-about-policy-analyzer-and-optimizer.html) · [Security Cloud Control Firewall Management: Policy Analyzer and Optimizer](https://www.cisco.com/c/en/us/td/docs/security/cdo/security_cloud_control_firewall_management/g-analyzing-detecting-and-fixing-policy-anomalies-using-policy-analyzer-and-optimizer.html) · [Cisco IQ What's New](https://www.cisco.com/c/en/us/support/docs/cx/cisco-iq/onboarding-guide/cx225783-cisco-iq-what-s-new.html) · [Cisco IQ: how Cisco Support tiers unlock Cisco IQ capabilities](https://www.cisco.com/c/en/us/customer-success/video/demo/cisco-iq-fundamentals-how-cisco-support-tiers-unlock-cisco-iq-capabilities.html)
:::
