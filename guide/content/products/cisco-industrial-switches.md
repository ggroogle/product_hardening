---
title: Cisco industrial switches
vendor: cisco
practice: networking
order: 2
---

Industrial Ethernet switches in OT networks: Catalyst IE3100, IE3200, IE3300, IE3400 and IE9300, Cisco IE3500 and ESS embedded switches on IOS XE; legacy IE2000, IE4000, IE4010 and IE5000 on classic IOS. IR industrial routers and IE1000 aren't covered. Apply the [Catalyst switches checklist](cisco-catalyst-standalone.html) to the IT-side distribution and core.

::: warning
**Replace IE2000, IE4000 and IE5000 before their security fixes end.** End of sale 26 Jul 2024; security fixes end 26 Jul 2027 (their last IOS release, 15.2(8)E, on 31 Jul 2027); support ends 31 Jul 2029. IE4010: end of sale 31 Jul 2026, security fixes end 30 Jul 2029. Industrial Network Director support ended 28 Feb 2026.
:::

## Discover

::: checklist
- **Keep a live inventory of every industrial switch, model, release and location (Catalyst Center).** Provision > Inventory: add the Software Image column, then Export. Without Catalyst Center: `show version` and `show inventory` collected by your NCM tool. Record the site, cell and line each switch serves.
- **Inventory what's connected to each switch, passively (Cisco Cyber Vision, Essentials).** Sensor runs as an IOx app on IE3300 (4 GB models), IE3400, IE3500 and IE9300, and on Catalyst 9300 and 9400 at distribution; deep packet inspection of industrial protocols builds the asset list and flow map. Use active discovery only where the asset owner approves it. See [Attack surface and asset discovery](discover-attack-surface.html).
- **Record each switch's zone, criticality and the industrial protocols it carries.** PROFINET, EtherNet/IP (CIP), Modbus TCP; ASD and CISA list criticality and active protocols as high-priority inventory fields.
- **Record support dates per switch, and flag classic IOS models.** Catalyst Center EoX compliance; IE2000, IE4000 and IE5000 lose security fixes in July 2027, IE4010 in July 2029. See [End-of-life hardware and software review](discover-end-of-life.html).
- **Confirm no industrial switch is reachable from the internet.** External scan of every public IPv4 and IPv6 range you own, not just those in use. CISA: remove OT connections to the public internet. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Subscribe to IOS XE and classic IOS advisories.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory.
- **Check every advisory against your IE releases.** Cisco Software Checker (IOS, IOS XE); Catalyst Center: Tools > Security Advisories > Scan Network, Daily or Weekly. Classic IOS models take IOS advisories, not IOS XE ones.
- **Match OT asset vulnerabilities and CISA KEV entries against the inventory the same day (Cisco Cyber Vision).** Vulnerability knowledge base updated weekly and matched to discovered assets; record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#networking). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
- **Rank fixes by zone criticality and exposure, not severity score alone.** Weigh exploitation, working exploits, business criticality, exposure and existing controls (ISM-2173, ISM-2174).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Catalyst Center Software Image Management (SWIM).** Provision > Software Image Management: one golden image per IE family, switches off it flagged, distribution and activation in separate windows. Covers IE3x00, IE3500, IE9300, ESS and classic IOS IE2000, IE4000, IE4010 and IE5000. SWIM upgrades from internal flash: boot from internal flash, not the SD card; on 17.9.x or earlier, remove images from the SD card. See [Patch and config automation](patch-automation.html). (E8: patch operating systems)
- **Patch exploited flaws in hours, not weeks.** Mitigate within the hour without touching the process: block the vulnerable service at the conduit (ACL or firewall rule), disable it on the switch (web UI, SNMP, Smart Install, an industrial protocol), or isolate the cell under your isolation plan. Then remediate in the earliest production window the asset owner and safety lead sign off, with the image pre-staged by SWIM and a pre-approved emergency change. If safety rules out the ISM deadline, record the deviation and keep the compensating controls until the fix is in. [Essential Eight timeframes](framework.html#e8). ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Test each new image on a staging switch with your plant's configuration first.** Same model and image, with your PROFINET, CIP or Modbus, REP or PRP and PTP settings. ASD: set testing rigour, roll-out and roll-back for OT patching.
- **Run the recommended IOS XE release for each IE family.** Suggested release on software.cisco.com, per family (IE3x00 and ESS3300, IE3500, IE9300). Fixed releases: [Current threats](current-threats-cisco.html#networking).
- **Legacy IE2000, IE4000, IE4010 and IE5000: run the latest IOS 15.2(8)E release until replaced.** Security fixes end July 2027 (IE4010: July 2029). Cisco's replacements: IE3100, IE3200, IE3400 and IE3500 (DIN rail), IE9300 (rack).
- **Upgrade a REP ring one switch at a time.** A REP segment survives only one failed port; confirm `show rep topology` shows no segment failure before the next switch.
- **Upgrade a PRP network one LAN at a time.** All LAN-A switches, then `show prp channel <1|2> detail` shows both members up, then LAN-B. Singly attached devices on the LAN being upgraded lose connectivity: schedule them with the asset owner.
- **Verify every image before staging it.** Download only from software.cisco.com; `verify /md5 flash:<image>` against the published hash. ASD: firmware from a trusted location, cryptographically signed, signature checked.
- **Stage approved images and pre-loaded spares for remote sites.** Image repository in the industrial DMZ, not on a corporate share; one spare per model on the approved image; SD card or Catalyst Center Plug and Play for fast replacement.
- **Back up configs automatically to an OT-side repository.** `archive` with `path` and `write-memory`, or the Catalyst Center archive. ASD: keep OT configuration files out of the corporate document store. (E8: regular backups)
- **Keep a rollback path on every upgrade.** IOS XE: `install add file flash:<image>`, `install activate auto-abort-timer <minutes>`, `install commit` only after checks pass; keep twice the image size free in flash. See [Network firmware and appliance updates](patch-network-firmware.html).
:::

## Harden

### Management access

::: checklist
- **AAA via TACACS+ (Cisco ISE) with MFA (Cisco Duo), from an OT-side identity store.** ASD: separate OT administration from its IT counterparts; an OT domain in the corporate AD forest may not give that separation. Remove shared local logins. (E8: multi-factor authentication)
- **One local fallback account with a type 9 (scrypt) secret.** `username <name> privilege 15 algorithm-type scrypt secret <secret>`. Use only when TACACS+ is unreachable; every use raises your highest-severity alert. (E8: restrict administrative privileges)
- **SSHv2 only, from the OT management network.** `ip ssh version 2`; under `line vty 0 15`: `transport input ssh` and `access-class <mgmt-acl> in`. ASD: administer from privileged access workstations.
- **Disable the web UI and Telnet; on classic IOS, disable Smart Install.** `no ip http server`, `no ip http secure-server`; `no vstack` on IE2000, IE4000, IE4010 and IE5000 (Cisco reported continued exploitation of Smart Install in 2025).
- **Clear insecure features, and don't run insecure mode.** `show system insecure configuration` (IOS XE 17.18.2+) lists them; from 26.1.1 an upgrade adds `system mode insecure` if old commands exist: fix them, then remove it.
- **SNMPv3 only, with the ACL on the SNMPv3 group.** Remove v1/v2c communities. An ACL on the user can be dropped after a reload.
- **Broker all remote and vendor access; no inbound path to a switch.** Jump host in the industrial DMZ, or Cisco Secure Equipment Access, outbound-initiated, on IE3100, IE3300, IE3400, IE3500 and IE9300. ASD: OT connections start from inside the OT environment.
:::

### Industrial protocols and services

::: checklist
- **Turn off PROFINET where no PROFINET controller manages the switch.** On by default; `no profinet`. Where it's used: `profinet read-only` (IOS XE 26.1.1+) stops DCP changing the IP address, device name or factory settings.
- **Enable CIP only where EtherNet/IP management needs it, with a password.** Off by default; one VLAN only: `cip security password <password>` (stored as type 8 from 26.2.1), then `cip enable` on that VLAN interface.
- **Keep the Modbus TCP server off.** Off by default; `no scada modbus tcp server`. If needed, restrict clients with an ACL (Cisco warns of denial of service).
- **Run IOx only on switches that host an approved app.** Cyber Vision sensor or Secure Equipment Access agent; turn IOx off elsewhere.
- **Keep industrial protocols inside their zone.** No PROFINET, CIP or Modbus across the IT boundary; exchange data through the industrial DMZ.
:::

### Zones and conduits

::: checklist
- **Map every switch to an IEC 62443 zone and conduit.** Cell/area zones (Purdue levels 0 to 2) as their own VLANs and subnets; an allowed-flow matrix per conduit. See [Network segmentation and firewall rules](harden-segmentation.html).
- **Enforce every conduit: ACLs at minimum, a firewall with industrial protocol inspection where you can (Cisco Secure Firewall).** ASD: ACLs are the minimum control between OT zones.
- **Segment within a cell by group (Cisco ISE TrustSec, groups from Cisco Cyber Vision).** Cyber Vision shares asset groups with ISE over pxGrid (Advantage); quarantine an unpatched device to a restricted SGT.
- **Keep switch management off IT networks.** Dedicated OT management VLAN, reached only from the OT management network.
- **Use Meraki cloud management only for rugged switches outside process control.** IE3500 (26.1.1+) and IE9300 (26.2.1+) need internet access in Meraki mode, and the console is disabled.
:::

### Ports and cabinets

::: checklist
- **Lock cabinets; shut unused ports into an unused VLAN.** Treat switches in unlocked or remote enclosures as lower trust.
- **802.1X or MAB with profiling on access ports (Cisco ISE).** MAB for PLCs and I/O that can't do 802.1X.
- **Port security on ports to fixed devices.** Sticky or static MAC addresses; `switchport port-security violation restrict` on process-critical ports, so a violation alerts without cutting the process.
- **DHCP snooping and Dynamic ARP Inspection where devices use DHCP.** `ip dhcp snooping vlan <list>`, `ip arp inspection vlan <list>`; trust uplinks and ring ports only.
- **BPDU guard on edge ports.** `spanning-tree portfast bpduguard default`; REP ports drop STP BPDUs, so connect STP networks only at a segment edge.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Catalyst Center compliance.** Startup versus Running, Software Image, Critical Security (PSIRT) and EoX, validated by Cisco on IE3100 to IE3400; Policy > Compliance Overview. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Compare the running config with the approved baseline on a schedule.** `show archive config differences <baseline-file> system:running-config`.
- **Make every change a joint change with OT engineering.** Planned window, asset owner and network engineer sign-off; alert on changes outside approved windows.
- **Alert on new devices, new flows and controller changes (Cisco Cyber Vision, Advantage).** Behaviour baselines with deviation alerts; Cisco: alarms on unexpected variable changes or controller modifications.
- **Re-baseline after each IOS XE release you adopt.** Resilient Infrastructure releases (17.18.2, 26.1.1, 26.2.1) change defaults and block insecure commands; update the baseline and compliance rules.
- **Give every baseline exception an owner, expiry date and compensating control.** Unsupported switches that can't be replaced yet: segmentation, boundary controls and monitoring until they are (ISM-1809).
:::

## Validate

::: checklist
- **Authenticated NTP.** `ntp authenticate`, `ntp authentication-key` and `ntp trusted-key`. Timestamps must correlate across devices.
- **Syslog and command accounting to an OT-side collector, forwarded to the SOC (Splunk).** `logging host <ip>`; `aaa accounting commands 15 default start-stop group tacacs+`; forward through the industrial DMZ.
- **Alert on config changes, reloads, new admins, REP segment failures and PRP link loss.** Tell the SOC about maintenance windows so alerts are re-enabled afterwards.
- **After each patch window, confirm every switch runs the fixed release and every ring is whole.** Catalyst Center Software Image compliance (no device Outdated), or `show version` and `show install summary`; `show rep topology` and `show prp channel <1|2> detail`.
- **Test the isolation plan on a schedule.** Cut each cell and site off from IT and remote access as planned; confirm the process keeps running. ASD: test it regularly; set and record a target.
- **Restore a switch from backup on a spare.** Time it from failure to forwarding with the approved image and config; set and record a target.
- **Re-validate the security posture on a schedule (Catalyst Center, Cisco Cyber Vision).** Re-run compliance (Provision > Inventory: Actions > Compliance > Run Compliance) and review Cyber Vision risk scores and security posture reports (Advantage); set and record a review target; track open findings over time.
:::

::: sources
**Sources:** [ASD: Principles of operational technology cyber security](https://www.cyber.gov.au/publication/principles-of-operational-technology-cyber-security) · [ASD: Secure connectivity principles for OT](https://www.cyber.gov.au/publication/secure-connectivity-principles-for-operational-technology) · [ASD: Foundations for OT cyber security: asset inventory guidance](https://www.cyber.gov.au/publication/foundations-for-ot-cybersecurity-asset-inventory-guidance-for-owners-and-operators) · [CISA: Primary mitigations to reduce cyber threats to OT](https://www.cisa.gov/resources-tools/resources/primary-mitigations-reduce-cyber-threats-operational-technology) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
· [Cisco industrial Ethernet switches](https://www.cisco.com/site/us/en/products/networking/industrial-switches/index.html) · [End-of-life: IE4000](https://www.cisco.com/c/en/us/products/switches/industrial-ethernet-4000-series-switches/industrial-ethernet-4000-series-switches-eol.html) · [End-of-life: IE2000](https://www.cisco.com/c/en/us/products/collateral/switches/industrial-ethernet-2000-series-switches/ind-ethernet-2000-2000u-ip67-poe-ser-switch-eol.html) · [End-of-life: IE5000](https://www.cisco.com/c/en/us/products/collateral/switches/industrial-ethernet-5000-series-switches/indus-ethernet-5000-series-switch-eol.html) · [End-of-life: IE4010](https://www.cisco.com/c/en/us/products/collateral/switches/industrial-ethernet-4010-series-switches/industrial-ethernet-4010-series-eol.html) · [End-of-life: IOS 15.2(8)E for industrial switches](https://www.cisco.com/c/en/us/products/collateral/switches/industrial-ethernet-5000-series-switches/ios-release-15-2-8e-industrial-series-switches-eol.html) · [Industrial Network Director support](https://www.cisco.com/c/en/us/support/cloud-systems-management/industrial-network-director/series.html) · [Industrial Automation Networking Solution Brief](https://www.cisco.com/c/en/us/td/docs/solutions/Verticals/Solution_Briefs/IA_Networking_Solution_Brief.html) · [Catalyst Center validated profile: manufacturing (non-fabric)](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/cisco-validated-solution-profiles/validated-profile-mfg-nonfabric.html) · [Catalyst Center compatibility matrix](https://www.cisco.com/c/dam/en/us/td/docs/Website/enterprise/catalyst_center_compatibility_matrix/index.html) · [Cisco Cyber Vision data sheet](https://www.cisco.com/c/en/us/products/collateral/security/cyber-vision/cyber-vision-ds.html) · [Cyber Vision 5.4.x release notes](https://www.cisco.com/c/en/us/td/docs/security/cyber_vision/Release-Notes/Cisco-cyber-vision-release-notes-5-4-x.html)
· [IE3x00 and ESS3300 IOS XE 26.1.x release notes](https://www.cisco.com/c/en/us/td/docs/switches/lan/cisco_ie3X00/software/26-x/release-notes/26-1-x-rn-ie3x00-ess3300.html) · [IOS XE Resilient Infrastructure Playbook for Industrial IoT](https://www.cisco.com/c/en/us/td/docs/IIOT/routers/technical-reference/1101/resilient-infra-playbook/Cisco-IIoT-Resilient-Infrastructure.html) · [IE3x00: Configuring PROFINET](https://www.cisco.com/c/en/us/td/docs/switches/lan/cisco_ie3X00/software/17_4/b_profinet_17-4_iot_switch_cg/m_profinet_iot_switch_cg.html) · [IE3x00: Read-only PROFINET](https://www.cisco.com/c/en/us/td/docs/switches/lan/cisco_ie3X00/software/17_4/b_profinet_17-4_iot_switch_cg/m-read-only-profinet.html) · [IE3x00: CIP](https://www.cisco.com/c/en/us/td/docs/switches/lan/cisco_ie3X00/software/17_3/b_cip-modbus_17-3_iot_switch_cg/m_1610_cip-cg.html) · [IE3x00: Modbus](https://www.cisco.com/c/en/us/td/docs/switches/lan/cisco_ie3X00/software/17_3/b_cip-modbus_17-3_iot_switch_cg/m_modbus.html) · [IE3x00: REP](https://www.cisco.com/c/en/us/td/docs/switches/lan/cisco_ie3X00/software/17_4/b_redundancy_17-4_iot_switch_cg/m_1610-layer2-rep-cg.html) · [IE3x00: PRP](https://www.cisco.com/c/en/us/td/docs/switches/lan/cisco_ie3X00/software/17_4/b_redundancy_17-4_iot_switch_cg/m_prp_17-4.html) · [IE3400 Rugged data sheet](https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-ie3400-rugged-series/cat-ie3400-rugged-series-ds.html) · [Getting started with Cisco rugged switches in Meraki Dashboard](https://documentation.meraki.com/Switching/Cloud_Management_with_IOS_XE/Product_Information/Overviews_and_Datasheets/Cloud_Management_with_IOS_XE_Overview/Getting_Started_with_Cisco_Rugged_Switches_on_Dashboard) · [IoT Operations Dashboard: IE device configuration](https://developer.cisco.com/docs/iotod/ie-device-configuration-and-initiating-connection-to-od-17-13-1)
· [Smart Install client vulnerability advisory](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20180328-smi2) · [Smart Install supported devices](https://www.cisco.com/c/en/us/td/docs/switches/lan/smart_install/configuration/guide/smart_install/supported_devices.html) · [IOS and IOS XE SNMPv3 configuration restriction advisory](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-snmpv3-qKEYvzsy) · [IOS XE Software Hardening Guide](https://sec.cloudapps.cisco.com/security/center/resources/IOS_XE_hardening) · [Cisco Trust Center: Live Protect](https://www.cisco.com/site/us/en/about/trust-center/live-protect.html) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html)
:::
