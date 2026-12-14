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
- **Check that licences cover every Defender capability you rely on.** Automatic attack disruption and threat analytics need Defender for Endpoint Plan 2. **Billing** > **Licenses** in the Microsoft 365 admin center.
- **Track Defender changes in the Microsoft 365 Message center.** Defaults change outside your release control, e.g. unified RBAC is the default for new Defender for Office 365 Plan 2 organisations from July 2026.
- **Review threat analytics for exposed devices and outstanding mitigations (Defender for Endpoint P2).** Check fixes against [Current threats](current-threats-microsoft.html#cybersecurity).
- **Pilot preview features on a small scope first.** Previews can change or be withdrawn; don't depend on one.
- **Keep every Defender agent and sensor you own on automatic, staged updates.** Defender Antivirus update channels ([Defender for Endpoint checklist](microsoft-defender-endpoint.html)); Defender for Identity **Delayed update** ([Defender for Identity checklist](microsoft-defender-identity.html)). See [Patch and config automation](patch-automation.html).
- **Pre-approve an emergency change for Defender security fixes.** Two weeks; 48 hours at ML3 when critical or exploited. (E8: patch applications)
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
- **Review initiative and score drops; set and record a review interval (Exposure Management).** **Exposure management** > **Exposure insights** > **Events**: initiative and metric score drops; Secure Score **Metrics & trends** > **Regression trend**. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Re-review recommended actions marked risk accepted, third party or alternate mitigation; set and record a review interval.** Secure Score **Recommended actions**, filter by status.
:::

## Validate

::: checklist
- **Review Microsoft Secure Score monthly (Microsoft Defender portal).** Assign owners to recommended actions. Mark an action as third party or alternate mitigation only when true.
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
:::
