---
title: Network firmware and appliance updates
pillar: patch
order: 3
practices: networking, security, hybrid-cloud
vendors: cisco, paloalto
service: Network firmware and appliance updates
---

Patch switches, routers, firewalls, wireless and data-centre fabrics at scale: release register, advisory feeds, standard images, staged rollout, HA order and rollback.

## Own it

::: checklist
- **Keep a release register: every device, model, running release, owner and internet exposure.** Catalyst Center, Meraki Dashboard, Nexus Dashboard and Panorama inventories. E8: automated asset discovery at least fortnightly. (E8: patch operating systems)
- **Set one standard release per platform.** Catalyst Center `Mark as standard` (3.3.x; "golden" in 2.3.7). PAN-OS: `Preferred Releases` filter in `Device > Software`, per Palo Alto's release guidance.
- **Subscribe the network team to every vendor feed.** Cisco: My Notifications (advisories, field notices, EoL), RSS or cust-security-announce. Palo Alto Networks: Customer Support Portal email and `security.paloaltonetworks.com/rss.xml`.
- **Pre-approve an emergency change for internet-facing devices, valid during change freezes.** ASD: patch within 48 hours through freezes. No fix yet: apply the vendor workaround or restrict access to the vulnerable service, then patch.
:::

## Cadence and triggers

::: checklist
- **Internet-facing devices: patch within 48 hours if critical or exploited, otherwise two weeks; scan daily.** Firewalls, VPN gateways, edge routers. (E8: patch operating systems)
- **Other network devices: patch within one month; scan fortnightly.** ML3: 48 hours if critical or exploited, and firmware scanned fortnightly. (E8: patch operating systems)
- **Triage each advisory drop the same day.** Cisco publishes Wednesdays 1600 GMT, with IOS/IOS XE and NX-OS/FXOS in semiannual bundles. Palo Alto Networks: second Wednesday monthly, 09:00 US Pacific; actively exploited critical flaws can land any day. Threats: [Cisco](current-threats-cisco.html), [Palo Alto Networks](current-threats-paloalto.html).
- **Match advisories to the register automatically.** Catalyst Center `Tools > Security Advisories` with a Daily or Weekly recurring scan. Cisco openVuln API by software version. Strata Cloud Manager upgrade recommendations, including for devices hit by a chosen advisory (AIOps for NGFW Premium or Strata Cloud Manager Pro).
:::

## Do it

::: checklist
- **Verify every image before staging it.** IOS XE: `verify /sha512` against Cisco.com or the Bulk Hash File. Catalyst Center Integrity Verification against Known Good Values. Nexus Dashboard image status `Verified`. PAN-OS checks the image signature before installing.
- **Distribute early, activate in the window (Catalyst Center SWIM).** `Check Image Update Readiness` prechecks; activation `Now` or `Later`; automatic postchecks (CPU, route summary).
- **Upgrade NX-OS fabrics in update groups (Nexus Dashboard `Manage > Fabric Software`).** vPC peers go in different groups by default. Pre- and post-update reports; optional maintenance-mode isolation.
- **Schedule Meraki upgrades by stage.** `Organization > Monitor > Firmware upgrades > Schedule Upgrades`, up to a month ahead. MS: `Switch > Staged Upgrades` (not for template-bound networks). MR: `Minimize client downtime`.
- **Upgrade Panorama and Log Collectors first, then deploy to firewalls.** Panorama can't manage firewalls on a later release train. `Panorama > Device Deployment > Software`; `Group HA Peers`; `HA Upgrade Orchestration` from PAN-OS 12.1.2.
- **Upgrade HA pairs one peer at a time.** Disable preemption on one peer; suspend, upgrade and restore each peer in turn; re-enable preemption. Manual procedure: active (or active-primary) peer first; Panorama HA Upgrade Orchestration: passive first. Check `show high-availability interface ha2` and sessions.
- **Keep a rollback path for every upgrade.** Before: export a named config snapshot (PAN-OS) and back up Nexus Dashboard. After: Meraki rolls back to the previous version within 14 days; a PAN-OS feature-release downgrade restores the pre-upgrade config and loses later changes.
:::

## Prove it

::: checklist
- **Show image and advisory compliance per device (Catalyst Center Compliance).** `Software Image` (running vs standard) and `Critical Security (PSIRT)`; Nexus Dashboard post-update reports.
- **Rescan after every rollout and measure advisory-to-fixed time.** Internet-facing: 48 hours for critical or exploited. Report misses with an owner and a date.
- **Track end-of-life for every model.** Cisco End-of-Sale and End-of-Life Products; replace devices that can't run a fixed release. See [End-of-life hardware and software review](discover-end-of-life.html). (E8: patch operating systems)
:::

