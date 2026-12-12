---
title: Microsoft Purview
vendor: microsoft
practice: security
order: 28
---

Purview controls for security operations: the Microsoft 365 audit log, sensitivity labels and data loss prevention (DLP). Records management and eDiscovery aren't covered.

## Patch

::: checklist
- **Confirm unified audit logging is on (Purview Audit (Standard)).** `Get-AdminAuditLogConfig | Format-List UnifiedAuditLogIngestionEnabled` (Exchange Online PowerShell). Not on by default in Business Basic, Standard or Premium tenants. SCuBA requires it.
- **Confirm mailbox auditing is on by default.** `Get-OrganizationConfig | Format-List AuditDisabled` returns `False`. Attack disruption relies on mailbox events such as `MailItemsAccessed` and `UpdateInboxRules`.
- **Keep the default mailbox audit actions.** Customising them stops new Microsoft-managed actions being added. Restore with `Set-Mailbox -Identity <mailbox> -DefaultAuditSet Admin,Delegate,Owner`.
:::

## Admin access

::: checklist
- **Limit the Audit Logs role to the people who need it.** Holders can turn off auditing for the whole organisation. **Compliance Management** and **Organization Management** include it by default. (E8: restrict administrative privileges)
- **Remove mailbox audit bypass from every account.** A bypass stops all that user's mailbox actions being logged. Check with `Get-MailboxAuditBypassAssociation`; remove with `Set-MailboxAuditBypassAssociation -Identity <user> -AuditBypassEnabled $false`.
- **Manage DLP and insider risk permissions in Purview, not Defender.** Defender unified RBAC doesn't cover them, even when opened from the Defender portal.
:::

## Hardening

::: checklist
- **Keep audit logs searchable for at least 12 months (Purview Audit (Premium)).** Standard keeps 180 days. Premium keeps Entra ID, Exchange, SharePoint and OneDrive records for a year by default for users with E5-level licences. SCuBA: 3 months searchable, 12 months retrievable. (E8: event logging requirements)
- **Create audit retention policies for other high-value workloads (Purview Audit (Premium)).** Other services default to 180 days. 10-year add-on only for users who need it.
- **Copy audit logs to Sentinel for longer, protected retention.** The Office 365 connector's Exchange admin, SharePoint and Teams activity is free to ingest; keep it beyond Purview retention under separate Azure access control.
- **Turn on sensitivity labels for SharePoint and OneDrive files.** `Set-SPOTenant -EnableAIPIntegration $true`. Until then, DLP, search and eDiscovery can't process label-encrypted files.
- **Publish new labels to a test group first.** Wait at least an hour to verify in SharePoint and OneDrive, and a day before releasing widely.
- **Start every DLP policy in simulation mode.** Tune false positives, then enforce. Exchange, SharePoint and OneDrive DLP: Microsoft 365 E3. Teams and endpoint DLP: E5-level licences.
:::

## Monitoring

::: checklist
- **Alert when someone turns auditing off.** `Search-UnifiedAuditLog` for `Set-AdminAuditLogConfig` operations, or alert in Sentinel.
- **Review DLP alerts in the Defender portal incident queue.** Since October 2026 a built-in alert tuning rule shows DLP signals as behaviours, not alerts: disable it in **Settings** > **Microsoft Defender XDR** > **Alert tuning**. Simulation-mode alerts stay in the simulation dashboard; check both while tuning.
- **Monitor sensitivity label removals and downgrades.** SharePoint and OneDrive log **Removed sensitivity label from file** and **Changed sensitivity label applied to file** once labels are on.
- **Test that you can retrieve last year's audit records.** Search for an old event before an incident needs it.
:::

::: sources
**Sources:** [Learn about auditing solutions in Microsoft Purview](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) · [Turn auditing on or off](https://learn.microsoft.com/en-us/purview/audit-log-enable-disable) · [Manage mailbox auditing](https://learn.microsoft.com/en-us/purview/audit-mailboxes) · [Enable sensitivity labels for files in SharePoint and OneDrive](https://learn.microsoft.com/en-us/purview/sensitivity-labels-sharepoint-onedrive-files) · [Learn about data loss prevention simulation mode](https://learn.microsoft.com/en-us/purview/dlp-simulation-mode-learn) · [Microsoft Purview service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description) · [CISA M365 Secure Configuration Security Suite Baseline](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/securitysuite.md)
:::
