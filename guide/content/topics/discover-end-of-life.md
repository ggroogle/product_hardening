---
title: End-of-life hardware and software review
pillar: discover
order: 2
practices:
vendors:
service: End-of-life hardware and software review
---

Check every product version against vendor support dates, replace what is unsupported, and contain what can't go yet, with a dated plan for each.

## Own it

::: checklist
- **Hold support end dates in the software register.** Versions and patch histories of applications, drivers, operating systems and firmware (ISM-1493, ISM-1643); add the vendor support end date for each version.
- **Make each system owner accountable for replacing what they run.** Each system has a designated system owner (ISM-1071). The CISO reports the aggregate risk of legacy IT to the business (ASD).
- **Plan replacement at procurement, not at end of life.** ASD: replacement costs more when it wasn't planned early in the procurement lifecycle.
:::

## Cadence and triggers

::: checklist
- **Review the whole estate against vendor support dates on a regular cycle.** ASD asks for a "realistic and regular cadence": set and record a target.
- **Run a review on every vendor end-of-life notice, and schedule replacement before the date.** Cisco usually announces end of sale six months ahead; Microsoft publishes end-of-support lists by year; Palo Alto keeps an End-of-Life Summary. ASD: replace edge devices before end of life.
- **Remove unsupported online services, office suites, browsers and extensions, email clients, PDF software and security products.** Required from Maturity Level One (ISM-1905, ISM-1704); every other unsupported application at Maturity Level Three (ISM-0304). (E8: patch applications)
- **Replace unsupported operating systems.** Required from Maturity Level One (ISM-1501). (E8: patch operating systems)
- **Replace unsupported network devices and networked IT equipment.** Internet-facing network devices (ISM-1753), internal network devices (ISM-1981) and other networked IT equipment (ISM-1982).
:::

## Do it

::: checklist
- **Find end-of-support software on endpoints and servers (Microsoft Defender Vulnerability Management software inventory).** `Endpoints > Vulnerability management > Inventories > Software` (or under `Exposure management`); filter on the end-of-support tag. Refreshed every three to four hours.
- **Check operating system versions where no agent reports them.** `winver` on Windows; `cat /etc/os-release` on Linux; compare with the vendor's supported list (ASD assessment process guide).
- **Find end-of-life Cisco hardware, software and modules (Catalyst Center EoX scan).** `Provision > Inventory`, `EoX Status` column; accept Consent to Connect first. Access points aren't scanned.
- **Export Microsoft lifecycle dates in bulk (Microsoft Lifecycle).** Search by product, or `Export Product Lifecycle Information`.
- **Match your versions against this site's end-of-life tables.** [Cisco](current-threats-cisco.html#networking) · Microsoft: [Cybersecurity](current-threats-microsoft.html#cybersecurity), [Hybrid cloud](current-threats-microsoft.html#hybrid-cloud), [Collaboration](current-threats-microsoft.html#collaboration), [End-user computing](current-threats-microsoft.html#end-user-computing) · [Palo Alto Networks](current-threats-paloalto.html#cybersecurity-eol).
- **Retire end-of-life edge devices first.** ASD: don't use them; if you have been running them, check them for indicators of compromise.
- **Replace, in phases where dependencies run deep.** ASD: replacement is the only long-term fix; a phased approach spreads cost and limits risk.
- **Contain what can't go yet (ISM-1809).** Segment it; take it off the internet; harden it; MFA at a jump server in front of it; central logging; power it on only when needed (ASD legacy IT guidance).
- **Use Extended Security Updates only as a dated bridge (Azure Arc).** Windows Server ESUs enrol through Azure Arc-enabled servers; the Azure portal shows ESU coverage and gaps. Dates: [Current threats](current-threats-microsoft.html#hybrid-cloud).
:::

## Prove it

::: checklist
- **Show no unsupported operating system or core application without a dated exception.** Each exception names an owner, the compensating controls (ISM-1809) and the replacement date.
- **Demonstrate it the way an assessor checks.** A vulnerability scanner identifies end-of-life versions; a demonstration of installed versions is compared with the vendor's supported list (ASD assessment process guide).
- **Report the legacy count and upcoming end-of-life dates at every review.** Trend by system owner; ASD wants aggregate legacy risk visible to management.
:::

## Product checklists

- [Windows Server](microsoft-windows-server.html#discover) — Server OS inventory and end-of-support tags
- [Windows 11](microsoft-windows-11.html#discover) — Windows version inventory and end-of-support tags
- [SQL Server](microsoft-sql-server.html#discover) — Instance inventory with version and update level
- [Exchange Server (on-premises)](microsoft-exchange-server.html#discover) — Exact build of every Exchange server
- [Catalyst switches](cisco-catalyst-standalone.html#discover) — Switch release inventory and EoX support dates
- [Cisco industrial switches](cisco-industrial-switches.html#discover) — IE2000, IE4000, IE4010 and IE5000 security support end dates
- [Catalyst Center](cisco-catalyst-center.html#discover) — EoX end-of-life tracking per device
- [Next-generation firewalls](paloalto-ngfw.html#discover) — Model and PAN-OS version inventory
- [Cortex XDR and Cortex XSIAM](paloalto-cortex-xdr.html#discover) — Agent versions grouped by release
- [Isolate or retire Server 2012](harden-legacy-server.html) — Compensating controls for what stays

::: sources
**Sources:** [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD: Essential Eight assessment process guide](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-assessment-process-guide) · [ISM: Guidelines for system management (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [ISM: Guidelines for cyber security roles (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-cyber-security-roles) · [ASD: Managing the risks of legacy IT: practitioner guidance](https://www.cyber.gov.au/publication/managing-the-risks-of-legacy-it-practitioner-guidance) · [ASD: Mitigation strategies for edge devices](https://www.cyber.gov.au/publication/mitigation-strategies-for-edge-devices-practitioner-guidance) · [Defender Vulnerability Management: software inventory](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-software-inventory) · [Microsoft Lifecycle Policy](https://learn.microsoft.com/en-us/lifecycle/) · [Prepare to deliver ESUs through Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/prepare-extended-security-updates) · [Cisco End-of-Life Policy](https://www.cisco.com/c/en/us/products/eos-eol-policy.html) · [Catalyst Center: manage your inventory](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/2-3-7/user_guide/b_cisco_catalyst_center_user_guide_237/b_cisco_dna_center_ug_2_3_7_chapter_011.html) · [Palo Alto Networks End-of-Life Summary](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary)
:::