## Product checklists

- [Standalone Catalyst switches](cisco-catalyst-standalone.html#patch) — IOS XE fixes, integrity checks, Live Protect
- [Catalyst Center](cisco-catalyst-center.html#patch) — Appliance release, SWIM, backups
- [Catalyst in Meraki Dashboard](cisco-catalyst-meraki.html#patch) — Dashboard-scheduled IOS XE upgrades
- [Standalone Nexus switches](cisco-nexus-standalone.html#patch) — Recommended NX-OS releases and shields
- [Nexus Dashboard and ACI](cisco-nexus-dashboard.html#patch) — Dashboard, APIC and fabric releases
- [Firewalls (Secure Firewall, ASA and Management Center)](cisco-firewall.html#patch) — ASA, FTD and Management Center fixes
- [Remote access VPN](cisco-remote-access-vpn.html#patch) — Internet-facing VPN fixes
- [UCS servers, UCS Manager and Intersight](cisco-ucs.html#patch) — CIMC, BIOS and fabric interconnect firmware
- [Next-generation firewalls (PAN-OS on PA-Series and VM-Series)](paloalto-ngfw.html#patch) — PAN-OS releases, EoL, content updates
- [Panorama and Strata Cloud Manager](paloalto-panorama.html#patch) — Panorama patching and config export
- [GlobalProtect](paloalto-globalprotect.html#patch) — Gateway fixes and app versions
- [Prisma SD-WAN](paloalto-prisma-sdwan.html#patch) — ION releases and end-of-life
- [Rapid Exposure Assessment](prioritise-rapid-exposure.html) — Same-day triage of new advisories

::: sources
**Sources:** [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD: Patching applications and operating systems](https://www.cyber.gov.au/publication/patching-applications-and-operating-systems) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [Cisco PSIRT openVuln API](https://developer.cisco.com/docs/psirt/) · [Catalyst Center 3.3.x: Manage software images](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_0100.html) · [Catalyst Center 2.3.7: Manage software images](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/2-3-7/user_guide/b_cisco_catalyst_center_user_guide_237/b_cisco_dna_center_ug_2_3_7_chapter_0100.html) · [Catalyst Center 3.3.x: Security advisories](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_01011.html) · [Catalyst Center 3.3.x: Compliance audit](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/m-compliance-audit-for-network-devices.html) · [Cisco IOS XE Software Forensic Data Collection Procedures](https://sec.cloudapps.cisco.com/security/center/resources/forensic_guides/iosxe_forensic_guide.html) · [Cisco End-of-Sale and End-of-Life Products](https://www.cisco.com/c/en/us/products/eos-eol-listing.html) · [Meraki: Managing firmware upgrades](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades) · [Meraki: Switching firmware upgrades](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Meraki_Switching_Firmware_Upgrades) · [Meraki: Access point firmware upgrade strategy](https://documentation.meraki.com/Wireless/Product_Information/Compatibility_and_Firmware/Access_Point_Firmware_Upgrade_Strategy) · [Nexus Dashboard 4.3.1: Managing your fabric software](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-your-fabric-software.html) · [Nexus Dashboard 4.3.1: Managing your system software](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-your-system-software.html) · [Palo Alto Networks product security assurance](https://www.paloaltonetworks.com/product-security-assurance) · [Panorama: Manage software and content updates](https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/manage-software-and-content-updates) · [Upgrade firewalls when Panorama is internet-connected](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/deploy-updates-to-firewalls-log-collectors-and-wildfire-appliances-using-panorama/upgrade-firewalls-when-panorama-is-internet-connected) · [PAN-OS: Upgrade an HA firewall pair (manual)](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/upgrade-the-firewall-pan-os/upgrade-an-ha-firewall-pair/manual-upgrade) · [PAN-OS: Downgrade to a previous feature release](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/downgrade-pan-os/downgrade-a-firewall-to-a-previous-feature-release) · [PAN-OS web help: Device > Software](https://docs.paloaltonetworks.com/ngfw/help/12-1/device/device-software) · [Strata Cloud Manager: NGFW upgrade recommendations](https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/health-and-software-management/upgrade-recommendations-ngfw) · [KB: Support PAN-OS Software Release Guidance](https://knowledgebase.paloaltonetworks.com/KCSArticleDetail?id=kA10g000000PMVi)
:::
