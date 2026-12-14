---
title: Microsoft Defender for Identity
vendor: microsoft
practice: security
order: 26
---

Sensors on identity servers detect attacks on on-premises Active Directory (Kerberoasting, DCSync, golden tickets) and let automatic attack disruption disable compromised accounts. A domain controller without a sensor is a blind spot. AD hardening: [Active Directory checklist](microsoft-active-directory.html).

## Discover

::: checklist
- **List every sensor with its type, version and health (Defender for Identity).** **Settings** > **Identities** > **On-premises** > **Sensor management**: **Type**, **Version**, **Health status**, **Delayed update**; export. See [Attack surface and asset discovery](discover-attack-surface.html).
- **Find identity servers with no sensor.** Secure Score recommended actions **Unmonitored domain controllers**, **Unmonitored ADCS servers**, **Unmonitored ADFS servers**, **Unmonitored Microsoft Entra Connect servers**.
- **Tag sensitive accounts, groups and devices that aren't tagged automatically.** **Settings** > **Identities** > **Sensitive**; check the **Tags** column in **Assets** > **Identities**.
:::

## Prioritise

::: checklist
- **Work identity posture assessments by points and exposed entities (Defender for Identity).** Secure Score **Recommended actions**, category **Identity**: hybrid security, identity infrastructure, certificates, Group Policy, accounts. See [Essential Eight gap analysis](prioritise-e8-gap.html).
- **Send health issues to the on-call team.** **Settings** > **Identities** > **Health issues notifications** (v2.x sensors). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Azure Update Manager through Azure Arc for domain controllers (billed per Arc-enabled server; no extra charge with Software Assurance attestation, Windows Server pay-as-you-go or Defender for Servers Plan 2), because sensor v3.x is updated by the Windows cumulative update; leave v2.x sensors on automatic update.** Configuration Manager is the on-premises alternative. v3.x has no per-sensor delayed update: it follows the DC's rings. See [Server, IIS and .NET patching](patch-server-iis-net.html).
- **Patch exploited flaws in hours, not weeks.** v2.x sensors check for a new version every few minutes and update one at a time (delayed sensors 72 hours later); v3.x fixes ride the DC's pre-approved emergency change and an Azure Update Manager one-time update; act at once on **Sensor outdated (v2)** and **Sensor outdated (v3)** health issues; within the hour contain compromised identities with Defender for Identity response actions (disable the account, reset the password) and automatic attack disruption. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Move domain controllers on Windows Server 2019 or later to sensor v3.x.** Activated through Defender for Endpoint onboarding (eligible servers can also onboard without it). Needs the September 2026 or later cumulative update (sensor 3.0.10 or later).
- **Keep v2.x sensors on supported versions.** Act on **Sensor outdated (v2)** health issues at once; an outdated sensor stops communicating with the cloud service.
- **Replace domain controllers on Windows Server 2012 R2 or 2016.** Sensors keep reporting, but OS-dependent features may not work. Windows Server 2016 extended support ends 12 January 2027.
- **Run `Test-MdiReadiness.ps1` before every deployment or upgrade.** Checks your environment against the prerequisites. Also on **Identities** > **Tools** (preview).
- **Stage v2.x sensor updates (Defender for Identity).** Leave a pilot set on automatic updates; set **Delayed update** (72 hours later) on the rest. See [Patch and config automation](patch-automation.html).
:::

## Harden

### Admin access

::: checklist
- **Keep the action account as the domain controller's local system account.** Microsoft's recommended default and the only option on v3.x: **Automatically use the sensor's local system account**.
- **v2.x gMSA action account: separate and scoped.** Don't reuse it as the Directory Service Account or on servers that aren't domain controllers. Only reset password and read/write `pwdLastSet` and `userAccountControl` on users (optionally group `members`).
- **Read-only gMSA as the Directory Service Account for v2.x sensors.** Remove the workspace Directory Service Account once every sensor runs v3.x (local system account).
- **Limit who can change identity settings (unified RBAC, scoped access).** Changing sensors, action accounts or exclusions can blind detection. (E8: restrict administrative privileges)
:::

### Configuration

