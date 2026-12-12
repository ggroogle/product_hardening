---
title: Microsoft Defender XDR portal and RBAC
vendor: microsoft
practice: security
order: 23
---

The Microsoft Defender portal (security.microsoft.com): RBAC and automation for Defender for Endpoint, Office 365, Identity and Cloud Apps, Microsoft Sentinel and Exposure Management. Apply before tuning the individual products.

## Patch

::: checklist
- **Check that licences cover every Defender capability you rely on.** Automatic attack disruption and threat analytics need Defender for Endpoint Plan 2. **Billing** > **Licenses** in the Microsoft 365 admin center.
- **Track Defender changes in the Microsoft 365 Message center.** Defaults change outside your release control, e.g. unified RBAC is the default for new Defender for Office 365 Plan 2 organisations from July 2026.
- **Review threat analytics for exposed devices and outstanding mitigations (Defender for Endpoint P2).** Check fixes against [Current threats](current-threats-microsoft.html#cybersecurity).
- **Pilot preview features on a small scope first.** Previews can change or be withdrawn; don't depend on one.
:::

## Admin access

::: checklist
- **Activate unified RBAC for every workload (Microsoft Defender portal).** The old permission model applies until you do. Activate Microsoft Sentinel separately for each workspace. (E8: restrict administrative privileges)
- **Give analysts custom unified RBAC roles, not Microsoft Entra global roles.** Security Administrators keep their rights after activation: remove standing Entra roles from custom-role holders. Global Administrator for emergencies only.
- **Delegate role management with the Authorization permission.** A custom role with **Authorization** lets a named group manage Defender roles without an Entra global role.
- **Scope access with device groups (Defender for Endpoint) and scoped access (Defender for Identity).** Regional or outsourced teams see and act on their own assets only.
- **Remove excess Azure (ARM) roles on Sentinel workspaces.** Sentinel pages in the Defender portal still honour them. Unified RBAC doesn't support service principals; keep those on Azure RBAC.
- **Phishing-resistant MFA and just-in-time elevation for security admins.** See the [Entra ID checklist](microsoft-entra-id.html). (E8: multi-factor authentication)
:::

## Hardening

::: checklist
- **Set every device group to Full - remediate threats automatically (Defender for Endpoint P2).** **System** > **Settings** > **Endpoints** > **Device groups**. Microsoft recommends Full; **Semi** still lets attack disruption act without approval.
- **Meet every automatic attack disruption prerequisite (Defender for Endpoint P2).** Device discovery on **Standard discovery**; Defender for Identity acts through the domain controller's local system account; Microsoft 365 connected to Defender for Cloud Apps with every option selected.
- **Set No automated response only on a small number of devices.** It removes attack disruption containment from that device group.
- **Check that automation can't undo containment.** Scripts that re-enable disabled accounts reverse attack disruption's user containment.
- **Tune noisy alerts with narrow alert tuning rules, not by disabling detections.** Review the built-in tuning rules too.
- **Set Entra ID Protection alert levels deliberately.** **Settings** > **Microsoft Defender XDR** > **Alert service settings**; default **High-risk detections only**. Use **High + Medium** or **All detections** if your team can handle the volume.
:::

## Monitoring

::: checklist
- **Review Microsoft Secure Score monthly (Microsoft Defender portal).** Assign owners to recommended actions. Mark an action as third party or alternate mitigation only when true.
- **Grant Secure Score access with unified RBAC.** **Exposure Management (read)** and **Exposure Management (manage)**; no Entra admin role needed.
- **Approve or reject pending actions in the Action center daily.** Automated investigation never remediates email automatically; every email action waits for approval.
- **Classify every resolved alert.** True positive, informational (expected activity) or false positive.
- **Tag critical assets (Exposure Management).** Critical devices and identities are tagged automatically; add your own crown-jewel assets.
- **Keep Defender data beyond 30 days in Microsoft Sentinel.** Advanced hunting keeps 30 days by default (90 days for supported data with Integrated Security Operations Center on Defender Suite, Microsoft 365 E5 or E7). Retention: [Sentinel checklist](microsoft-sentinel.html). (E8: event logging requirements)
:::

::: sources
**Sources:** [Microsoft Defender unified role-based access control (RBAC)](https://learn.microsoft.com/en-us/defender-xdr/manage-rbac) · [Configure automated investigation and response capabilities in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/m365d-configure-auto-investigation-response) · [Configure automatic attack disruption in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/configure-attack-disruption) · [Microsoft Secure Score](https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score) · [Investigate alerts in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/investigate-alerts) · [Microsoft Defender XDR prerequisites](https://learn.microsoft.com/en-us/defender-xdr/prerequisites)
:::
