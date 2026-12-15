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
- **Shield first, then patch (Cisco Live Protect).** Built into NX-OS 10.6(1)F+ (Monitor only; Enforce from 10.6(2)F); from 10.6(2)F it needs an Essentials licence or higher. 10.6(2)F list: N9300 and N9200 fixed switches with 24 GB+ RAM, N9300 Smart Switches, N9400; not N9500 or N9800; each shield lists its own models. Deploy from the CLI or API (`feature nxsecure`, `nxsecure policy add <package>`) or Nexus Dashboard; Monitor then Enforce mode (`nxsecure policy-id <policy-id> enforce`); no reboot; it buys time to patch in the planned window, not instead of patching; retire the shield once the fixed release is installed (the fixed-release upgrade removes it; otherwise `nxsecure policy remove <package>`). Check with Cisco for current device support.
- **Patch from a central platform: deploy Nexus Dashboard.** Manage > Fabric Software: image repository, Nexus 9000 releases checked against Cisco's recommended release, update groups (Auto-generate groups: Even odd keeps vPC peers apart), Prepare > Stage and validate ahead of the window, then Install update; ISSU where supported. See [Patch and config automation](patch-automation.html).
- **Patch exploited flaws in hours, not weeks.** Stage and validate the fixed image on every switch ahead of the change, then install by update group, ISSU where supported; the Live Protect shield above as the interim mitigation where the model supports it; a pre-approved emergency change. Internet-facing network devices: 48 hours; other network devices: 1 month (48 hours at ML3). [Essential Eight timeframes](framework.html#e8). Check with Cisco for current device support. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Run the recommended NX-OS release for each model.** Cisco's recommended release per platform, not the newest available.
- **Upgrade to the fixed release in the latest hardening advisory.** Check each switch in the Cisco Software Checker. Oct 2026 NX-OS hardening release: no workarounds, upgrading is the fix. Fixed releases: [Current threats](current-threats-cisco.html#hybrid-cloud).
- **Replace models past end of support.** No new fixes; shields are no substitute.
- **Back up configs off the switch and test a restore.** Secured server, not only switch flash.
- **Upgrade vPC pairs one switch at a time, primary first.** `show install all impact nxos bootflash:<image>`, then `install all nxos bootflash:<image>`; `show module` must show the switch active before the peer. See [Network firmware and appliance updates](patch-network-firmware.html).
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

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Nexus Dashboard (DCN Essentials; configuration-based security advisories and best-practice anomalies need Advantage).** Classic LAN fabrics: anomaly detection, software and hardware conformance, and Analyze > Advisories (security advisories, field notices, EoL/EoS). See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Checkpoint the approved config and diff it on a schedule.** `checkpoint <name>`; `show diff rollback-patch checkpoint <name> running-config`; revert with `rollback running-config checkpoint <name>`. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Nexus Dashboard-managed: fix every Out-of-Sync switch.** Configuration Compliance: checks every 24 hours by default; Resync on demand.
- **Check switches against Cisco's hardening guides (Cisco IQ, Standard or Signature support tier).** Assessments > Overview: Security Hardening and Configuration findings by severity; rules update when Cisco updates its OS hardening guides; Signature adds generated fix configuration. Check with Cisco which of your devices it assesses.
- **Re-baseline after each NX-OS release you adopt.** Check its release notes and the NX-OS hardening guide for new or changed defaults; update the checkpoint and baseline.
- **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes features left on, such as NX-API or Guest Shell.
:::

## Validate

::: checklist
- **NTP, and syslog to your SIEM (Splunk).**
- **Log every command via TACACS+ accounting (Cisco ISE).**
- **Alert on admin logins and config changes.** Odd hours, unexpected sources, any break-glass login.
- **Treat shield hits as attack signals (Cisco Live Protect).** `show nxsecure policy status` (Hits column), `show nxsecure log <policy-id>`; investigate the source. Check with Cisco for current device support.
- **Quarterly: review accounts and roles.**
- **After each patch window, confirm every switch runs the fixed release.** `show version` on each switch; Nexus Dashboard: Manage > Fabric Software > Devices, Current version column.
- **Alert on switches off the approved release.** Compare the inventory with your approved release per model. See [Exposure validation](validate-exposure-tenable.html).
- **Re-validate the security posture on a schedule (Nexus Dashboard, Cisco IQ).** Re-run the checkpoint diff and Configuration Compliance (Resync), and review advisories and Cisco IQ findings; set and record a target; track the trend.
:::

::: sources
**Sources:** [Cisco NX-OS Software Hardening Guide](https://sec.cloudapps.cisco.com/security/center/resources/securing_nx_os.html) · [Cisco Nexus 9000 Series NX-OS Security Configuration Guide, Release 10.6(x)](https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus9000/106x/configuration/security/cisco-nexus-9000-series-nx-os-security-configuration-guide-release-106x.html) · [Cisco Nexus 9000 Series release notes, including NX-OS Live Protect shield release notes](https://www.cisco.com/c/en/us/support/switches/nexus-9000-series-switches/products-release-notes-list.html) · [NX-OS 10.6(x) Security Configuration: Secure NX-OS with Live Protect](https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus9000/106x/configuration/security/cisco-nexus-9000-series-nx-os-security-configuration-guide-release-106x/m-secure-nx-os-with-live-protect.html) · [Live Protect for NX-OS solution overview](https://www.cisco.com/c/en/us/products/collateral/ios-nx-os-software/nx-os-software/solution-overview-nx-os-live-protect.html) · [Nexus Dashboard 4.3.1: Device security advisories](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/device-security-advisories.html) · [Cisco Trust Center: Live Protect](https://www.cisco.com/site/us/en/about/trust-center/live-protect.html)
· [Install Upgrade on Nexus Switches in vPC](https://www.cisco.com/c/en/us/support/docs/switches/nexus-9000-series-switches/221034-install-upgrade-on-nexus-switches-in-vpc.html) · [NX-OS 10.6(x) System Management: Rollback](https://www.cisco.com/c/en/us/td/docs/switches/datacenter/nexus9000/sw/106x/config-guides/sys-mgmt/cisco-nexus-9000-series-nx-os-system-management-configuration-guide-release-106x/m-configuring-rollback-10x.html) · [Nexus Dashboard 4.3.1: Fabric Software](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-your-fabric-software.html) · [Nexus Dashboard 4.3.1: Advisories](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/identifying-advisories.html) · [Nexus Dashboard 4.3.1: Configuration Compliance](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/configuration-compliance.html) · [Cisco ACI Hardening](https://www.cisco.com/c/en/us/td/docs/dcn/whitepapers/cisco-aci-hardening.html) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Cisco Data Center Networking Software Subscriptions](https://cisco.com/c/en/us/products/collateral/software/guide-c07-743994.html) · [Cisco Nexus Dashboard Data Sheet](https://www.cisco.com/c/en/us/products/collateral/data-center-analytics/nexus-dashboard/datasheet-c78-744371.html) · [Cisco IQ What's New](https://www.cisco.com/c/en/us/support/docs/cx/cisco-iq/onboarding-guide/cx225783-cisco-iq-what-s-new.html) · [Cisco IQ: how Cisco Support tiers unlock Cisco IQ capabilities](https://www.cisco.com/c/en/us/customer-success/video/demo/cisco-iq-fundamentals-how-cisco-support-tiers-unlock-cisco-iq-capabilities.html)
:::
