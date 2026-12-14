---
title: Rapid Exposure Assessment
pillar: prioritise
order: 1
practices: security
vendors:
service: Rapid Exposure Assessment
---

Check, on the day a flaw is reported as exploited, whether it affects anything you expose to the internet, then decide who fixes it and by when.

## Own it

::: checklist
- **Name an owner and a deputy for the exploited-vulnerability watch.** One person checks the CISA KEV catalogue, vendor advisories and ASD alerts every business day.
- **Give every internet-facing asset an owner who can approve an urgent change.** The change plan defines urgent changes and who approves them (ISM-0912).
- **Keep a register of internet-facing products with exact versions.** Edge devices, VPNs, management interfaces and online services; versions and patch histories (ISM-1493, ISM-1643).
:::

## Cadence and triggers

::: checklist
- **Subscribe to the CISA KEV catalogue.** Email updates, or pull the CSV or JSON feed into your ticketing tool.
- **Subscribe to vendor advisories and ASD alerts by RSS or email.** Cisco Security Advisories, Microsoft Security Update Guide, Palo Alto Networks Security Advisories, cyber.gov.au alerts.
- **Triage each new KEV entry or vendor critical advisory the day it is published.** ISM clocks start when you become aware, or could reasonably have become aware (ISM-2178, ISM-2179); the Essential Eight 48-hour clock starts at patch release. (E8: patch applications, patch operating systems)
- **Scan online services and internet-facing servers and network devices daily.** The ISM adds high-risk applications (ISM-2202). (E8: patch applications, patch operating systems, ML1)
:::

## Do it

::: checklist
- **Match each advisory to the register: product, version, exposure.** Mark each asset affected, not affected or unknown, and check unknowns by hand. Exploited flaws by vendor: [Cisco](current-threats-cisco.html), [Microsoft](current-threats-microsoft.html), [Palo Alto Networks](current-threats-paloalto.html).
- **Fix exploited flaws first.** Treat a recent KEV entry as high priority whatever its EPSS score. KEV also flags known ransomware use.
- **Rank everything else by exploitation, exposure and business impact.** ISM-2173; never on severity scores alone (ISM-2174). SSVC decision points: Exploitation, Technical impact, Automatable, Mission prevalence, Public well-being impact. Don't multiply EPSS by CVSS.
- **Check exploited edge devices for compromise before you patch.** A patch doesn't remove an attacker who is already in. Look for indicators of compromise before and after; the ISM expects it whenever exploitation against you is detected or suspected (ISM-2184).
- **Patch internet-facing systems within 48 hours when the flaw is critical or a working exploit exists.** Otherwise within two weeks. (E8: patch applications, patch operating systems) The ISM sets shorter timeframes: [Essential Eight timeframes](framework.html#e8).
- **If you can't patch in time, restrict exposure and add temporary controls.** Vendor mitigations count toward the Essential Eight timeframe. Record the risk and the date you'll fix it.
- **Take management interfaces off the internet.** Routers, switches, firewalls, VPN concentrators, proxies, load balancers, iLO and iDRAC: internal network only, or behind an access-control point separate from the interface itself.
- **Require phishing-resistant MFA on remote access and edge devices.** Phishing-resistant MFA for users of online services from ML2. (E8: multi-factor authentication)
- **Replace internet-facing network devices the vendor no longer supports.** ISM-1753. End-of-life dates are on the threats pages.
:::

## Prove it

::: checklist
- **Record a decision for every KEV entry and critical advisory.** Date seen, affected assets, decision, owner, date closed.
- **Measure the time from patch release to fix against 48 hours.** Report each miss with its compensating control and expiry date.
- **Close only after a clean rescan.** The next daily scan shows the fixed version.
- **Confirm from the internet that no management interface responds.** External scan; ASD CHIPs reports if you are enrolled.
:::

## Product checklists

- [Firewalls (Secure Firewall, ASA and Management Center)](cisco-firewall.html#prioritise) — Match exploited firewall flaws to your releases
- [Remote access VPN](cisco-remote-access-vpn.html#prioritise) — Match exploited VPN flaws to headend releases
- [Next-generation firewalls (PAN-OS on PA-Series and VM-Series)](paloalto-ngfw.html#harden) — Keep the management interface off the internet
- [GlobalProtect](paloalto-globalprotect.html#prioritise) — Match exploited GlobalProtect flaws to your releases
- [Exchange Server (on-premises)](microsoft-exchange-server.html#prioritise) — Same-day triage of Exchange updates and KEV entries
- [Microsoft Entra ID](microsoft-entra-id.html#harden) — Phishing-resistant MFA for all users
- [Vulnerability scanning and pen testing](prioritise-vuln-scanning.html) — Scan coverage and risk-based ranking

::: sources
**Sources:** [CISA: Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [CISA: Stakeholder-Specific Vulnerability Categorization (SSVC)](https://www.cisa.gov/stakeholder-specific-vulnerability-categorization-ssvc) · [FIRST: Using EPSS](https://www.first.org/epss/using-epss) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/publication/essential-eight-maturity-model) · [ASD: Information security manual, Guidelines for system management (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [ASD: Information security manual, Guidelines for security assurance (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-security-assurance) · [ASD: Information security manual, Guidelines for cyber security documentation (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-cyber-security-documentation) · [ASD: Mitigation strategies for edge devices: practitioner guidance](https://www.cyber.gov.au/publication/mitigation-strategies-for-edge-devices-practitioner-guidance) · [ASD: Vulnerabilities are moving quickly, so patch, protect, prevent](https://www.cyber.gov.au/alert/vulnerabilities-are-moving-quickly-so-patch-protect-prevent) · [CISA: BOD 23-02, Mitigating the Risk from Internet-Exposed Management Interfaces](https://www.cisa.gov/news-events/directives/binding-operational-directive-23-02) · [Cisco Security Advisories](https://sec.cloudapps.cisco.com/security/center/publicationListing.x) · [Microsoft Security Update Guide](https://msrc.microsoft.com/update-guide) · [Palo Alto Networks Security Advisories](https://security.paloaltonetworks.com/)
:::
