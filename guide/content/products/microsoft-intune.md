---
title: Microsoft Intune
vendor: microsoft
practice: euc
order: 46
---


The Intune tenant and the policies it pushes to Windows devices. Intune admins can run scripts, deploy apps and wipe every enrolled device: protect Intune like a domain controller. Device settings: [Windows 11](microsoft-windows-11.html).

## Discover

::: checklist
- **Inventory every enrolled device with OS version and last check-in.** **Devices > All devices**; export. See [End-of-life hardware and software review](discover-end-of-life.html).
- **Find Windows devices Intune doesn't manage (Defender for Endpoint device inventory).** **Assets > Devices**, **Managed by** filter: **Unknown**, **MDE** or **ConfigMgr**. See [Attack surface and asset discovery](discover-attack-surface.html).
- **Inventory installed apps.** **Apps > Monitor > Discovered apps** (App inventory is its intended replacement).
:::

## Prioritise

::: checklist
- **Send vulnerability fixes to Intune admins as security tasks (Defender Vulnerability Management, Intune Plan 1).** Defender **Settings > Endpoints > General > Advanced features > Microsoft Intune connection** on; **Request remediation** on a recommendation; Intune **Endpoint security > Security tasks**. See [Vulnerability scanning and pen testing](prioritise-vuln-scanning.html).
- **Watch Intune service changes.** **Tenant administration > Tenant Status > Service health and message center**; give each change an owner. See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Windows Autopatch (Business Premium, E3/E5, A3/A5, F3 or Windows Enterprise E3/E5 VDA; Intune Plan 1 and Entra ID P1).** Autopatch groups roll out Windows quality, feature, driver and firmware updates, Microsoft 365 Apps, Edge and Teams in rings, and run Intune's feature, quality, driver and expedite policies; ML3 requires driver and firmware patching. Co-managed devices need the Windows Update policies and Device configuration workloads on Intune or Pilot Intune. See [Intune and ConfigMgr endpoint patching](patch-endpoints.html). (E8: patch operating systems, patch applications)
- **Patch exploited flaws in hours, not weeks.** Expedite the quality update (**Devices > Windows updates > Quality updates**, expedite policy), which overrides deferrals; ASD's Blueprint uses expedited updates for the 48-hour (ML3) timeframe, and hotpatch-eligible devices install it without a restart. Until then, isolate exposed devices (Defender for Endpoint **Isolate device**). Which to expedite: [Current threats](current-threats-microsoft.html#end-user-computing). ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Configure Windows update rings as ASD's Blueprint does.** General Availability Channel; allow Microsoft product updates; quality and feature deferrals 0 days; feature update uninstall period 10 days. (E8: patch operating systems)
- **Keep hotpatch on for eligible Windows 11 devices (Windows 11 Enterprise E3/E5, Microsoft 365 F3, Education A3/A5, Business Premium or Windows 365 Enterprise).** On by default through Windows Autopatch; don't opt out in the Windows quality update policy (`When available, apply without restarting the device ("Hotpatch")` = `Allow`). Needs 24H2+ with VBS running. Still restarts for the quarterly baseline (Jan, Apr, Jul, Oct).
- **Move security baseline profiles to the latest version.** Profiles on older versions go read-only when a new version ships. Current: Windows 26H2, Microsoft 365 Apps for Enterprise 2512, Edge 139. No preview baselines in production.
- **Set quality update deadlines inside the Essential Eight timeframes (Intune update rings).** `Deadline for quality updates` (0 to 30 days), `Grace period` (0 to 7 days). See [Intune and ConfigMgr endpoint patching](patch-endpoints.html). (E8: patch operating systems)
- **Pause or uninstall a bad update per ring.** Update ring **Pause** (up to 35 days); **Uninstall** rolls back the latest quality or feature update and pauses it.
- **Keep catalogue apps current (Enterprise App Management, Intune Suite or standalone add-on).** Auto-update for apps with a **Required** assignment; otherwise **Enterprise App Catalog apps with updates** with supersedence. (E8: patch applications)
:::

## Harden

### Admin access

