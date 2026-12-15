---
title: Network segmentation and firewall rules
pillar: harden
order: 2
practices: networking, security
vendors: cisco, paloalto
service: Network segmentation and firewall rules
---

Zones by criticality, an isolated management network, default deny between and inside zones, and every firewall rule owned, used and recertified.

## Own it

::: checklist
- **Give every firewall estate an owner, and every rule an owner, business reason and review date.** ASD: assign accountable owners to management platforms, cross-zone admin paths and vendor connections, and review their reach regularly.
- **Keep the zone model and allowed-flow matrix current.** Network documentation with diagrams of every connection into the network (ISM-0518, ISM-0516). ASD: continuously validate the documented network against the live one.
:::

## Cadence and triggers

::: checklist
- **Review the related rules on every network change.** ASD triggers: address reassignments, DNS changes, new routes, rule creation, system onboarding and decommissioning.
- **Test each gateway's configuration after every change and at least every six months.** Confirm it still matches the expected security configuration (ISM-1037).
- **Recertify every rule with its owner: set and record a target.** This framework reviews Harden drift at least quarterly ([operating rhythm](framework.html#rhythm)). Pull hit counts before each review.
- **Exercise a containment playbook at least annually.** Incident response plan exercised at least annually (ISM-1784). ASD: time it from the decision to verified enforcement on every enforcement point.
:::

## Do it

::: checklist
- **Segregate the network into zones by the criticality of servers, services and data.** ISM-1181. Separate your network from service providers' networks (ISM-1577); no VLANs between security domains (ISM-0529).
- **Reach management interfaces only from a dedicated management network.** Segregated from the wider network and the internet (ISM-2160, ISM-1863). Management traffic only from administrative infrastructure (ISM-1386); other devices can't open connections to it (ISM-1899).
- **Deny by default between zones and log what the default rule drops (Palo Alto `interzone-default`).** It denies by default; override it and set Log at Session End.
- **Don't trust traffic inside a zone (Palo Alto `intrazone-default` allows it).** Put server tiers in separate zones or write explicit intrazone rules. Keep servers functionally separate and minimise server-to-server traffic (ISM-0385, ISM-1479).
- **Enforce east-west by group, not address (Cisco ISE TrustSec).** Security Group Tags and SGACLs in the egress matrix. Change the default from Permit IP to Deny IP (`Work Centers > TrustSec > TrustSec Policy > Matrix`) only after mapping critical services and adding a fallback SGACL.
- **Write rules by application and user, not port (Palo Alto App-ID).** Service `application-default`; Policy Optimizer lists the applications seen on each port-based rule so you can convert it.
- **Remove any-any and whole-network rules.** ASD warning signs: rules that allow more than applications need, and whole networks allowed when only a few systems talk. Limit flows to business need (ISM-1182).
- **Find unused rules from hit counts (Palo Alto Policy Optimizer).** Rule Usage filter over a timeframe, e.g. 30 days; Disable or Tag, then Delete once the owner agrees. Counts persist through reboots and upgrades but aren't synchronised between HA peers: check both.
- **Find never-hit rules (Cisco Secure Firewall).** Access control or prefilter policy editor, `Analyze` menu: rule hit counts (`Manage Rule Hit Counts` in cloud-delivered Management Center), filter Never Hit Rules; `show rule hits` on Threat Defense. Counts persist through reboots and upgrades.
- **Record every path you can't close as an exception.** Owner, business reason, risk treatment, review date and planned removal date (ASD).
- **Block unauthorised remote access and RMM tools at the gateway.** Keep an authorised list (ISM-2149); block the rest (ISM-2150).
:::

## Prove it

::: checklist
- **Test real paths from each zone, not the diagram.** E.g. RDP to domain controllers from a user VLAN must fail. ASD: assess legacy, vendor, admin and bypass routes too.
- **Compare observed flows with the approved matrix.** ASD: correlate firewall policy, IPAM, CMDB and flow monitoring; give each difference an owner and a remediation date.
- **Report rule hygiene at each recertification.** Rules without an owner, unused rules, any-any rules, expired exceptions and containment drill time.
:::

## Product checklists

- [Firewalls (Secure Firewall, ASA and Management Center)](cisco-firewall.html#harden) — Management access and rulebase hygiene on Cisco firewalls
- [Next-generation firewalls (PAN-OS on PA-Series and VM-Series)](paloalto-ngfw.html#harden) — App-ID rules, Zone Protection, management interface
- [Panorama and Strata Cloud Manager](paloalto-panorama.html#harden) — Central policy and admin access for Palo Alto firewalls
- [Prisma SD-WAN](paloalto-prisma-sdwan.html#harden) — Zone-based firewall and ION management access
- [Catalyst switches](cisco-catalyst-standalone.html#harden) — Management subnet, unused ports, switch admin access
- [Cisco industrial switches](cisco-industrial-switches.html#harden) — IEC 62443 zones and conduits, OT management separation
- [Standalone Nexus switches](cisco-nexus-standalone.html#harden) — Management VRF and data-centre switch admin access
- [Nexus Dashboard and ACI](cisco-nexus-dashboard.html#harden) — Out-of-band management, fabric controller access and roles
- [Meraki wireless](cisco-meraki-wireless.html#harden) — Guest isolation, SSID firewall rules and VLANs
- [Meraki switches](cisco-meraki-switches.html#harden) — 802.1X ports, switch ACLs and adaptive policy
- [Meraki MX security and SD-WAN](cisco-meraki-mx.html#harden) — Inbound deny, layer 3/7 rules and AutoVPN
- [Hyper-V](microsoft-hyper-v.html#harden) — Separate host management, migration and storage networks
- [Isolate or retire Server 2012](harden-legacy-server.html) — Segments for servers that can't be patched

::: sources
**Sources:** [ISM: Guidelines for networking](https://www.cyber.gov.au/ism/latest/guidelines-for-networking) · [ISM: Guidelines for system management](https://www.cyber.gov.au/ism/latest/guidelines-for-system-management) · [ISM: Guidelines for gateways](https://www.cyber.gov.au/ism/latest/guidelines-for-gateways) · [ISM: Guidelines for cyber security incidents](https://www.cyber.gov.au/ism/latest/guidelines-for-cyber-security-incidents) · [ASD: Network segmentation and segregation: anti-patterns](https://www.cyber.gov.au/publication/network-segmentation-and-segregation-anti-patterns) · [ASD: Implementing network segmentation and segregation](https://www.cyber.gov.au/publication/implementing-network-segmentation-and-segregation) · [PAN-OS: Enable logging for traffic that doesn't match any rules](https://docs.paloaltonetworks.com/content/techdocs/en_US/best-practices/internet-gateway-best-practices/best-practice-internet-gateway-security-policy/define-the-initial-internet-gateway-security-policy/step-5-enable-logging-for-traffic-that-doesnt-match-any-rules.html) · [PAN-OS: Security policy rule optimization](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-admin/app-id/security-policy-rule-optimization) · [PAN-OS: View policy rule usage](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-admin/monitoring/view-policy-rule-usage) · [Cisco: View rule hit counts](https://docs.manage.security.cisco.com/cdfmc/t_viewing_policy_hit_counts.html) · [Cisco: TrustSec allow-list model with SDA](https://www.cisco.com/c/en/us/support/docs/cloud-systems-management/dna-center/215516-trustsec-whitelist-model-with-sda.html)
:::
