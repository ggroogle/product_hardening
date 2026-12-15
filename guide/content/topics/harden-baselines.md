---
title: Microsoft, Cisco and Palo Alto hardening baselines
pillar: harden
order: 3
practices: security
vendors:
service: Microsoft, Cisco and Palo Alto hardening baselines
---

Pick one hardening baseline per platform, apply it at build, measure drift continuously, and give every exception an owner and an expiry date.

## Own it

::: checklist
- **Deploy a drift and posture platform for every platform family.** Windows: Intune security baselines and compliance policies. Servers: Azure Machine Configuration through Azure Policy (Azure and Arc-enabled; `Audit` or `ApplyandAutoCorrect`). Microsoft 365 and identity: Microsoft Secure Score, ScubaGear (no cost), Defender for Identity posture assessments (in Secure Score). Azure: Defender for Cloud secure score and regulatory compliance. Cisco: Catalyst Center compliance, Meraki configuration templates and change log, Nexus Dashboard Configuration Compliance (NX-OS fabrics), Intersight server profile drift, Policy Analyzer and Optimizer (Security Cloud Control, for Firewall Management Center). Palo Alto Networks: Strata Cloud Manager Best Practices and Compliance Center (AIOps for NGFW now ships as Strata Cloud Manager), Panorama Config Audit. System owners monitor security continuously (ISM-1526).
- **Name a baseline owner per platform.** Windows, Microsoft 365 and Entra, Azure, Cisco, Palo Alto. Approved configurations are developed, implemented and maintained (ISM-1914, ISM-1916).
- **Keep one register of baselines and exceptions.** E8: document and approve every exception, minimise its scope, add compensating controls and review it regularly.
:::

## Cadence and triggers

::: checklist
- **Apply the baseline at build, before production.** Change, disable or remove default accounts and credentials during initial setup (ISM-0383, ISM-1260).
- **Check drift continuously, not by annual audit.** Defender Vulnerability Management baselines assess in real time; Catalyst Center flags startup and running config mismatches within 2 minutes of an out-of-band change; Intersight checks server endpoints every 30 minutes; Defender for Cloud recalculates secure score controls every 8 hours; Nexus Dashboard Configuration Compliance and Policy Analyzer and Optimizer run every 24 hours by default; Strata Cloud Manager reports best practices daily, and Compliance Center reads Panorama config on each commit.
- **Re-baseline after each major platform version and each new vendor or ASD baseline, after testing.** ASD and vendor hardening guidance applies (ISM-1409, ISM-1246). Intune: when a new baseline version ships, profiles on older versions become read-only. Defender for Cloud tags new recommendations `New` for 30 days.
- **Review the baseline at least annually; gateways at least every six months.** SOEs reviewed and updated at least annually (ISM-1588); application control rulesets validated at least annually (ISM-1582); gateway configuration tested at least every six months and after changes (ISM-1037).
- **Have baselines and drift reports assessed independently; set and record the interval.** Security control assessments by your own assessors or IRAP assessors (ISM-1636), independent of the system; report each system's security status to its authorising officer at least annually (ISM-1587).
- **Re-approve exceptions before they expire.** Defender Vulnerability Management exceptions can't be extended: create a new one with a fresh justification.
:::

## Do it

