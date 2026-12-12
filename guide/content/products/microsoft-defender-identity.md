---
title: Microsoft Defender for Identity
vendor: microsoft
practice: security
order: 26
---

Sensors on identity servers detect attacks on on-premises Active Directory (Kerberoasting, DCSync, golden tickets) and let automatic attack disruption disable compromised accounts. A domain controller without a sensor is a blind spot. AD hardening: [Active Directory checklist](microsoft-active-directory.html).

## Patch

::: checklist
- **Move domain controllers on Windows Server 2019 or later to sensor v3.x.** Activated through Defender for Endpoint onboarding (eligible servers can also onboard without it). Needs the September 2026 or later cumulative update (sensor 3.0.10 or later).
- **Keep v2.x sensors on supported versions.** Act on **Sensor outdated (v2)** health issues at once; an outdated sensor stops communicating with the cloud service.
- **Replace domain controllers on Windows Server 2012 R2 or 2016.** Sensors keep reporting, but OS-dependent features may not work. Windows Server 2016 extended support ends 12 January 2027.
- **Run `Test-MdiReadiness.ps1` before every deployment or upgrade.** Checks your environment against the prerequisites. Also on **Identities** > **Tools** (preview).
:::

## Admin access

::: checklist
- **Keep the action account as the domain controller's local system account.** Microsoft's recommended default and the only option on v3.x: **Automatically use the sensor's local system account**.
- **v2.x gMSA action account: separate and scoped.** Don't reuse it as the Directory Service Account or on servers that aren't domain controllers. Only reset password and read/write `pwdLastSet` and `userAccountControl` on users (optionally group `members`).
- **Read-only gMSA as the Directory Service Account for v2.x sensors.** Remove the workspace Directory Service Account once every sensor runs v3.x (local system account).
- **Limit who can change identity settings (unified RBAC, scoped access).** Changing sensors, action accounts or exclusions can blind detection. (E8: restrict administrative privileges)
:::

## Hardening

::: checklist
- **Install a sensor on every domain controller, including read-only domain controllers.**
- **Install sensors on AD FS, AD CS and Entra Connect servers.** AD FS federation servers (not Web Application Proxy), online AD CS servers with the Certification Authority role, active and staging Entra Connect servers.
- **Turn on Automatic Windows auditing configuration (v3.x).** **Settings** > **Identities** > **Advanced features**. Otherwise configure by hand: advanced audit policy, NTLM auditing (event 8004), object auditing, AD FS and AD CS auditing.
- **Grant v2.x sensors access to the Entra Connect (ADSync) database when it's on an external SQL Server.** Also grant execute on its stored procedures; without them the sensor can't read the Entra Connect configuration and raises a health issue.
- **Size sensor hosts correctly.** Power plan **High Performance**; fully reserved memory for virtual domain controllers (no dynamic memory); disable Large Send Offload on VMware.
:::

## Monitoring

::: checklist
- **Clear every open health issue.** **Settings** > **Identities** > **Health issues**. Prioritise **Sensor stopped communicating**, **Sensor service failed to start** and any "auditing is not enabled" issue.
- **Suppress health issues only for planned maintenance.** Suppression lasts seven days. Reopen when the server returns so the issue closes automatically.
- **Test detections against the techniques in ASD's Active Directory guidance.** E.g. Kerberoasting and password spraying; confirm each technique you test raises an alert.
- **Stream identity alerts and events to Microsoft Sentinel.** Defender XDR connector: `IdentityDirectoryEvents`, `IdentityLogonEvents`, `IdentityQueryEvents`. (E8: privileged user account and security group management events are centrally logged)
:::

::: sources
**Sources:** [Deploy the Microsoft Defender for Identity sensor v3.x](https://learn.microsoft.com/en-us/defender-for-identity/deploy/deploy-sensor-v3) · [Microsoft Defender for Identity sensor v2.x prerequisites](https://learn.microsoft.com/en-us/defender-for-identity/deploy/prerequisites-sensor-version-2) · [Manage action accounts in Microsoft Defender for Identity](https://learn.microsoft.com/en-us/defender-for-identity/deploy/manage-action-accounts) · [Identity security health issues in Microsoft Defender](https://learn.microsoft.com/en-us/defender-for-identity/health-alerts) · [ASD Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/publication/detecting-and-mitigating-active-directory-compromises)
:::
