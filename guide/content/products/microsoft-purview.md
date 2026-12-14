---
title: Microsoft Purview
vendor: microsoft
practice: security
order: 28
---

Purview controls for security operations: the Microsoft 365 audit log, sensitivity labels and data loss prevention (DLP). Records management and eDiscovery aren't covered.

## Discover

::: checklist
- **Inventory DLP policies, sensitivity labels and label policies.** `Get-DlpCompliancePolicy`; `Get-Label`; `Get-LabelPolicy` (Security & Compliance PowerShell). See [Exchange, SharePoint and M365 review](discover-m365-review.html).
- **Find where labelled and sensitive data sits.** **Solutions** > **Data Lifecycle Management** > **Explorers** > **Content explorer**; roles **Content Explorer List viewer** and **Content Explorer Content viewer**.
:::

## Prioritise

::: checklist
- **Track the ASD Essential Eight assessment in Compliance Manager.** Template **Australia - ASD Essential 8 Maturity Level 2** (or Level 1 or 3, to match your target); E5-level licences include three premium templates. See [Essential Eight gap analysis](prioritise-e8-gap.html).
- **Find and fix oversharing before Copilot and agents use the data.** **Solutions** > **DSPM** > **Objectives**: work each objective's suggested prioritised actions. See [Copilot data access review](prioritise-copilot-access.html).
:::

## Patch

::: checklist
- **Confirm unified audit logging is on (Purview Audit (Standard)).** `Get-AdminAuditLogConfig | Format-List UnifiedAuditLogIngestionEnabled` (Exchange Online PowerShell). Not on by default in Business Basic, Standard or Premium tenants. SCuBA requires it.
- **Confirm mailbox auditing is on by default.** `Get-OrganizationConfig | Format-List AuditDisabled` returns `False`. Attack disruption relies on mailbox events such as `MailItemsAccessed` and `UpdateInboxRules`.
- **Keep the default mailbox audit actions.** Customising them stops new Microsoft-managed actions being added. Restore with `Set-Mailbox -Identity <mailbox> -DefaultAuditSet Admin,Delegate,Owner`.
- **Give every Purview retirement and required change an owner and a date.** **Health** > **Message center** (Microsoft 365 admin center). See [Patch and config automation](patch-automation.html).
:::

## Harden

### Admin access

::: checklist
- **Limit the Audit Logs role to the people who need it.** Holders can turn off auditing for the whole organisation. **Compliance Management** and **Organization Management** include it by default. (E8: restrict administrative privileges)
- **Remove mailbox audit bypass from every account.** A bypass stops all that user's mailbox actions being logged. Check with `Get-MailboxAuditBypassAssociation`; remove with `Set-MailboxAuditBypassAssociation -Identity <user> -AuditBypassEnabled $false`.
- **Manage DLP and insider risk permissions in Purview, not Defender.** Defender unified RBAC doesn't cover them, even when opened from the Defender portal.
:::

### Configuration

::: checklist
- **Keep audit logs searchable for at least 12 months (Purview Audit (Premium)).** Standard keeps 180 days. Premium keeps Entra ID, Exchange, SharePoint and OneDrive records for a year by default for users with E5-level licences. SCuBA: 3 months searchable, 12 months retrievable. (E8: event logging requirements)
- **Create audit retention policies for other high-value workloads (Purview Audit (Premium)).** Other services default to 180 days. 10-year add-on only for users who need it.
- **Copy audit logs to Sentinel for longer, protected retention.** The Office 365 connector's Exchange admin, SharePoint and Teams activity is free to ingest; keep it beyond Purview retention under separate Azure access control.
- **Turn on sensitivity labels for SharePoint and OneDrive files.** `Set-SPOTenant -EnableAIPIntegration $true`. Until then, DLP, search and eDiscovery can't process label-encrypted files.
- **Publish new labels to a test group first.** Wait at least an hour to verify in SharePoint and OneDrive, and a day before releasing widely.
- **Start every DLP policy in simulation mode.** Tune false positives, then enforce. Exchange, SharePoint and OneDrive DLP: Microsoft 365 E3. Teams and endpoint DLP: E5-level licences.
- **Compare DLP policy and label settings with your record; set and record a review interval.** `Get-DlpCompliancePolicy`; `Get-Label`; `Get-LabelPolicy`. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
:::

## Validate

::: checklist
- **Alert when someone turns auditing off.** `Search-UnifiedAuditLog` for `Set-AdminAuditLogConfig` operations, or alert in Sentinel.
- **Review DLP alerts in the Defender portal incident queue.** Since October 2026 a built-in alert tuning rule shows DLP signals as behaviours, not alerts: disable it in **Settings** > **Microsoft Defender XDR** > **Alert tuning**. Simulation-mode alerts stay in the simulation dashboard; check both while tuning.
- **Monitor sensitivity label removals and downgrades.** SharePoint and OneDrive log **Removed sensitivity label from file** and **Changed sensitivity label applied to file** once labels are on.
- **Test that you can retrieve last year's audit records.** Search for an old event before an incident needs it.
- **Test each DLP policy with sample data after every change.** Confirm the alert in the Defender portal incident queue. See [MDR and managed SOC](validate-mdr.html).
- **Confirm each Compliance Manager improvement action shows Passed after the fix.** Many are tested automatically from Secure Score and Purview signals; record evidence for manually tested ones. See [Vulnerability management as a service](validate-vmaas.html).
:::

::: sources
**Sources:** [Learn about auditing solutions in Microsoft Purview](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) · [Turn auditing on or off](https://learn.microsoft.com/en-us/purview/audit-log-enable-disable) · [Manage mailbox auditing](https://learn.microsoft.com/en-us/purview/audit-mailboxes) · [Enable sensitivity labels for files in SharePoint and OneDrive](https://learn.microsoft.com/en-us/purview/sensitivity-labels-sharepoint-onedrive-files) · [Learn about data loss prevention simulation mode](https://learn.microsoft.com/en-us/purview/dlp-simulation-mode-learn) · [Microsoft Purview service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description) · [CISA M365 Secure Configuration Security Suite Baseline](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/securitysuite.md)
· [Get-DlpCompliancePolicy](https://learn.microsoft.com/en-us/powershell/module/exchange/get-dlpcompliancepolicy) · [Get-Label](https://learn.microsoft.com/en-us/powershell/module/exchange/get-label) · [Get-LabelPolicy](https://learn.microsoft.com/en-us/powershell/module/exchange/get-labelpolicy) · [Content explorer](https://learn.microsoft.com/en-us/purview/data-classification-content-explorer) · [Compliance Manager regulations list](https://learn.microsoft.com/en-us/purview/compliance-manager-regulations-list) · [Build and manage assessments in Compliance Manager](https://learn.microsoft.com/en-us/purview/compliance-manager-assessments) · · [Data Security Posture Management](https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about) · [Compliance Manager improvement actions](https://learn.microsoft.com/en-us/purview/compliance-manager-improvement-actions) · [Microsoft 365 Message center](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/message-center)
:::