::: checklist
- **Apply Microsoft security baselines to Windows 11 and Windows Server (Intune, Security Compliance Toolkit, OSConfig).** Intune: Windows 10 and later (latest 26H2), Defender for Endpoint, Microsoft 365 Apps, Edge and Windows 365 baselines. Windows Server 2025: OSConfig baseline with drift control.
- **Check Microsoft 365 and Entra ID against CISA SCuBA baselines (ScubaGear).** No cost. Covers Entra ID, Exchange Online, SharePoint and OneDrive, Power BI, Power Platform, Teams and the security suite.
- **Design Microsoft 365 to ASD's Blueprint for Secure Cloud.** Configuration guides for Entra ID, Intune, Defender, Purview, Exchange Online, SharePoint and Teams, developed against the ISM.
- **Assess Azure against the Australian Government ISM PROTECTED standard (Defender for Cloud regulatory compliance).** Alongside the default Microsoft cloud security benchmark.
- **Cross-check against CIS Benchmarks.** Windows Server 2003 to 2025, Microsoft 365, Azure, Intune, Cisco IOS XE, ASA, Firepower Threat Defense and PAN-OS. Windows 11: Intune CIS audit baseline (preview, Intune Advanced Analytics).
- **Harden Cisco platforms to Cisco's hardening guides.** IOS XE Software Hardening Guide, NX-OS Hardening Guide, Secure Firewall Threat Defense and Management Center Hardening Guides (10.0).
- **Score Palo Alto Networks configurations against best practices (Strata Cloud Manager Best Practice Assessment).** Inline checks and Best Practice Scores; daily Best Practices dashboard mapped to CIS Critical Security Controls. Covers NGFW, Prisma Access and Prisma SD-WAN. Needs a licence with Strata Cloud Manager access (e.g. Strata Cloud Manager Essentials or Pro, Prisma Access; AIOps for NGFW Premium reached end of sale on 8 May 2025 and moved to Strata Cloud Manager Pro).
- **Where guidance conflicts, apply the most restrictive.** ASD and vendor hardening guidance, most restrictive taking precedence (ISM-1409, ISM-1246).
- **Resolve overlaps between baselines before you assign them (Intune).** The Windows and Defender for Endpoint baselines can set the same setting differently; check per-setting status for conflicts.
- **Record every deviation as an exception.** Owner, justification, compensating control and expiry. Defender Vulnerability Management baseline and recommendation exceptions carry a justification and duration.
:::

## Prove it

::: checklist
- **Report the share of assets compliant with each baseline, per platform.** Target 100%, or a recorded exception. Intune baseline status; Defender Vulnerability Management baselines assessment (CIS or STIG; Defender Vulnerability Management add-on or Standalone); Defender for Cloud regulatory compliance; ScubaGear report; Catalyst Center compliance; Nexus Dashboard In-Sync switches; Strata Cloud Manager Best Practices and Compliance Center (Strata Cloud Manager Pro).
- **Close every drift event inside a target you set and record.** A drift event: Catalyst Center non-compliant device, Nexus Dashboard Out-of-Sync switch, Intersight profile `Inconsistent`, Azure Machine Configuration non-compliant machine, Meraki change log entry outside an approved change. Report events opened, closed and overdue.
- **Show score trends, and explain every regression.** Microsoft Secure Score `Metrics & trends` (Regression trend); Defender for Cloud `Secure Score Over Time` workbook; Strata Cloud Manager Compliance Trend; ScubaGear `Invoke-SCuBADiff` between two runs. Reporting interval: set and record a target.
- **Keep the evidence from each review.** Defender for Cloud audit reports; Strata Cloud Manager Best Practices reports (PDF, schedulable); ScubaGear reports.
- **Show zero expired or ownerless exceptions.** Every exception in the register names its owner, compensating control and expiry date.
:::

## Product checklists

### Cisco

