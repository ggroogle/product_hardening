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

## Patch

::: checklist
- **Run the recommended IOS / IOS XE release.** 2960-X runs classic IOS 15.x: use IOS guidance, not IOS XE advisories. Plan its replacement before support ends 31 Oct 2027.
- **Upgrade IOS XE to the fixed release in the latest hardening advisory.** Aug 2026 release: Critical, no workarounds. Fixed releases: [Current threats](current-threats-cisco.html#networking).
- **Verify images; boot Catalyst 9000 in install mode.** `show software authenticity running` and `show software authenticity file <image>`. Bundle mode is discontinued after IOS XE 27.01; Dashboard upgrades need install mode.
- **Run the IOS XE integrity checks.** Signature checks don't detect implants. Follow [IOS XE Integrity Assurance](https://sec.cloudapps.cisco.com/security/center/resources/ios_xe_integrity_assurance.html).
- **Smart Switches: apply shields until patched (Cisco Live Protect).** C9350, C9550, C9610 on IOS XE 26.2.1+ with Network Essentials. Download from software.cisco.com, load on the CLI like an SMU, retire once patched. Check with Cisco for current device support.
- **Back up configs automatically.** `archive` with `path` and `write-memory`, the Catalyst Center archive, or your NCM tool.
:::

## Management access

::: checklist
- **AAA via TACACS+ (Cisco ISE) with MFA (Cisco Duo).** One login source and command log for every switch. Remove shared local logins.
- **One local fallback account with a type 9 (scrypt) secret.** `username <name> privilege 15 algorithm-type scrypt secret <secret>`. Use only when TACACS+ is unreachable.
- **SSHv2 only, from the management subnet.** `ip ssh version 2`; under `line vty 0 15`: `transport input ssh` and `access-class <mgmt-acl> in`.
- **Disable the web UI, Telnet and Smart Install.** `no ip http server`, `no ip http secure-server`, `no vstack`. If ISE needs HTTP redirects: `ip http active-session-modules none`, `ip http secure-active-session-modules none`, plus an access-class ACL.
- **SNMPv3 only, behind an ACL.** Remove default communities; v1/v2c send communities in clear text.
:::

## Hardening

::: checklist
- **Keep CoPP attached.** Catalyst 9000 attaches `system-cpp-policy` by default; confirm with `show policy-map control-plane`.
- **802.1X or MAB on every access port (Cisco ISE).**
- **DHCP snooping and Dynamic ARP Inspection on user VLANs.** `ip dhcp snooping`, `ip dhcp snooping vlan <list>`, `ip arp inspection vlan <list>`; trust uplinks only.
- **BPDU guard and port security on access ports.** `spanning-tree portfast bpduguard default` (applies to PortFast ports).
- **Shut unused ports into a blackhole VLAN.**
:::

## Monitoring

::: checklist
- **Authenticated NTP.** `ntp authenticate`, `ntp authentication-key` and `ntp trusted-key`. Timestamps must correlate across devices.
- **Syslog and command accounting off the switch (Splunk).** `logging host <ip>`; `aaa accounting commands 15 default start-stop group tacacs+`.
- **Alert on config changes, reloads and new admins.**
- **Export NetFlow/IPFIX (Cisco Secure Network Analytics).** Detects scanning, exfiltration and unusual traffic.
- **Quarterly: review local accounts and port config drift.**
:::

::: sources
**Sources:** [IOS XE Software Hardening Guide](https://sec.cloudapps.cisco.com/security/center/resources/IOS_XE_hardening) · [IOS XE Security Hardening Release, Aug 2026](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-iosxe-V8NMuMZJ) · [IOS XE Integrity Assurance](https://sec.cloudapps.cisco.com/security/center/resources/ios_xe_integrity_assurance.html)
:::
