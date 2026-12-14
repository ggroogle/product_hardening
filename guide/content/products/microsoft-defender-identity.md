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
- **Move domain controllers on Windows Server 2019 or later to sensor v3.x.** Activated through Defender for Endpoint onboarding (eligible servers can also onboard without it). Needs the September 2026 or later cumulative update (sensor 3.0.10 or later).
- **Keep v2.x sensors on supported versions.** Act on **Sensor outdated (v2)** health issues at once; an outdated sensor stops communicating with the cloud service.
- **Replace domain controllers on Windows Server 2012 R2 or 2016.** Sensors keep reporting, but OS-dependent features may not work. Windows Server 2016 extended support ends 12 January 2027.
- **Run `Test-MdiReadiness.ps1` before every deployment or upgrade.** Checks your environment against the prerequisites. Also on **Identities** > **Tools** (preview).
- **Stage v2.x sensor updates (Defender for Identity).** Leave a pilot set on automatic updates; set **Delayed update** (72 hours later) on the rest. See [Patch and config automation](patch-automation.html).
- **Update v3.x sensors with the domain controller's Windows updates.** Delivered as part of the cumulative update: same ring and emergency change as the DC.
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
- **Re-run `Test-MdiReadiness.ps1` after audit-policy or GPO changes.** See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
:::

## Validate

::: checklist
- **Clear every open health issue.** **Settings** > **Identities** > **Health issues**. Prioritise **Sensor stopped communicating**, **Sensor service failed to start** and any "auditing is not enabled" issue.
- **Suppress health issues only for planned maintenance.** Suppression lasts seven days. Reopen when the server returns so the issue closes automatically.
- **Test detections against the techniques in ASD's Active Directory guidance.** E.g. Kerberoasting and password spraying; confirm each technique you test raises an alert.
- **Stream identity alerts and events to Microsoft Sentinel.** Defender XDR connector: `IdentityDirectoryEvents`, `IdentityLogonEvents`, `IdentityQueryEvents`. (E8: privileged user account and security group management events are centrally logged)
- **Confirm each posture fix shows Completed.** Exposed entities clear within minutes; statuses and scores update every 24 hours. See [Vulnerability management as a service](validate-vmaas.html).
- **Confirm every sensor reports the current version after each update.** **Sensor management** **Version** column; no **Sensor outdated (v2)** or **Sensor outdated (v3)** health issue. See [MDR and managed SOC](validate-mdr.html).
:::

::: sources
**Sources:** [Deploy the Microsoft Defender for Identity sensor v3.x](https://learn.microsoft.com/en-us/defender-for-identity/deploy/deploy-sensor-v3) · [Microsoft Defender for Identity sensor v2.x prerequisites](https://learn.microsoft.com/en-us/defender-for-identity/deploy/prerequisites-sensor-version-2) · [Manage action accounts in Microsoft Defender for Identity](https://learn.microsoft.com/en-us/defender-for-identity/deploy/manage-action-accounts) · [Identity security health issues in Microsoft Defender](https://learn.microsoft.com/en-us/defender-for-identity/health-alerts) · [ASD Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/publication/detecting-and-mitigating-active-directory-compromises)
· [Manage and update Defender for Identity sensors](https://learn.microsoft.com/en-us/defender-for-identity/sensor-settings) · [Identity infrastructure security assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/identity-infrastructure) · [Identity inventory](https://learn.microsoft.com/en-us/defender-for-identity/identity-inventory) · [Identity security posture assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-assessment) · [Defender for Identity notifications](https://learn.microsoft.com/en-us/defender-for-identity/notifications) · [Defender for Identity entity tags](https://learn.microsoft.com/en-us/defender-for-identity/entity-tags)
:::
