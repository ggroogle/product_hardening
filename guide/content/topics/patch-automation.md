---
title: Patch and config automation
pillar: patch
order: 4
practices: hybrid-cloud, networking, euc
vendors:
service: Patch and config automation
---

Automate patch deployment, configuration backup and drift detection across servers, endpoints and network devices, then measure time to patch from one view.

## Own it

::: checklist
- **Name an owner for the patch tooling, the dashboards and the exception register.** ASD: defined responsibilities, known advisory sources and vendor release schedules let you act fast.
- **Run every exception with an owner, a reason, a compensating control and an expiry.** Azure Policy exemption: `Waiver` or `Mitigated`, `expiresOn` (not honoured after expiry). Defender Vulnerability Management exception: justification and duration required; can't be extended.
- **Keep patch schedules and baselines as code in source control.** Azure Update Manager `Microsoft.Maintenance/maintenanceConfigurations` (`maintenanceScope` `InGuestPatch`, `rebootSetting`) in Bicep; preview each change with `what-if`.
:::

## Cadence and triggers

::: checklist
- **Discover assets automatically at least fortnightly.** Feeds every scan and dashboard. (E8: patch applications; patch operating systems)
- **Scan for missing patches on the Essential Eight clock.** Daily for online services and internet-facing servers and network devices; weekly for office, browser, email, PDF and security software; fortnightly for the rest. (E8: patch applications; patch operating systems)
- **Review exceptions before expiry, and drift and backup reports on a fixed interval.** No source sets one: set and record a target.
:::

## Do it

::: checklist
- **Servers: assign schedules by policy, not by hand (Azure Update Manager).** Built-in policy `Schedule recurring updates using Azure Update Manager`; dynamic scope by tag; pre and post events for snapshots and checks. See [Server, IIS and .NET patching](patch-server-iis-net.html).
- **Endpoints: auto-approve security releases (Windows Autopatch quality update policy).** Monthly security updates auto-approve by default; set out-of-band security updates to automatic. Third-party apps: Enterprise App Catalog auto-update. See [Intune and ConfigMgr endpoint patching](patch-endpoints.html).
- **Network: push standard images from the controller.** Catalyst Center SWIM, Nexus Dashboard update groups, Meraki scheduled upgrades, Panorama software and content deployment. See [Network firmware and appliance updates](patch-network-firmware.html).
- **Schedule content updates on every firewall (Panorama).** `Panorama > Device Deployment > Dynamic Updates > Schedules`, `Download And Install`; deploy schedules through templates to delay installs.
- **Back up controller and device configs off-box on a schedule.** Panorama `Scheduled Config Export` (daily, SCP), set on each HA peer: it doesn't sync. Catalyst Center and Nexus Dashboard: encrypted remote backups. (E8: regular backups)
- **Detect and correct server drift.** Windows Server 2025 OSConfig security baselines auto-correct drift through a refresh task. Azure Machine Configuration `ApplyandAutoCorrect` (or `Audit`).
- **Detect network config drift.** Catalyst Center `Startup vs Running Configuration` compliance (runs within 2 minutes of an out-of-band change) and Config Drift view. Panorama `Config Audit` to compare versions.
:::

## Prove it

::: checklist
- **Publish one patch dashboard per asset class.** Azure Update Manager workbooks; Windows Autopatch `Quality update status`; Intune `Reports > Windows Updates`; Catalyst Center `Software Image` and `Critical Security (PSIRT)` compliance.
- **Measure time to patch: release date to installed date, per asset class.** Report the share inside the Essential Eight timeframe and every miss with an owner and a date.
- **Alert on failed runs.** Azure Update Manager alerts; Autopatch device alerts; Panorama install failures in the System log.
- **Report open, expiring and expired exceptions.** Defender Vulnerability Management remediation and exceptions; Azure Policy compliance. Interval: set and record a target.
:::

## Product checklists

- [Windows Server](microsoft-windows-server.html#patch) — Azure Update Manager and Hotpatch through Azure Arc
- [Azure subscriptions](microsoft-azure.html#patch) — Policy guardrails at management group scope
- [Microsoft Intune](microsoft-intune.html#patch) — ASD Blueprint update rings and expedite
- [Catalyst Center](cisco-catalyst-center.html#patch) — SWIM standard images and encrypted backups
- [Panorama and Strata Cloud Manager](paloalto-panorama.html#patch) — Daily config export off Panorama
- [Nexus Dashboard and ACI](cisco-nexus-dashboard.html#patch) — Cluster and APIC backups
- [Vulnerability scanning and pen testing](prioritise-vuln-scanning.html) — Scanner coverage feeding the dashboards

::: sources
**Sources:** [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD: Patching applications and operating systems](https://www.cyber.gov.au/publication/patching-applications-and-operating-systems) · [Azure Policy exemption structure](https://learn.microsoft.com/en-us/azure/governance/policy/concepts/exemption-structure) · [Defender Vulnerability Management: exceptions](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-exception-overview) · [Defender Vulnerability Management: remediation](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-remediation) · [Microsoft.Maintenance maintenanceConfigurations (Bicep)](https://learn.microsoft.com/en-us/azure/templates/microsoft.maintenance/maintenanceconfigurations) · [Bicep what-if](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/deploy-what-if) · [Schedule recurring updates in Azure Update Manager](https://learn.microsoft.com/en-us/azure/update-manager/scheduled-patching) · [Azure Update Manager overview](https://learn.microsoft.com/en-us/azure/update-manager/overview) · [Azure Update Manager workbooks](https://learn.microsoft.com/en-us/azure/update-manager/workbooks) · [Windows quality updates (Autopatch)](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-overview) · [Autopatch quality update status report](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/monitor/windows-autopatch-windows-quality-update-status-report) · [Monitor Windows feature updates in Intune](https://learn.microsoft.com/en-us/intune/device-updates/windows/monitor-feature-updates) · [Enterprise App Management](https://learn.microsoft.com/en-us/intune/app-management/deployment/enterprise-app-management) · [OSConfig overview](https://learn.microsoft.com/en-us/windows-server/security/osconfig/osconfig-overview) · [Azure Machine Configuration assignments](https://learn.microsoft.com/en-us/azure/governance/machine-configuration/concepts/assignments) · [Catalyst Center 3.3.x: Compliance audit](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/m-compliance-audit-for-network-devices.html) · [Catalyst Center 3.3.x: Manage software images](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_0100.html) · [Panorama: Schedule export of configuration files](https://docs.paloaltonetworks.com/panorama/administration/administer-panorama/manage-panorama-and-firewall-configuration-backups/schedule-export-of-configuration-files) · [Panorama: Perform a config audit](https://docs.paloaltonetworks.com/panorama/administration/administer-panorama/manage-panorama-and-firewall-configuration-backups/perform-a-config-audit) · [Panorama: Schedule a content update](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/deploy-updates-to-firewalls-log-collectors-and-wildfire-appliances-using-panorama/schedule-a-content-update-using-panorama) · [Panorama: Manage software and content updates](https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/manage-software-and-content-updates) · [Meraki: Managing firmware upgrades](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades) · [Nexus Dashboard 4.3.1: Managing your fabric software](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-your-fabric-software.html)
:::
