---
title: Microsoft Defender XDR portal and RBAC
vendor: microsoft
practice: security
order: 23
---

The Microsoft Defender portal (security.microsoft.com): RBAC and automation for Defender for Endpoint, Office 365, Identity and Cloud Apps, Microsoft Sentinel and Exposure Management. Apply before tuning the individual products.

## Discover

::: checklist
- **Keep device and identity inventories complete.** **Assets** > **Devices** (filter **Onboarding status**: *Can be onboarded*); **Assets** > **Identities**. See [Attack surface and asset discovery](discover-attack-surface.html).
- **Map how assets connect to critical assets (Exposure Management).** **Attack surface** > **Attack path** > **Graph** > **View in map**.
:::

## Prioritise

::: checklist
- **Set target scores on Exposure Management initiatives and track them (Exposure Management).** **Exposure management** > **Exposure insights** > **Initiatives**; set a custom target score. See [Essential Eight gap analysis](prioritise-e8-gap.html).
- **Fix attack-path choke points first (Exposure Management).** **Attack surface** > **Attack path** > **Choke points**. See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Microsoft Intune endpoint security policies for every Defender agent (security settings management covers servers and devices not enrolled in Intune; needs a Defender for Endpoint licence, not Defender for Servers alone), and Azure Update Manager through Azure Arc for domain controllers.** **Defender Update controls** set the platform and engine channels; Defender for Identity sensor v3.x arrives in the DC's Windows cumulative update and v2.x updates itself. Configuration Manager is the alternative. See [Intune and ConfigMgr endpoint patching](patch-endpoints.html).
- **Patch exploited flaws in hours, not weeks.** Microsoft patches the Defender services; for agents you own, a pre-approved emergency change pushes a fixed Defender platform through Configuration Manager (**As soon as possible** deadline) or WSUS ahead of the channel schedule, with `MpCmdRun.exe -RevertPlatform` as the tested rollback; within the hour, rely on automatic attack disruption, device isolation and ASR rules. E8: two weeks; 48 hours at ML3 when critical or exploited. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)). (E8: patch applications)
- **Check that licences cover every Defender capability you rely on.** Automatic attack disruption needs a qualifying subscription (e.g. Microsoft 365 E5, Defender for Endpoint Plan 2 or Defender for Office 365 Plan 2) and each Defender product deployed for its own actions; threat analytics needs a Defender licence other than Defender for Endpoint P1. **Billing** > **Licenses** in the Microsoft 365 admin center.
- **Track Defender changes in the Microsoft 365 Message center.** Defaults change outside your release control, e.g. unified RBAC is the default for new Defender for Office 365 Plan 2 organisations from July 2026.
- **Review threat analytics for exposed devices and outstanding mitigations (a Defender licence other than Defender for Endpoint P1).** Check fixes against [Current threats](current-threats-microsoft.html#cybersecurity).
- **Pilot preview features on a small scope first.** Previews can change or be withdrawn; don't depend on one.
- **Stage every Defender agent and sensor update.** Defender for Endpoint SDP channels ([Defender for Endpoint checklist](microsoft-defender-endpoint.html)); Defender for Identity v2.x **Delayed update** ([Defender for Identity checklist](microsoft-defender-identity.html)). See [Patch and config automation](patch-automation.html).
:::

## Harden

### Admin access

::: checklist
- **Activate unified RBAC for every workload (Microsoft Defender portal).** The old permission model applies until you do. Activate Microsoft Sentinel separately for each workspace. (E8: restrict administrative privileges)
- **Give analysts custom unified RBAC roles, not Microsoft Entra global roles.** Security Administrators keep their rights after activation: remove standing Entra roles from custom-role holders. Global Administrator for emergencies only.
- **Delegate role management with the Authorization permission.** A custom role with **Authorization** lets a named group manage Defender roles without an Entra global role.
- **Scope access with device groups (Defender for Endpoint) and scoped access (Defender for Identity).** Regional or outsourced teams see and act on their own assets only.
- **Remove excess Azure (ARM) roles on Sentinel workspaces.** Sentinel pages in the Defender portal still honour them. Unified RBAC doesn't support service principals; keep those on Azure RBAC.
- **Phishing-resistant MFA and just-in-time elevation for security admins.** See the [Entra ID checklist](microsoft-entra-id.html). (E8: multi-factor authentication)
:::

### Configuration

::: checklist
- **Set every device group to Full - remediate threats automatically (Defender for Endpoint P2).** **System** > **Settings** > **Endpoints** > **Device groups**. Microsoft recommends Full; **Semi** still lets attack disruption act without approval.
- **Meet every automatic attack disruption prerequisite (Defender for Endpoint P2).** Device discovery on **Standard discovery**; Defender for Identity acts through the domain controller's local system account; Microsoft 365 connected to Defender for Cloud Apps with every option selected.
- **Set No automated response only on a small number of devices.** It removes attack disruption containment from that device group.
- **Check that automation can't undo containment.** Scripts that re-enable disabled accounts reverse attack disruption's user containment.
- **Tune noisy alerts with narrow alert tuning rules, not by disabling detections.** Review the built-in tuning rules too.
- **Set Entra ID Protection alert levels deliberately.** **Settings** > **Microsoft Defender XDR** > **Alert service settings**; default **High-risk detections only**. Use **High + Medium** or **All detections** if your team can handle the volume.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Microsoft Security Exposure Management (Microsoft 365 E5, Defender suite or another qualifying licence).** Initiatives score Secure Score and Defender for Cloud recommendations by security area; **Exposure management** > **Exposure insights** > **Events** logs every initiative and metric score drop. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Review initiative and score drops; set and record a review interval (Exposure Management).** **Exposure management** > **Exposure insights** > **Events**: initiative and metric score drops; Secure Score **Metrics & trends** > **Regression trend**. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Re-review recommended actions marked risk accepted, third party or alternate mitigation; set and record a review interval.** Secure Score **Recommended actions**, filter by status.
- **Set a target score for each initiative you rely on (Exposure Management).** Initiative page > **Set target score**; needs **Exposure Management (manage)** and access to all device groups.
:::

## Validate

::: checklist
- **Re-validate the security posture on a schedule (Microsoft Secure Score; Exposure Management).** Re-review Secure Score and each initiative score against its target; set and record a target; track the trend in **Metrics & trends** and the initiative **History**. Assign owners to recommended actions. Mark an action as third party or alternate mitigation only when true.
- **Grant Secure Score access with unified RBAC.** **Exposure Management (read)** and **Exposure Management (manage)**; no Entra admin role needed.
- **Approve or reject pending actions in the Action center daily.** Automated investigation never remediates email automatically; every email action waits for approval.
- **Classify every resolved alert.** True positive, informational (expected activity) or false positive.
- **Tag critical assets (Exposure Management).** Critical devices and identities are tagged automatically; add your own crown-jewel assets.
- **Keep Defender data beyond 30 days in Microsoft Sentinel.** Advanced hunting keeps 30 days by default (90 days for supported data with Integrated Security Operations Center on Defender Suite, Microsoft 365 E5 or E7). Retention: [Sentinel checklist](microsoft-sentinel.html). (E8: event logging requirements)
- **Confirm fixes register.** Secure Score action status **Completed** (allow 24 to 48 hours); exposure score recalculates daily. See [Vulnerability management as a service](validate-vmaas.html).
- **Test detection and response end to end.** Run the detection test on a test device; confirm the alert appears within about 10 minutes and reaches the on-call team. See [MDR and managed SOC](validate-mdr.html).
:::

::: sources
**Sources:** [Microsoft Defender unified role-based access control (RBAC)](https://learn.microsoft.com/en-us/defender-xdr/manage-rbac) · [Configure automated investigation and response capabilities in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/m365d-configure-auto-investigation-response) · [Configure automatic attack disruption in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/configure-attack-disruption) · [Microsoft Secure Score](https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score) · [Investigate alerts in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/investigate-alerts) · [Microsoft Defender XDR prerequisites](https://learn.microsoft.com/en-us/defender-xdr/prerequisites)
· [Device inventory](https://learn.microsoft.com/en-us/defender-endpoint/machines-view-overview) · [Identity inventory](https://learn.microsoft.com/en-us/defender-for-identity/identity-inventory) · [Exposure Management attack paths](https://learn.microsoft.com/en-us/security-exposure-management/work-attack-paths-overview) · [Exposure Management security initiatives](https://learn.microsoft.com/en-us/security-exposure-management/initiatives) · [Exposure Management prerequisites](https://learn.microsoft.com/en-us/security-exposure-management/prerequisites) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Manage the gradual rollout of Defender updates](https://learn.microsoft.com/en-us/defender-endpoint/manage-gradual-rollout) · [Manage and update Defender for Identity sensors](https://learn.microsoft.com/en-us/defender-for-identity/sensor-settings) · [Secure Score history, metrics and trends](https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score-history-metrics-trends) · [Secure Score recommended actions](https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score-improvement-actions) · [Exposure score](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-exposure-score) · [Run a detection test](https://learn.microsoft.com/en-us/defender-endpoint/run-detection-test)
· [ASD: ISM Guidelines for system management (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Defender for Endpoint security settings management](https://learn.microsoft.com/en-us/intune/device-security/microsoft-defender/security-settings-management) · [Microsoft Defender Antivirus security intelligence and product updates](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-updates) · [Threat analytics in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/threat-analytics) · [Take response actions on a device](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts) · [Manually deploy software updates (Configuration Manager)](https://learn.microsoft.com/en-us/intune/configmgr/sum/deploy-use/manually-deploy-software-updates) · [Azure Update Manager overview](https://learn.microsoft.com/en-us/azure/update-manager/overview) · [Deploy the Defender for Identity sensor v3.x](https://learn.microsoft.com/en-us/defender-for-identity/deploy/deploy-sensor-v3)
:::
