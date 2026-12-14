---
title: Standalone Nexus switches
vendor: cisco
practice: hybrid-cloud
order: 7
---

NX-OS Nexus switches managed one by one, not as part of an ACI fabric. Applies with or without Nexus Dashboard.

## Discover

::: checklist
- **Keep a live inventory of every switch, model and NX-OS release.** `show version`, `show module` and `show inventory` collected by your NCM tool; or Nexus Dashboard: Manage > Inventory.
- **Record features that widen exposure.** `show feature`: NX-API, Bash, NGOAM, MPLS OAM.
- **Track end of support per model.** See [End-of-life hardware and software review](discover-end-of-life.html).
- **Confirm mgmt0, SSH or NX-API isn't reachable from the internet.** External scan of your public ranges. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Subscribe to NX-OS advisories.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory. Scheduled NX-OS advisory bundles: fourth Wednesday of February and August.
- **Nexus Dashboard-managed: review advisories matched to your switches.** Analyze > Advisories; per switch: Manage > Inventory > Advisories tab.
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#hybrid-cloud). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Run the recommended NX-OS release for each model.** Cisco's recommended release per platform, not the newest available.
- **Upgrade to the fixed release in the latest hardening advisory.** Check each switch in the Cisco Software Checker. Oct 2026 NX-OS hardening release: no workarounds, upgrading is the fix. Fixed releases: [Current threats](current-threats-cisco.html#hybrid-cloud).
- **Apply shields until patched, where the model supports it (Cisco Live Protect).** Built into NX-OS 10.6(1)F+; from 10.6(2)F it needs an Essentials licence or higher. 10.6(2)F list: N9300 and N9200 fixed switches with 24 GB+ RAM, N9300 Smart Switches, N9400; each shield lists its own models. Deploy from the CLI or API (`nxsecure`) or Nexus Dashboard; no reboot; each shield retires once the fix is installed. Check with Cisco for current device support.
- **Replace models past end of support.** No new fixes; shields are no substitute.
- **Back up configs off the switch and test a restore.** Secured server, not only switch flash.
- **Upgrade vPC pairs one switch at a time, primary first.** `show install all impact nxos bootflash:<image>`, then `install all nxos bootflash:<image>`; `show module` must show the switch active before the peer.
- **Nexus Dashboard-managed: stage and upgrade in groups.** Manage > Fabric Software: Images, Update groups (Auto-generate groups: Even odd), Prepare > Stage and validate, Install update. See [Network firmware and appliance updates](patch-network-firmware.html).
- **Pre-approve an emergency change for exploited flaws.** Internet-facing network devices: 48 hours; other network devices: 1 month (48 hours at ML3). [Essential Eight timeframes](framework.html#e8).
:::

## Harden

### Management access

::: checklist
- **Management on mgmt0 in the management VRF.** Separate from production traffic.
- **TACACS+ with MFA (Cisco ISE, Cisco Duo).** ISE 3.3 Patch 1+ supports Duo MFA natively for TACACS+ (push or phone only); earlier releases use the Duo Authentication Proxy over RADIUS.
- **Least-privilege roles; remove shared logins.** Every change traces to a named person.
- **SSH and SNMP from the management subnet only.**
- **One vaulted break-glass local account.** Only when TACACS+ is unreachable; change its password after each use.
:::

### Configuration

::: checklist
- **Keep the default strict CoPP profile; investigate unexpected drops.** A tested custom copy is fine. `show policy-map interface control-plane`.
- **Disable NX-API, Bash, Guest Shell and Telnet where unused.** `no feature nxapi`, `no feature bash-shell` (off by default), `guestshell destroy`, `no feature telnet`. Guest Shell has been abused in real NX-OS intrusions: CISA [countermeasure CM0148](https://www.cisa.gov/eviction-strategies-tool/info-countermeasures/CM0148).
- **If you need NX-API, bind it to the management VRF with TLS 1.2.** `nxapi use-vrf management`; TLSv1.2 is the default. Keep it off production interfaces.
- **SNMPv3 only; disable unused features.** Remove SNMPv1 and v2c communities.
- **Authenticate routing peers and NTP sources.** Stops injected routes and clock shifts.
:::

### Drift

::: checklist
- **Checkpoint the approved config and diff it on a schedule.** `checkpoint <name>`; `show diff rollback-patch checkpoint <name> running-config`; revert with `rollback running-config checkpoint <name>`. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Nexus Dashboard-managed: fix every Out-of-Sync switch.** Configuration Compliance: checks every 24 hours by default; Resync on demand.
:::

## Validate

::: checklist
- **NTP, and syslog to your SIEM (Splunk).**
- **Log every command via TACACS+ accounting (Cisco ISE).**
- **Alert on admin logins and config changes.** Odd hours, unexpected sources, any break-glass login.
- **Treat shield hits as attack signals (Cisco Live Protect).** `show nxsecure policy status` (Hits column), `show nxsecure log <policy-id>`; investigate the source.
- **Quarterly: review accounts and roles.**
- **After each patch window, confirm every switch runs the fixed release.** `show version` on each switch; Nexus Dashboard: Manage > Fabric Software > Devices, Current version column.
- **Alert on switches off the approved release.** Compare the inventory with your approved release per model. See [Exposure validation](validate-exposure-tenable.html).
:::

::: sources
**Sources:** [Cisco NX-OS Software Hardening Guide](https://sec.cloudapps.cisco.com/security/center/resources/securing_nx_os.html) · [Cisco Nexus 9000 Series NX-OS Security Configuration Guide, Release 10.6(x)](https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus9000/106x/configuration/security/cisco-nexus-9000-series-nx-os-security-configuration-guide-release-106x.html) · [Cisco Nexus 9000 Series release notes, including NX-OS Live Protect shield release notes](https://www.cisco.com/c/en/us/support/switches/nexus-9000-series-switches/products-release-notes-list.html)
· [Install Upgrade on Nexus Switches in vPC](https://www.cisco.com/c/en/us/support/docs/switches/nexus-9000-series-switches/221034-install-upgrade-on-nexus-switches-in-vpc.html) · [NX-OS 10.6(x) System Management: Rollback](https://www.cisco.com/c/en/us/td/docs/switches/datacenter/nexus9000/sw/106x/config-guides/sys-mgmt/cisco-nexus-9000-series-nx-os-system-management-configuration-guide-release-106x/m-configuring-rollback-10x.html) · [Nexus Dashboard 4.3.1: Fabric Software](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-your-fabric-software.html) · [Nexus Dashboard 4.3.1: Advisories](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/identifying-advisories.html) · [Nexus Dashboard 4.3.1: Configuration Compliance](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/configuration-compliance.html) · [Cisco ACI Hardening](https://www.cisco.com/c/en/us/td/docs/dcn/whitepapers/cisco-aci-hardening.html) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model)
:::
