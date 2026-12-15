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
- **Deploy a central patching platform for every network and security device.** Catalyst Center SWIM (Catalyst), Meraki Dashboard (Meraki and Catalyst in Meraki Dashboard), Nexus Dashboard (NX-OS fabrics) or APIC (ACI), Intersight (UCS; Essentials tier or above on every server), Firewall Management Center or cloud-delivered Management Center in Security Cloud Control (Secure Firewall), Panorama or Strata Cloud Manager (PAN-OS: Essentials or Pro; Prisma SD-WAN IONs). Enrol 100% of devices and measure it; list any that can't be, with an owner and a manual procedure. ISM-0298: a centralised and managed approach that confirms patches applied. (E8: patch operating systems)
- **Keep a release register: every device, model, running release, owner and internet exposure.** Export it from the platforms above. E8: automated asset discovery at least fortnightly; ISM: at least daily (ISM-1807). (E8: patch operating systems)
- **Set one standard release per platform.** Catalyst Center `Mark as standard` (3.3.x; "golden" in 2.3.7). PAN-OS: `Preferred Releases` filter in `Device > Software`, per Palo Alto's release guidance.
- **Subscribe the network team to every vendor feed.** Cisco: My Notifications (advisories, field notices, EoL), RSS or cust-security-announce. Palo Alto Networks: Customer Support Portal email and `security.paloaltonetworks.com/rss.xml`.
:::

## Cadence and triggers

::: checklist
- **Exploited against you (detected or suspected): mitigate within 1 hour and remediate within 24 hours (ISM).** Working exploit: internet-facing devices 4 hours and 24 hours, others 24 and 48. Critical on an internet-facing device with no known exploit: mitigate within 4 hours, fix within 48. Mitigation clocks start when you knew, or should have known; remediation clocks at the later of that and fix availability (ISM-2178 to ISM-2182). The Essential Eight 48 hours is the minimum baseline. ISM-2183, ISM-2185 to ISM-2187 (December 2026). (E8: patch operating systems)
- **Internet-facing devices: patch within 48 hours if critical or exploited, otherwise two weeks; scan daily.** Firewalls, VPN gateways, edge routers. (E8: patch operating systems)
- **Other network devices: patch within one month; scan fortnightly.** ML3: 48 hours if critical or exploited, and firmware scanned fortnightly. (E8: patch operating systems)
- **Triage each advisory drop the same day.** Cisco publishes Wednesdays 1600 GMT, with IOS/IOS XE and NX-OS/FXOS in semiannual bundles. Palo Alto Networks: second Wednesday monthly, 09:00 US Pacific; actively exploited critical flaws can land any day. Threats: [Cisco](current-threats-cisco.html), [Palo Alto Networks](current-threats-paloalto.html).
- **Match advisories to the register automatically.** Catalyst Center `Tools > Security Advisories` with a Daily or Weekly recurring scan. Cisco openVuln API by software version. Strata Cloud Manager upgrade recommendations, including for devices hit by a chosen advisory (AIOps for NGFW Premium or Strata Cloud Manager Pro).
:::

## Do it