- [Catalyst switches](cisco-catalyst-standalone.html#harden) — IOS XE management plane and access ports
- [Cisco industrial switches](cisco-industrial-switches.html#harden) — Industrial protocols, OT management access, zones and conduits
- [Catalyst Center](cisco-catalyst-center.html#harden) — Controller admin access and stored device credentials
- [Dashboard (Meraki & Catalyst)](cisco-meraki.html#harden) — Dashboard SSO, admin roles, API keys, configuration templates
- [Meraki wireless](cisco-meraki-wireless.html#harden) — WPA3-Enterprise, guest isolation, Air Marshal
- [Meraki switches](cisco-meraki-switches.html#harden) — 802.1X ports, DHCP snooping, ARP inspection, STP guards
- [Meraki MX security and SD-WAN](cisco-meraki-mx.html#harden) — Intrusion prevention, inbound deny, client VPN with MFA
- [Standalone Nexus switches](cisco-nexus-standalone.html#harden) — NX-OS management VRF, TACACS+ and services
- [Nexus Dashboard and ACI](cisco-nexus-dashboard.html#harden) — Fabric sign-in, security domains and roles
- [UCS servers, UCS Manager and Intersight](cisco-ucs.html#harden) — CIMC defaults, management network, unused services
- [Firewalls (Secure Firewall, ASA and Management Center)](cisco-firewall.html#harden) — Management interfaces, admin auth and rulebase
- [Remote access VPN](cisco-remote-access-vpn.html#harden) — MFA, certificates and default connection profiles
- [Email gateway](cisco-email-gateway.html#harden) — Management separation, admin SSO, relay limits, SPF/DKIM/DMARC
- [Web appliance](cisco-web-appliance.html#harden) — Management interface, admin auth, proxy authentication, decryption
- [Unified Communications Manager](cisco-unified-cm.html#harden) — Admin SSO, named accounts, encryption, toll-fraud controls
- [Webex Calling](cisco-webex-calling.html#harden) — SSO, SCIM, narrow admin roles, toll-fraud controls
- [Webex Calling Dedicated Instance](cisco-dedicated-instance.html#harden) — Admin SSO, narrow roles, toll-fraud controls
- [Webex Contact Center](cisco-contact-center.html#harden) — Agent SSO, limited admins, flow and recording controls
- [Cisco video devices (RoomOS)](cisco-video-devices.html#harden) — Device passphrases, local accounts, web interface
- [Calling edge: Expressway, CUBE and Local Gateway](cisco-calling-edge.html#harden) — Named admins, management networks, firewall ports

### Microsoft

- [Windows Server](microsoft-windows-server.html#harden) — Security baseline, LAPS, SMB and admin access
- [Hyper-V](microsoft-hyper-v.html#harden) — Host isolation, Server Core, security baseline, guest VBS
- [SQL Server](microsoft-sql-server.html#harden) — Authentication, `sa` login and service accounts
- [Azure subscriptions](microsoft-azure.html#harden) — Admin MFA, PIM and subscription owners
- [On-premises Active Directory Domain Services](microsoft-active-directory.html#harden) — Tiering and privileged groups
- [Active Directory Certificate Services](microsoft-ad-cs.html#harden) — CA as Tier 0 and template risks
- [Active Directory Federation Services](microsoft-ad-fs.html#harden) — Tier 0 servers and service account
- [Microsoft Entra Connect and Cloud Sync](microsoft-entra-connect.html#harden) — Tier 0 sync server, no privileged sync
- [Microsoft Entra ID](microsoft-entra-id.html#harden) — Admin MFA, roles, PIM and emergency access
- [Microsoft Defender XDR portal and RBAC](microsoft-defender-xdr.html#harden) — Unified RBAC and scoped analyst roles
- [Microsoft Defender for Endpoint](microsoft-defender-endpoint.html#harden) — Tamper protection, ASR rules, device groups and RBAC
- [Microsoft Defender for Office 365 and Exchange Online Protection](microsoft-defender-office.html#harden) — Preset policies and quarantine permissions
- [Microsoft Defender for Identity](microsoft-defender-identity.html#harden) — Sensor accounts and settings access
- [Microsoft Sentinel](microsoft-sentinel.html#harden) — Workspace roles, retention and table access
- [Microsoft Purview](microsoft-purview.html#harden) — Audit roles and log retention
- [Exchange Server (on-premises)](microsoft-exchange-server.html#harden) — Admin access, RBAC and authentication
- [Exchange Online](microsoft-exchange-online.html#harden) — Legacy protocols and authentication
- [SharePoint Server (on-premises)](microsoft-sharepoint-server.html#harden) — Service accounts, farm admins and AMSI
- [SharePoint Online and OneDrive](microsoft-sharepoint-online.html#harden) — Admin roles and external sharing
- [Microsoft Teams](microsoft-teams.html#harden) — Admin roles and app permissions
- [Windows 11](microsoft-windows-11.html#harden) — Local admin removal, Credential Guard, baselines, application control
- [Microsoft Intune](microsoft-intune.html#harden) — Scoped roles, multi-admin approval, compliance, security baselines
- [Azure Virtual Desktop and Windows 365](microsoft-virtual-desktops.html#harden) — Connection MFA and session host exposure

### Palo Alto Networks

- [Prisma Access](paloalto-prisma-access.html#harden) — Admin SSO, roles and scope management
- [Prisma SD-WAN](paloalto-prisma-sdwan.html#harden) — Admin SSO and ION device access
- [Next-generation firewalls (PAN-OS on PA-Series and VM-Series)](paloalto-ngfw.html#harden) — Management interface, App-ID rules, Zone Protection
- [Panorama and Strata Cloud Manager](paloalto-panorama.html#harden) — Management network, admin roles, access domains
- [GlobalProtect](paloalto-globalprotect.html#harden) — Connection MFA and device certificates
- [Cortex XDR and Cortex XSIAM](paloalto-cortex-xdr.html#harden) — Console SSO and least-privilege roles
- [Cortex Cloud (formerly Prisma Cloud)](paloalto-cortex-cloud.html#harden) — SSO, roles and console IP restrictions

::: sources
**Sources:** [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ISM: Guidelines for system hardening](https://www.cyber.gov.au/ism/latest/guidelines-for-system-hardening) · [ISM: Guidelines for gateways](https://www.cyber.gov.au/ism/latest/guidelines-for-gateways) · [Learn about Intune security baselines for Windows devices](https://learn.microsoft.com/en-us/intune/device-security/security-baselines/overview) · [Microsoft Security Compliance Toolkit](https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/security-compliance-toolkit-10) · [OSConfig overview for Windows Server](https://learn.microsoft.com/en-us/windows-server/security/osconfig/osconfig-overview) · [Defender Vulnerability Management: security baselines assessment](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-security-baselines) · [Defender Vulnerability Management: exceptions](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-exception) · [Regulatory compliance in Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-regulatory-compliance-standards) · [CISA Secure Cloud Business Applications (SCuBA)](https://www.cisa.gov/resources-tools/services/secure-cloud-business-applications-scuba-project) · [ASD's Blueprint for Secure Cloud](https://blueprint.asd.gov.au/) · [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) · [IOS XE Software Hardening Guide](https://sec.cloudapps.cisco.com/security/center/resources/IOS_XE_hardening) · [Cisco NX-OS Software Hardening Guide](https://sec.cloudapps.cisco.com/security/center/resources/securing_nx_os.html) · [Cisco Secure Firewall Threat Defense Hardening Guide, Version 10.0](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/threat_defense/cisco-secure-firewall-threat-defense-hardening-guide-v10.html) · [Secure Firewall Management Center Hardening Guide 10.0](https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardening/management_center/cisco-secure-firewall-management-center-hardening-guide-v10.html) · [Catalyst Center: compliance audit for network devices](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-2-x/user-guide/cisco-catalyst-center-user-guide-3-2-x/m-compliance-audit-for-network-devices.html) · [How best practices are built in to Strata Cloud Manager](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/overview/built-in-best-practices) · [ISM: Guidelines for cyber security roles (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-cyber-security-roles) · [Device compliance policies in Microsoft Intune](https://learn.microsoft.com/en-us/intune/device-security/compliance/overview) · [What is Azure Machine Configuration?](https://learn.microsoft.com/en-us/azure/governance/machine-configuration/overview) · [Azure Machine Configuration assignments](https://learn.microsoft.com/en-us/azure/governance/machine-configuration/concepts/assignments) · [Track your Microsoft Secure Score history and meet goals](https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score-history-metrics-trends) · [Cloud Secure Score in Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/secure-score-security-controls) · [Defender for Identity: identity security posture assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-assessment) · [CISA ScubaGear](https://github.com/cisagov/ScubaGear) · [Meraki: Organization Change Log](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Change_Log) · [Meraki: Managing multiple networks with configuration templates](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Managing_Multiple_Networks_with_Configuration_Templates) · [Nexus Dashboard 4.3.1: Configuration Compliance](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/configuration-compliance.html) · [Intersight Managed Mode: Configuring server profiles](https://www.cisco.com/c/en/us/td/docs/unified_computing/Intersight/b_Intersight_Managed_Mode_Configuration_Guide/m_server_profiles.html) · [Security Cloud Control: About Policy Analyzer and Optimizer](https://docs.manage.security.cisco.com/c-about-policy-analyzer-and-optimizer.html) · [Strata Cloud Manager: Compliance Center](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/compliance-center) · [About AIOps for NGFW](https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/about) · [Panorama: Perform a config audit](https://docs.paloaltonetworks.com/panorama/administration/administer-panorama/manage-panorama-and-firewall-configuration-backups/perform-a-config-audit)
:::