::: checklist
- **Give admins built-in or custom Intune roles, not Global Administrator.** Nor Intune Administrator for day-to-day work. Help Desk Operator, Policy and Profile Manager, Endpoint Security Manager, or a custom role with only the permissions needed. (E8: restrict administrative privileges)
- **Scope every role assignment with scope groups and scope tags.** Only the groups an admin should manage; never `Add all users` or `Add all devices`. Scope tags limit which policies, apps and devices each admin sees.
- **Make Intune admin roles just-in-time (Privileged Identity Management, Entra ID P2 or Entra ID Governance).** PIM for the Intune Administrator role, or PIM for Groups with Intune RBAC assignments (group elevation can take up to 15 minutes). ML3 requires JIT. (E8: restrict administrative privileges)
- **Require a second admin to approve high-impact changes (Multi Admin Approval).** Access policies for apps, scripts, device wipe, retire and delete, compliance policies, configuration policies and RBAC. Approvers must be in a security group directly assigned to an Intune role. Create the RBAC policy last: it can lock you out of the RBAC changes Multi Admin Approval needs.
- **Require phishing-resistant MFA for every Intune admin (Microsoft Entra Conditional Access, Entra ID P1).** Admin sign-in policies: [Microsoft Entra ID](microsoft-entra-id.html). (E8: multi-factor authentication)
- **Replace standing local admin rights with Endpoint Privilege Management (Microsoft 365 E5 from July 2026, or Intune Suite).** Approved files run elevated through a virtual account, not as local admin. Prefer user-confirmed or support-approved rules to broad automatic rules. `Elevate as current user` only when an app fails otherwise. (E8: restrict administrative privileges)
:::

### Configuration

::: checklist
- **Mark devices with no compliance policy as not compliant.** `Mark devices with no compliance policy assigned as` = `Not compliant` (the default, `Compliant`, lets unassessed devices through Conditional Access). Keep `Compliance status validity period (days)` short (default 30).
- **Make compliance check boot integrity, encryption and Defender health.** Require `Require BitLocker`, `Require Secure Boot to be enabled on the device`, `Require code integrity`, `Firewall`, `Trusted Platform Module (TPM)`, `Antivirus`, `Microsoft Defender Antimalware`, `Real-time protection`. Block unpatched builds with `Valid operating system builds` or `Minimum OS version`. Exclude Cloud PCs from BitLocker (not supported).
- **Feed Defender for Endpoint device risk into compliance.** `Require the device to be at or under the machine risk score` = `Clear` or `Low`.
- **Require compliant devices for company data (Microsoft Entra Conditional Access, Entra ID P1).** Grant `Require device to be marked as compliant`. See [Microsoft Entra ID](microsoft-entra-id.html).
- **Enrol corporate devices through Windows Autopilot as standard users.** Deployment profile `User account type` = `Standard` (`Administrator` puts the enrolling user in local Administrators). (E8: restrict administrative privileges)
- **Block personally owned Windows devices from enrolling.** Device platform restriction. Autopilot, Group Policy, provisioning packages and device enrolment managers still work. Enrolment restrictions aren't a security boundary: rely on compliance and Conditional Access too.
- **Deploy the Intune security baselines and resolve conflicts.** Windows, Microsoft 365 Apps for Enterprise, Edge and Defender for Endpoint baselines. Check against configuration profiles: the same setting can have different defaults in different baselines.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Tenant Configuration Management monitors (Microsoft Entra ID P1: up to 30 monitors and 800 resources a day).** Compares Intune compliance policies, endpoint security policies (antivirus, ASR, EDR, App Control), role definitions and assignments, enrolment restrictions and Autopilot profiles with your JSON baseline every six hours; each drift lists the changed properties. **Microsoft Entra admin center > Tenant governance** or Microsoft Graph; grant the service principal read access first. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Fix security baseline errors and conflicts.** **Endpoint security > Security baselines** > profile > **Per setting status** (Success, Error, Conflict). See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Snapshot the Intune configuration after each approved change (Tenant Configuration Management).** Snapshots are deleted after 7 days: download and keep them as evidence and as the next monitor baseline. After an intended change, update the baseline so the drift clears.
:::

## Validate

::: checklist
- **Review the Intune audit logs for admin actions and approvals.** Includes Multi Admin Approval requests and approvals. Investigate unexpected script deployments, app assignments, wipes and role changes.
- **Quarterly: check who holds which Intune permissions.** Tenant administration > Roles > Monitor: `Admin permissions` and `Roles by permission`. (E8: restrict administrative privileges)
- **Watch the compliance dashboard and Autopatch update reports.** Investigate devices not compliant, not up to date, or not reported within the validity period.
- **Hide stale devices with device cleanup rules; clean up Entra ID separately.** `Remove devices that haven't checked in for this many days`: 30 to 270. Cleanup only hides Intune records.
- **Review Endpoint Privilege Management elevation reports.** Unmanaged elevations show who still uses their own admin rights; tighten rules and remove the remaining local admins.
- **Prove every device took this month's quality update.** Intune **Windows Update Distribution Report**; Autopatch **Quality update status report**: chase **Not up to Date**. See [Vulnerability management as a service](validate-vmaas.html).
- **Close the loop on security tasks.** **Endpoint security > Security tasks**: each task **Complete**, and the Defender recommendation no longer lists the devices.
- **Re-validate the security posture on a schedule (Tenant Configuration Management, Intune reports).** Drift count per monitor run, open drifts, baseline **Per setting status** and the compliance dashboard; set and record a target; track the trend.
:::

