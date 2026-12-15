---
title: Attack surface and asset discovery
pillar: discover
order: 1
practices: security
vendors:
service: Attack surface and asset discovery
---

A live, owned inventory of every asset and internet-facing service (on premises, cloud, SaaS and OT), so each new advisory can be matched to what you run the same day.

## Own it

::: checklist
- **Give every system a named owner.** Each system has a designated system owner (ISM-1071); the CISO keeps a register of systems (ISM-1966).
- **Keep the registers the ISM expects, with owner, version, criticality and internet exposure for each entry.** Networked IT equipment (ISM-0336); software versions and patch histories (ISM-1493, ISM-1643); managed services (ISM-1736); outsourced cloud services, including SaaS (ISM-1637).
- **Bring OT into scope where you run it (CISA and ASD's ACSC OT asset inventory guidance).** Define scope; collect criticality, role, IP and MAC address, manufacturer, model and operating system; group into zones and conduits.
:::

## Cadence and triggers

::: checklist
- **Run automated asset discovery at least daily.** ISM-1807 (December 2026); the Essential Eight minimum is fortnightly, and ASD lets you align it with daily or weekly vulnerability scans. (E8: patch applications, patch operating systems)
- **Include the external attack surface in every discovery run.** Discover from inside and outside the network (ISM-2170). CISA BOD 23-01 sets every 7 days for US federal agencies.
- **Investigate every unknown asset as soon as discovery finds it.** ASD: treat it as suspicious until confirmed otherwise.
- **Update the inventory whenever a device is added or removed, including emergency changes.** Also on every new cloud subscription, SaaS app or internet-facing service.
- **Verify each register on a fixed cycle.** The ISM says "regularly verified" without a number: set and record a target.
:::

## Do it

::: checklist
- **Find unmanaged endpoints, network devices and IoT (Microsoft Defender for Endpoint device discovery).** `System > Settings > Device discovery`: Standard discovery (default); add authenticated network scans (SNMP) for switches, routers, firewalls and VPN gateways; onboard what you find.
- **Add OT and enterprise IoT devices (Microsoft Defender for IoT).** `System > Settings > Device discovery > Enterprise IoT`. Vulnerability assessment for IoT needs the Enterprise IoT Security licence (Microsoft 365 E5 or standalone).
- **Map the internet-facing estate from outside (Microsoft Defender External Attack Surface Management).** Seeds: domains, IP blocks, hosts, ASNs, Whois organisations, email contacts. Approved inventory is rescanned daily; review every `Candidate` and `Requires investigation` asset.
- **Track certificates and domains before they expire (Defender EASM inventory filters).** `Kind = SSL Cert`; save a query for domains expiring within 30 days.
- **Flag internet-facing Windows devices (Microsoft Defender for Endpoint).** `Assets > Devices`, `internet facing` tag; hunt with `DeviceInfo | where IsInternetFacing`. The tag drops after 48 hours with no new events.
- **Find exposed management interfaces, VPN portals and other edge devices.** ASD: audit what sits across the network edge and scan for undocumented edge devices. CISA BOD 23-02: off the internet, or behind a separate policy enforcement point, within 14 days of discovery. Palo Alto devices: [Customer Support Portal check](current-threats-paloalto.html#cybersecurity).
- **Watch your internet-facing services from outside (Cortex Xpanse).** Active attack surface management; Palo Alto says it indexes all IPv4 addresses multiple times a day.
- **Discover shadow IT SaaS (Microsoft Defender for Cloud Apps Cloud Discovery).** Catalogue of 31,000+ apps scored on 90+ risk factors. Feed it from Defender for Endpoint or a log collector for Cisco and Palo Alto firewall logs; data is analysed four times a day.
- **Pull endpoints, identities, cloud and external assets into one view (Microsoft Security Exposure Management).** Attack surface map and exposure graph; connectors for third-party CMDBs and vulnerability scanners. Public cloud only.
:::

## Prove it

::: checklist
- **Show dated discovery scans and their scope.** ASD assessors ask for a demonstration plus evidence of previous scans, checking the date and time stamp and scope.
- **Report coverage: assets with an owner, version and exposure status, against total discovered.** Include devices discovered but not onboarded (`Assets > Devices`).
- **Reconcile discovery results with the register (Defender EASM inventory changes dashboard).** ISM-2171. Every `Approved` host and IP maps to an owner; no `Candidate` older than your target; added and removed counts per asset type, last 7 or 30 days.
:::

## Product checklists

- [Microsoft Defender for Endpoint](microsoft-defender-endpoint.html#discover) — Unmanaged devices, internet-facing tag, network device scans
- [Catalyst Center](cisco-catalyst-center.html#discover) — Scheduled device discovery and inventory export
- [Cisco industrial switches](cisco-industrial-switches.html#discover) — Passive OT asset inventory with Cyber Vision sensors
- [Firewalls (Secure Firewall, ASA and Management Center)](cisco-firewall.html#discover) — Firewall inventory and interfaces that accept management
- [Next-generation firewalls](paloalto-ngfw.html#discover) — Firewall inventory and exposed management interfaces
- [Cortex Cloud](paloalto-cortex-cloud.html#discover) — Onboarded cloud accounts and asset owners
- [Azure and hybrid cloud posture review](discover-azure-posture.html) — Cloud resources and internet exposure
- [End-of-life hardware and software review](discover-end-of-life.html) — Versions against vendor support dates
- [Vulnerability scanning and pen testing](prioritise-vuln-scanning.html) — Scan what discovery finds

::: sources
**Sources:** [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD: Essential Eight assessment process guide](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-assessment-process-guide) · [ISM: Guidelines for cyber security roles (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-cyber-security-roles) · [ISM: Guidelines for information technology equipment (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-information-technology-equipment) · [ISM: Guidelines for system management (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [ISM: Guidelines for procurement and outsourcing (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-procurement-and-outsourcing) · [ASD: Mitigation strategies for edge devices](https://www.cyber.gov.au/publication/mitigation-strategies-for-edge-devices-practitioner-guidance) · [CISA: Foundations for OT cybersecurity: asset inventory guidance](https://www.cisa.gov/resources-tools/resources/foundations-ot-cybersecurity-asset-inventory-guidance-owners-and-operators) · [CISA BOD 23-01](https://www.cisa.gov/news-events/directives/bod-23-01-improving-asset-visibility-and-vulnerability-detection-federal-networks) · [CISA BOD 23-02](https://www.cisa.gov/news-events/directives/binding-operational-directive-23-02) · [Defender for Endpoint device discovery](https://learn.microsoft.com/en-us/defender-endpoint/device-discovery) · [Investigate devices: internet-facing devices](https://learn.microsoft.com/en-us/defender-endpoint/investigate-machines) · [Defender EASM overview](https://learn.microsoft.com/en-us/azure/external-attack-surface-management/overview) · [Defender EASM: understand inventory assets](https://learn.microsoft.com/en-us/azure/external-attack-surface-management/understanding-inventory-assets) · [Defender EASM inventory filters](https://learn.microsoft.com/en-us/azure/external-attack-surface-management/inventory-filters) · [Defender for Cloud Apps: cloud discovery](https://learn.microsoft.com/en-us/defender-cloud-apps/set-up-cloud-discovery) · [What is Microsoft Security Exposure Management?](https://learn.microsoft.com/en-us/security-exposure-management/microsoft-security-exposure-management) · [Cortex Xpanse](https://www.paloaltonetworks.com/cortex/cortex-xpanse)
:::
