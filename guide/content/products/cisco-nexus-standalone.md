---
title: Standalone Nexus switches
vendor: cisco
practice: hybrid-cloud
order: 7
---

NX-OS Nexus switches managed one by one, not as part of an ACI fabric. Applies with or without Nexus Dashboard.

## Patch

::: checklist
- **Run the recommended NX-OS release for each model.** Cisco's recommended release per platform, not the newest available.
- **Upgrade to the fixed release in the latest hardening advisory.** Check each switch in the Cisco Software Checker. Oct 2026 NX-OS hardening release: no workarounds, upgrading is the fix. Fixed releases: [Current threats](current-threats-cisco.html#hybrid-cloud).
- **Apply shields until patched, where the model supports it (Cisco Live Protect).** Built into NX-OS 10.6(1)F+; from 10.6(2)F it needs an Essentials licence or higher. 10.6(2)F list: N9300 and N9200 fixed switches with 24 GB+ RAM, N9300 Smart Switches, N9400; each shield lists its own models. Deploy from the CLI or API (`nxsecure`) or Nexus Dashboard; no reboot; each shield retires once the fix is installed. Check with Cisco for current device support.
- **Replace models past end of support.** No new fixes; shields are no substitute.
- **Back up configs off the switch and test a restore.** Secured server, not only switch flash.
:::

## Management access

::: checklist
- **Management on mgmt0 in the management VRF.** Separate from production traffic.
- **TACACS+ with MFA (Cisco ISE, Cisco Duo).** ISE 3.3 Patch 1+ supports Duo MFA natively for TACACS+ (push or phone only); earlier releases use the Duo Authentication Proxy over RADIUS.
- **Least-privilege roles; remove shared logins.** Every change traces to a named person.
- **SSH and SNMP from the management subnet only.**
- **One vaulted break-glass local account.** Only when TACACS+ is unreachable; change its password after each use.
:::

## Hardening

::: checklist
- **Keep the default strict CoPP profile; investigate unexpected drops.** A tested custom copy is fine. `show policy-map interface control-plane`.
- **Disable NX-API, Bash, Guest Shell and Telnet where unused.** `no feature nxapi`, `no feature bash-shell` (off by default), `guestshell destroy`, `no feature telnet`. Guest Shell has been abused in real NX-OS intrusions: CISA [countermeasure CM0148](https://www.cisa.gov/eviction-strategies-tool/info-countermeasures/CM0148).
- **If you need NX-API, bind it to the management VRF with TLS 1.2.** `nxapi use-vrf management`; TLSv1.2 is the default. Keep it off production interfaces.
- **SNMPv3 only; disable unused features.** Remove SNMPv1 and v2c communities.
- **Authenticate routing peers and NTP sources.** Stops injected routes and clock shifts.
:::

## Monitoring

::: checklist
- **NTP, and syslog to your SIEM (Splunk).**
- **Log every command via TACACS+ accounting (Cisco ISE).**
- **Alert on admin logins and config changes.** Odd hours, unexpected sources, any break-glass login.
- **Treat shield hits as attack signals (Cisco Live Protect).** `show nxsecure policy status` (Hits column), `show nxsecure log <policy-id>`; investigate the source.
- **Quarterly: review accounts and roles.**
:::

::: sources
**Sources:** [Cisco NX-OS Software Hardening Guide](https://sec.cloudapps.cisco.com/security/center/resources/securing_nx_os.html) · [Cisco Nexus 9000 Series NX-OS Security Configuration Guide, Release 10.6(x)](https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus9000/106x/configuration/security/cisco-nexus-9000-series-nx-os-security-configuration-guide-release-106x.html) · [Cisco Nexus 9000 Series release notes, including NX-OS Live Protect shield release notes](https://www.cisco.com/c/en/us/support/switches/nexus-9000-series-switches/products-release-notes-list.html)
:::