::: checklist
- **Verify every image before staging it.** IOS XE: `verify /sha512` against Cisco.com or the Bulk Hash File. Catalyst Center Integrity Verification against Known Good Values. Nexus Dashboard image status `Verified`. PAN-OS checks the image signature before installing.
- **Distribute early, activate in the window (Catalyst Center SWIM).** `Check Image Update Readiness` prechecks; activation `Now` or `Later`; automatic postchecks (CPU, route summary).
- **Run the emergency path from the platform: pre-stage the fixed image, then activate.** Catalyst Center SWIM: distribute, then activate `Now`. Management Center: `Prepare for upgrade`, then upgrade. Panorama: push the hotfix release from `Panorama > Device Deployment > Software`. Strata Cloud Manager: one-time software update schedule with `Download software in advance`. Intersight: `Upgrade Firmware`. (E8: patch operating systems)
- **Use a pre-approved emergency change for internet-facing devices, valid during change freezes.** No wait for the change board. ASD: patch within 48 hours through freezes.
- **Compress the rings for an exploited flaw: one device or HA pair per platform, check, then the rest inside the ISM remediation timeframe (24 hours if exploited against you).** Internet-facing devices first.
- **Mitigate while the fix rolls out: within the hour if exploited against you.** On Cisco devices that [Cisco Live Protect](add-ons-cisco.html#live-protect) supports, shield first, then patch: deploy the shield in Monitor, then Enforce mode, patch in the window it buys, and retire the shield once the fixed release is installed; check with Cisco for current device support. Otherwise apply the advisory's workaround or restrict access to the vulnerable service. Block with IPS signatures where the advisory lists them (Palo Alto Networks Threat IDs; Snort rules on Cisco Secure Firewall). Verify it works inside the same timeframe (ISM-2197), then check for compromise (ISM-2184).
- **Upgrade NX-OS fabrics in update groups (Nexus Dashboard `Manage > Fabric Software`).** vPC peers go in different groups by default. Pre- and post-update reports; optional maintenance-mode isolation.
- **Schedule Meraki upgrades by stage.** `Organization > Monitor > Firmware upgrades > Schedule Upgrades`, up to a month ahead. MS: `Switch > Staged Upgrades` (not for template-bound networks). MR: `Minimize client downtime`.
- **Upgrade Panorama and Log Collectors first, then deploy to firewalls.** Panorama can't manage firewalls on a later release train. `Panorama > Device Deployment > Software`; `Group HA Peers`; `HA Upgrade Orchestration` from PAN-OS 12.1.2.
- **Upgrade HA pairs one peer at a time.** Disable preemption on one peer; suspend, upgrade and restore each peer in turn; re-enable preemption. Manual procedure: active (or active-primary) peer first; Panorama HA Upgrade Orchestration: passive first. Check `show high-availability interface ha2` and sessions.
- **Have a rollback path ready before every upgrade, emergencies included.** Before: export a named config snapshot (PAN-OS), back up Nexus Dashboard, keep Management Center `Enable revert after successful upgrade` on. After: Meraki rolls back to the previous version within 14 days; a PAN-OS feature-release downgrade restores the pre-upgrade config and loses later changes.
:::

## Prove it

::: checklist
- **Track platform coverage: devices managed and reachable, as a share of the release register.** Catalyst Center inventory reachability, Meraki Dashboard device status, Panorama `Managed Devices > Summary` Device State, Management Center device list, Intersight claimed targets. Reconcile against daily discovery (ISM-1807, ISM-2171). Target: 100%. (E8: patch operating systems)
- **Show image and advisory compliance per device (Catalyst Center Compliance).** `Software Image` (running vs standard) and `Critical Security (PSIRT)`; Nexus Dashboard post-update reports.
- **Rescan after every rollout and measure, in hours, time to mitigate and time to fix.** Mitigation from when you knew; fix from when it was available, or when you knew if later (ISM-2178 to ISM-2182). ISM: 1 hour and 24 hours if exploited against you; 4 hours and 24 hours for a working exploit on internet-facing devices. Essential Eight 48 hours is the floor. Report misses with an owner and a date.
- **Track end-of-life for every model.** Cisco End-of-Sale and End-of-Life Products; replace devices that can't run a fixed release. See [End-of-life hardware and software review](discover-end-of-life.html). (E8: patch operating systems)
:::

## Product checklists

- [Catalyst switches](cisco-catalyst-standalone.html#patch) — IOS XE fixes, integrity checks, Live Protect
- [Cisco industrial switches](cisco-industrial-switches.html#patch) — Production-window upgrades, REP and PRP order, legacy IOS
- [Catalyst Center](cisco-catalyst-center.html#patch) — Appliance release, SWIM, backups
- [Dashboard (Meraki & Catalyst)](cisco-meraki.html#patch) — Org-wide firmware upgrade policy and rings
- [Meraki wireless](cisco-meraki-wireless.html#patch) — Staged access point upgrades
- [Meraki switches](cisco-meraki-switches.html#patch) — Live Protect, staged MS and Cloud Config upgrades
- [Meraki MX security and SD-WAN](cisco-meraki-mx.html#patch) — MX and Secure Router upgrades, Live Protect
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
**Sources:** [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD: Patching applications and operating systems](https://www.cyber.gov.au/publication/patching-applications-and-operating-systems) · [ASD: ISM (December 2026), Guidelines for system management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Intersight Managed Mode: Managing firmware (licence tier)](https://www.cisco.com/c/en/us/td/docs/unified_computing/Intersight/b_Intersight_Managed_Mode_Configuration_Guide/m_review_map_firmware_management.html) · [Threat Defense Upgrade Guide for Management Center 10.0: Upgrade Threat Defense](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/upgrade/management-center/100/upgrade-management-center-10-0/upgrade-threat-defense.html) · [Threat Defense upgrade guide for cloud-delivered Management Center](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/upgrade/cdfmc/upgrade-ftd-with-cdfmc.html) · [Update NGFWs managed by Strata Cloud Manager](https://docs.paloaltonetworks.com/ngfw/administration/update-firewalls) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [Cisco PSIRT openVuln API](https://developer.cisco.com/docs/psirt/) · [Catalyst Center 3.3.x: Manage software images](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_0100.html) · [Catalyst Center 2.3.7: Manage software images](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/2-3-7/user_guide/b_cisco_catalyst_center_user_guide_237/b_cisco_dna_center_ug_2_3_7_chapter_0100.html) · [Catalyst Center 3.3.x: Security advisories](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_01011.html) · [Catalyst Center 3.3.x: Compliance audit](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/m-compliance-audit-for-network-devices.html) · [Cisco IOS XE Software Forensic Data Collection Procedures](https://sec.cloudapps.cisco.com/security/center/resources/forensic_guides/iosxe_forensic_guide.html) · [Cisco End-of-Sale and End-of-Life Products](https://www.cisco.com/c/en/us/products/eos-eol-listing.html) · [Meraki: Managing firmware upgrades](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades) · [Meraki: Switching firmware upgrades](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Meraki_Switching_Firmware_Upgrades) · [Meraki: Access point firmware upgrade strategy](https://documentation.meraki.com/Wireless/Product_Information/Compatibility_and_Firmware/Access_Point_Firmware_Upgrade_Strategy) · [Nexus Dashboard 4.3.1: Managing your fabric software](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-your-fabric-software.html) · [Nexus Dashboard 4.3.1: Managing your system software](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-your-system-software.html) · [Palo Alto Networks product security assurance](https://www.paloaltonetworks.com/product-security-assurance) · [Panorama: Manage software and content updates](https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/manage-software-and-content-updates) · [Upgrade firewalls when Panorama is internet-connected](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/deploy-updates-to-firewalls-log-collectors-and-wildfire-appliances-using-panorama/upgrade-firewalls-when-panorama-is-internet-connected) · [PAN-OS: Upgrade an HA firewall pair (manual)](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/upgrade-the-firewall-pan-os/upgrade-an-ha-firewall-pair/manual-upgrade) · [PAN-OS: Downgrade to a previous feature release](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/downgrade-pan-os/downgrade-a-firewall-to-a-previous-feature-release) · [PAN-OS web help: Device > Software](https://docs.paloaltonetworks.com/ngfw/help/12-1/device/device-software) · [Strata Cloud Manager: NGFW upgrade recommendations](https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/health-and-software-management/upgrade-recommendations-ngfw) · [KB: Support PAN-OS Software Release Guidance](https://knowledgebase.paloaltonetworks.com/KCSArticleDetail?id=kA10g000000PMVi) · [Cisco Trust Center: Live Protect](https://www.cisco.com/site/us/en/about/trust-center/live-protect.html) · [NX-OS 10.6(x) Security Configuration: Secure NX-OS with Live Protect](https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus9000/106x/configuration/security/cisco-nexus-9000-series-nx-os-security-configuration-guide-release-106x/m-secure-nx-os-with-live-protect.html) · [Live Protect Configuration Guide](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide)
:::
