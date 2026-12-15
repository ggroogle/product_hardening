---
title: Standalone Catalyst switches
vendor: cisco
practice: networking
order: 1
---

CLI-managed Catalyst switches. Also applies to device-configured switches in Meraki Dashboard.

::: warning
**Replace Catalyst 3650 and 3850.** Cisco won't release a hardened 16.12 for them. Support ended 31 Oct 2026 (3650) and 31 Oct 2025 (3850 copper: 24T/P/U, 48T/P/F/U, 24XU, 12X48U); 3850 fibre (12S, 24S, 12XS, 16XS, 24XS, 32XS, 48XS) ends 30 Apr 2027.
:::

## Discover

::: checklist
- **Keep a live inventory of every switch, model and release (Catalyst Center).** Provision > Inventory: add the Software Image column, then Export. Without Catalyst Center: `show version` and `show inventory` collected by your NCM tool.
- **Find unmanaged switches on a schedule (Catalyst Center).** Tools > Discovery: CDP, LLDP, IP address range or CIDR, with a Daily or Weekly recurrence.
- **Record install or bundle mode and support dates per switch.** `show install summary`; Catalyst Center EoX compliance. See [End-of-life hardware and software review](discover-end-of-life.html).
- **Confirm switch management (SSH, HTTP/HTTPS, Telnet, SNMP) isn't reachable from the internet.** External scan of your public ranges. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Subscribe to IOS and IOS XE advisories.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory.
- **Check every advisory against your releases.** Cisco Software Checker (IOS, IOS XE); Catalyst Center: Tools > Security Advisories > Scan Network, Daily or Weekly.
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#networking). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Catalyst Center Software Image Management (SWIM).** Provision > Software Image Management: one standard image per device family, outdated images flagged per switch, distribution and activation with upgrade readiness prechecks and postchecks, ISSU and xFSU. Device-config switches in Meraki Dashboard: Organization > Monitor > Firmware upgrades > Schedule upgrades (Configuration Source: Device). See [Patch and config automation](patch-automation.html).
- **Shield first, then patch (Cisco Live Protect).** C9350, C9550, C9610 Smart Switches on IOS XE 26.2.1+, no separate licence (included from the Essentials tier); other Catalyst 9000 and older switches aren't supported; deploy from Catalyst Center 3.3.1+ (controlled availability; Tools > Security Advisories > Live Protect Shields); Cisco has presented a CLI install like an SMU (shield downloaded from software.cisco.com) but hasn't documented it yet; Monitor then Enforce mode; no reboot; it buys time to patch in the planned window, not instead of patching; retire the shield once the fixed release is installed. Check with Cisco for current device support.
- **Patch exploited flaws in hours, not weeks.** Distribute the fixed image with SWIM ahead of the change and schedule activation; ISSU or xFSU where supported; Smart Switches: the Live Protect shield above as the interim mitigation, otherwise the advisory's workaround; a pre-approved emergency change. Internet-facing network devices: 48 hours; other network devices: 1 month (48 hours at ML3). [Essential Eight timeframes](framework.html#e8). Check with Cisco for current device support. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Run the recommended IOS / IOS XE release.** 2960-X runs classic IOS 15.x: use IOS guidance, not IOS XE advisories. Plan its replacement before support ends 31 Oct 2027.
- **Upgrade IOS XE to the fixed release in the latest hardening advisory.** Aug 2026 release: Critical, no workarounds. Fixed releases: [Current threats](current-threats-cisco.html#networking).
- **Verify images; boot Catalyst 9000 in install mode.** `show software authenticity running` and `show software authenticity file <image>`. Bundle mode is discontinued after IOS XE 27.01; Dashboard upgrades need install mode.
- **Run the IOS XE integrity checks.** Signature checks don't detect implants. Follow [IOS XE Integrity Assurance](https://sec.cloudapps.cisco.com/security/center/resources/ios_xe_integrity_assurance.html).
- **Back up configs automatically.** `archive` with `path` and `write-memory`, the Catalyst Center archive, or your NCM tool.
- **Roll each standard image out in waves.** Provision > Software Image Management: Mark as standard; Update Devices with distribution and activation checks and a Device Activation Order. See [Network firmware and appliance updates](patch-network-firmware.html).
- **Keep a rollback path on every install-mode upgrade.** `install add file bootflash:<image>`, `install activate auto-abort-timer <30-1200>`, `install commit` only after checks pass; `install rollback to id <id>`.
:::

## Harden

### Management access

::: checklist
- **AAA via TACACS+ (Cisco ISE) with MFA (Cisco Duo).** One login source and command log for every switch. Remove shared local logins.
- **One local fallback account with a type 9 (scrypt) secret.** `username <name> privilege 15 algorithm-type scrypt secret <secret>`. Use only when TACACS+ is unreachable.
- **SSHv2 only, from the management subnet.** `ip ssh version 2`; under `line vty 0 15`: `transport input ssh` and `access-class <mgmt-acl> in`.
- **Disable the web UI, Telnet and Smart Install.** `no ip http server`, `no ip http secure-server`, `no vstack`. If ISE needs HTTP redirects: `ip http active-session-modules none`, `ip http secure-active-session-modules none`, plus an access-class ACL.
- **SNMPv3 only, behind an ACL.** Remove default communities; v1/v2c send communities in clear text.
:::

### Configuration

::: checklist
- **Keep CoPP attached.** Catalyst 9000 attaches `system-cpp-policy` by default; confirm with `show policy-map control-plane`.
- **802.1X or MAB on every access port (Cisco ISE).**
- **DHCP snooping and Dynamic ARP Inspection on user VLANs.** `ip dhcp snooping`, `ip dhcp snooping vlan <list>`, `ip arp inspection vlan <list>`; trust uplinks only.
- **BPDU guard and port security on access ports.** `spanning-tree portfast bpduguard default` (applies to PortFast ports).
- **Shut unused ports into a blackhole VLAN.**
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Catalyst Center compliance (Switching Essentials; advanced compliance needs Switching Advantage).** Startup versus Running (within 2 minutes of an out-of-band change), Software Image, Critical Security (PSIRT) and EoX (needs Cisco IQ, the successor to CX Cloud, with Consent to Connect), run automatically each day with every device checked at least weekly; Policy > Compliance Overview and a consolidated compliance report. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Compare the running config with the approved baseline on a schedule.** `show archive config differences <baseline-file> system:running-config`. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Investigate every out-of-band change (Catalyst Center).** Startup versus Running Configuration and Network Profile compliance: Policy > Compliance Overview.
- **Check switches against Cisco's hardening guides (Cisco IQ, Standard or Signature support tier).** Assessments > Overview: Security Hardening and Configuration findings by severity; rules update when Cisco updates its OS hardening guides; Signature adds generated fix configuration.
- **Re-baseline after each IOS XE release you adopt.** Check its release notes and the IOS XE hardening guide for new or changed defaults; update the baseline file and Catalyst Center compliance rules.
- **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Catalyst Center: acknowledge only recorded exceptions (device Compliance > Summary).
:::

## Validate

::: checklist
- **Authenticated NTP.** `ntp authenticate`, `ntp authentication-key` and `ntp trusted-key`. Timestamps must correlate across devices.
- **Syslog and command accounting off the switch (Splunk).** `logging host <ip>`; `aaa accounting commands 15 default start-stop group tacacs+`.
- **Alert on config changes, reloads and new admins.**
- **Treat shield hits as attack signals (Cisco Live Protect).** Catalyst Center: Tools > Security Advisories > Live Protect Shields, Events column (Monitoring and Enforcing events); CLI: `show platform software live-protect shield` (hit counters; documented for Cloud Config switches); investigate the source. Check with Cisco for current device support.
- **Export NetFlow/IPFIX (Cisco Secure Network Analytics).** Detects scanning, exfiltration and unusual traffic.
- **Quarterly: review local accounts and port config drift.**
- **After each patch window, confirm every switch runs the fixed release.** Catalyst Center Software Image compliance (no device Outdated), or `show version` and `show install summary` (state C, committed) on each switch.
- **Alert on drift from the standard image and on Critical Security (PSIRT) compliance failures (Catalyst Center).** Provision > Inventory, Compliance column. See [Exposure validation](validate-exposure-tenable.html).
- **Re-validate the security posture on a schedule (Catalyst Center, Cisco IQ).** Re-run compliance (Provision > Inventory: Actions > Compliance > Run Compliance) and review Cisco IQ Security Hardening findings; compliance runs daily, set and record a review target; track open violations over time.
:::

::: sources
**Sources:** [IOS XE Software Hardening Guide](https://sec.cloudapps.cisco.com/security/center/resources/IOS_XE_hardening) · [IOS XE Security Hardening Release, Aug 2026](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-iosxe-V8NMuMZJ) · [IOS XE Integrity Assurance](https://sec.cloudapps.cisco.com/security/center/resources/ios_xe_integrity_assurance.html) · [Release Notes for Cisco C9350 Series Smart Switches, Release Cisco IOS XE 26.2.x](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/release-notes/c9350-series-smart-switches-release-notes-262x.html) · [Release Notes for Cisco C9610 Series Smart Switches, Release Cisco IOS XE 26.2.x](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/release-notes/c9610-series-smart-switches-release-notes-262x.html) · [Cisco Live 2026 BRKENS-2615: Live Protect on IOS-XE](https://www.ciscolive.com/c/dam/r/ciscolive/global-event/docs/2026/pdf/BRKENS-2615.pdf) · [Catalyst Center 3.3.x: Security advisories](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_01011.html) · [Catalyst Center 3.3.x release notes](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/release-notes/cisco-catalyst-center-release-notes-3-3-x.html) · [Live Protect Configuration Guide](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide) · [Cisco Trust Center: Live Protect](https://www.cisco.com/site/us/en/about/trust-center/live-protect.html)
· [Catalyst Center User Guide 3.3.x](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x.html) · [Upgrade Guide for Catalyst 9000 Switches](https://cisco.com/c/en/us/support/docs/switches/catalyst-9300-series-switches/216231-upgrade-guide-for-cisco-catalyst-9000-sw.html) · [IOS XE Configuration Replace and Configuration Rollback: config diff](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/config-mgmt/configuration/xe-16/config-mgmt-xe-16-book/cm-config-diff.html) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Catalyst Center User Guide 3.3.x: Manage Software Images](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_0100.html) · [IOS XE upgrades, device config mode](https://documentation.meraki.com/Switching/Cloud_Management_with_IOS_XE/Operate_and_Maintain/Schedule_and_Monitor_IOS_XE_Firmware_Upgrades_for_Device_Config_Mode_Switches) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Catalyst Center User Guide 3.3.x: Compliance Audit for Network Devices](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/m-compliance-audit-for-network-devices.html) · [Cisco Switching Licensing Feature Matrix](https://www.cisco.com/c/m/en_us/products/software/switching-licensing-feature-matrix.html) · [Cisco IQ What's New](https://www.cisco.com/c/en/us/support/docs/cx/cisco-iq/onboarding-guide/cx225783-cisco-iq-what-s-new.html) · [Cisco IQ: how Cisco Support tiers unlock Cisco IQ capabilities](https://www.cisco.com/c/en/us/customer-success/video/demo/cisco-iq-fundamentals-how-cisco-support-tiers-unlock-cisco-iq-capabilities.html)
:::