::: sources
**Sources:** [Role-based access control with Microsoft Intune](https://learn.microsoft.com/en-us/intune/fundamentals/role-based-access-control/overview) · [Use Multi Admin Approval in Intune](https://learn.microsoft.com/en-us/intune/fundamentals/role-based-access-control/multi-admin-approval) · [Device compliance policies in Microsoft Intune](https://learn.microsoft.com/en-us/intune/device-security/compliance/overview) · [Windows compliance settings in Microsoft Intune](https://learn.microsoft.com/en-us/intune/device-security/compliance/ref-windows-settings) · [Learn about Intune security baselines for Windows devices](https://learn.microsoft.com/en-us/intune/device-security/security-baselines/overview) · [Overview of enrollment restrictions](https://learn.microsoft.com/en-us/intune/device-enrollment/restrictions) · [Configure Windows Autopilot profiles](https://learn.microsoft.com/en-us/autopilot/profiles) · [What is Windows Autopatch?](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/overview/windows-autopatch-overview) · [Hotpatch updates](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-hotpatch-updates) · [Endpoint Privilege Management overview](https://learn.microsoft.com/en-us/intune/epm/overview) · [Automatically hide devices with cleanup rules](https://learn.microsoft.com/en-us/intune/governance/configure-cleanup-rules) · [Overview of security concepts in Windows 365](https://learn.microsoft.com/en-us/windows-365/enterprise/security) · [Device updates (ASD's Blueprint for Secure Cloud)](https://blueprint.asd.gov.au/design/platform/client/device-updates/) · [Device enrolment (ASD's Blueprint for Secure Cloud)](https://blueprint.asd.gov.au/design/platform/client/device-enrolment/)
· [Device inventory (Defender for Endpoint)](https://learn.microsoft.com/en-us/defender-endpoint/machines-view-overview) · [Discovered apps in Intune](https://learn.microsoft.com/en-us/intune/app-management/discovered-apps) · [Remediate vulnerabilities with Defender Vulnerability Management](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-remediation) · [Use Intune to remediate vulnerabilities found by Defender for Endpoint](https://learn.microsoft.com/en-us/intune/device-security/microsoft-defender/remediate-vulnerabilities) · [Tenant status in Intune](https://learn.microsoft.com/en-us/intune/governance/tenant-status) · [Windows update ring settings in Intune](https://learn.microsoft.com/en-us/intune/device-updates/windows/ref-update-ring-settings) · [Manage Windows update rings in Intune](https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-update-rings) · [Enterprise App Management](https://learn.microsoft.com/en-us/intune/app-management/deployment/enterprise-app-management) · [Monitor security baselines in Intune](https://learn.microsoft.com/en-us/intune/device-security/security-baselines/monitor-baselines) · [Monitor Windows quality updates in Intune](https://learn.microsoft.com/en-us/intune/device-updates/windows/monitor-quality-updates) · [Windows Autopatch quality and feature update reports](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/monitor/windows-autopatch-windows-quality-and-feature-update-reports-overview)
· [Windows Autopatch prerequisites](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/prepare/windows-autopatch-prerequisites) · [Manage Windows quality updates (Intune)](https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-quality-updates) · [Take response actions on a device (Defender for Endpoint)](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts) · [Guidelines for system management (ISM December 2026, ASD)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management)
· [Overview of the Tenant Configuration Management APIs](https://learn.microsoft.com/en-us/graph/unified-tenant-configuration-management-concept-overview) · [Configuration management in Tenant Governance](https://learn.microsoft.com/en-us/entra/id-governance/tenant-governance/configuration-management) · [Licensing for Microsoft Entra Tenant Governance](https://learn.microsoft.com/en-us/entra/id-governance/tenant-governance/licensing) · [Intune resources for Tenant Configuration Management](https://learn.microsoft.com/en-us/graph/utcm-intune-resources)
:::
