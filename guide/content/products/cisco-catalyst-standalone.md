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
- **Run the recommended IOS / IOS XE release.** 2960-X runs classic IOS 15.x: use IOS guidance, not IOS XE advisories. Plan its replacement before support ends 31 Oct 2027.
- **Upgrade IOS XE to the fixed release in the latest hardening advisory.** Aug 2026 release: Critical, no workarounds. Fixed releases: [Current threats](current-threats-cisco.html#networking).
- **Verify images; boot Catalyst 9000 in install mode.** `show software authenticity running` and `show software authenticity file <image>`. Bundle mode is discontinued after IOS XE 27.01; Dashboard upgrades need install mode.
- **Run the IOS XE integrity checks.** Signature checks don't detect implants. Follow [IOS XE Integrity Assurance](https://sec.cloudapps.cisco.com/security/center/resources/ios_xe_integrity_assurance.html).
- **Smart Switches: apply shields until patched (Cisco Live Protect).** C9350, C9550, C9610 on IOS XE 26.2.1+ with Network Essentials. Download from software.cisco.com, load on the CLI like an SMU, retire once patched. Check with Cisco for current device support.
- **Back up configs automatically.** `archive` with `path` and `write-memory`, the Catalyst Center archive, or your NCM tool.
- **One standard image per platform, rolled out in waves (Catalyst Center SWIM).** Provision > Software Image Management: Mark as standard; Update Devices with distribution and activation checks and a Device Activation Order. See [Network firmware and appliance updates](patch-network-firmware.html).
- **Keep a rollback path on every install-mode upgrade.** `install add file bootflash:<image>`, `install activate auto-abort-timer <30-1200>`, `install commit` only after checks pass; `install rollback to id <id>`.
- **Pre-approve an emergency change for exploited flaws.** Internet-facing network devices: 48 hours; other network devices: 1 month (48 hours at ML3). [Essential Eight timeframes](framework.html#e8).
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

### Drift

::: checklist
- **Compare the running config with the approved baseline on a schedule.** `show archive config differences <baseline-file> system:running-config`. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Investigate every out-of-band change (Catalyst Center).** Startup versus Running Configuration and Network Profile compliance: Policy > Compliance Overview.
:::

## Validate

::: checklist
- **Authenticated NTP.** `ntp authenticate`, `ntp authentication-key` and `ntp trusted-key`. Timestamps must correlate across devices.
- **Syslog and command accounting off the switch (Splunk).** `logging host <ip>`; `aaa accounting commands 15 default start-stop group tacacs+`.
- **Alert on config changes, reloads and new admins.**
- **Export NetFlow/IPFIX (Cisco Secure Network Analytics).** Detects scanning, exfiltration and unusual traffic.
- **Quarterly: review local accounts and port config drift.**
- **After each patch window, confirm every switch runs the fixed release.** Catalyst Center Software Image compliance (no device Outdated), or `show version` and `show install summary` (state C, committed) on each switch.
- **Alert on drift from the standard image and on Critical Security (PSIRT) compliance failures (Catalyst Center).** Provision > Inventory, Compliance column. See [Exposure validation](validate-exposure-tenable.html).
:::

::: sources
**Sources:** [IOS XE Software Hardening Guide](https://sec.cloudapps.cisco.com/security/center/resources/IOS_XE_hardening) · [IOS XE Security Hardening Release, Aug 2026](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-iosxe-V8NMuMZJ) · [IOS XE Integrity Assurance](https://sec.cloudapps.cisco.com/security/center/resources/ios_xe_integrity_assurance.html)
· [Catalyst Center User Guide 3.3.x](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x.html) · [Upgrade Guide for Catalyst 9000 Switches](https://cisco.com/c/en/us/support/docs/switches/catalyst-9300-series-switches/216231-upgrade-guide-for-cisco-catalyst-9000-sw.html) · [IOS XE Configuration Replace and Configuration Rollback: config diff](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/config-mgmt/configuration/xe-16/config-mgmt-xe-16-book/cm-config-diff.html) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model)
:::