::: checklist
- **Install a sensor on every domain controller, including read-only domain controllers.**
- **Install sensors on AD FS, AD CS and Entra Connect servers.** AD FS federation servers (not Web Application Proxy), online AD CS servers with the Certification Authority role, active and staging Entra Connect servers.
- **Turn on Automatic Windows auditing configuration (v3.x).** **Settings** > **Identities** > **Advanced features**. Otherwise configure by hand: advanced audit policy, NTLM auditing (event 8004), object auditing, AD FS and AD CS auditing.
- **Grant v2.x sensors access to the Entra Connect (ADSync) database when it's on an external SQL Server.** Also grant execute on its stored procedures; without them the sensor can't read the Entra Connect configuration and raises a health issue.
- **Size sensor hosts correctly.** Power plan **High Performance**; fully reserved memory for virtual domain controllers (no dynamic memory); disable Large Send Offload on VMware.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Defender for Identity coverage assessments and health issue notifications (Defender for Identity).** Secure Score flags *Unmonitored domain controllers*, *Unmonitored ADCS servers*, *Unmonitored ADFS servers* and *Unmonitored Microsoft Entra Connect servers* (the last three need Defender for Endpoint to detect the role); **Settings** > **Identities** > **Health issues notifications** emails each new health issue (v2.x sensors only). See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Re-run `Test-MdiReadiness.ps1` after audit-policy or GPO changes.** See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Give every detection exclusion an owner and an expiry date.** **Settings** > **Identities** > **Excluded entities** (classic alerts) and Defender alert tuning rules (Defender-format alerts); remove each at expiry.
:::

## Validate

::: checklist
- **Clear every open health issue.** **Settings** > **Identities** > **Health issues**. Prioritise **Sensor stopped communicating**, **Sensor service failed to start** and any "auditing is not enabled" issue.
- **Suppress health issues only for planned maintenance.** Suppression lasts seven days. Reopen when the server returns so the issue closes automatically.
- **Test detections against the techniques in ASD's Active Directory guidance.** E.g. Kerberoasting and password spraying; confirm each technique you test raises an alert.
- **Stream identity alerts and events to Microsoft Sentinel.** Defender XDR connector: `IdentityDirectoryEvents`, `IdentityLogonEvents`, `IdentityQueryEvents`. (E8: privileged user account and security group management events are centrally logged)
- **Confirm each posture fix shows Completed.** Exposed entities clear within minutes; statuses and scores update every 24 hours. See [Vulnerability management as a service](validate-vmaas.html).
- **Confirm every sensor reports the current version after each update.** **Sensor management** **Version** column; no **Sensor outdated (v2)** or **Sensor outdated (v3)** health issue. See [MDR and managed SOC](validate-mdr.html).
- **Re-validate the security posture on a schedule (Defender for Identity).** Re-check the sensor coverage assessments, open health issues and identity assessments in Secure Score; set and record a target; track the trend.
:::

::: sources
**Sources:** [Deploy the Microsoft Defender for Identity sensor v3.x](https://learn.microsoft.com/en-us/defender-for-identity/deploy/deploy-sensor-v3) · [Microsoft Defender for Identity sensor v2.x prerequisites](https://learn.microsoft.com/en-us/defender-for-identity/deploy/prerequisites-sensor-version-2) · [Manage action accounts in Microsoft Defender for Identity](https://learn.microsoft.com/en-us/defender-for-identity/deploy/manage-action-accounts) · [Identity security health issues in Microsoft Defender](https://learn.microsoft.com/en-us/defender-for-identity/health-alerts) · [ASD Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/publication/detecting-and-mitigating-active-directory-compromises)
· [Manage and update Defender for Identity sensors](https://learn.microsoft.com/en-us/defender-for-identity/sensor-settings) · [Identity infrastructure security assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/identity-infrastructure) · [Identity inventory](https://learn.microsoft.com/en-us/defender-for-identity/identity-inventory) · [Identity security posture assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-assessment) · [Defender for Identity notifications](https://learn.microsoft.com/en-us/defender-for-identity/notifications) · [Defender for Identity entity tags](https://learn.microsoft.com/en-us/defender-for-identity/entity-tags)
· [ASD: ISM Guidelines for system management (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Azure Update Manager overview](https://learn.microsoft.com/en-us/azure/update-manager/overview) · [Azure Update Manager FAQ](https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq) · [Windows Server Management enabled by Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/windows-server-management-overview) · [Azure Arc security overview (Tier 0 assets)](https://learn.microsoft.com/en-us/azure/azure-arc/servers/security-overview) · [Introduction to software updates (Configuration Manager)](https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction) · [Configure automatic attack disruption](https://learn.microsoft.com/en-us/defender-xdr/configure-attack-disruption)
· [Defender for Identity security alerts](https://learn.microsoft.com/en-us/defender-for-identity/alerts-overview)
:::
