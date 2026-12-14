---
title: Microsoft Sentinel
vendor: microsoft
practice: security
order: 27
---

Microsoft's SIEM. It holds sensitive operational data and runs your detections: harden workspace access as carefully as its log sources.

::: warning
**Sentinel in the Azure portal ends 31 March 2027; after that it's Defender portal only.** Azure portal pages already redirect. No extra cost and logs stay in your Log Analytics workspace, but alert correlation, automation rules and some APIs change: test the move now.
:::

## Discover

::: checklist
- **Inventory every data connector and its health.** **Setup & configuration** > **Data & connectors** > **Overview** (preview): **Connectors that need attention**. See [Attack surface and asset discovery](discover-attack-surface.html).
- **Find servers that stopped sending logs.** `Heartbeat | summarize LastSeen = max(TimeGenerated) by Computer` (Azure Monitor Agent heartbeats need a data collection rule); compare with the Defender device inventory.
:::

## Prioritise

::: checklist
- **Check MITRE ATT&CK coverage against the techniques you face.** **Microsoft Sentinel** > **Threat management** > **MITRE ATT&CK** (preview); **Simulated rules** shows what available content would add. See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy the Azure Monitor Agent through Azure Policy with automatic extension upgrade on (Azure Arc for non-Azure servers), and update solutions from Content hub.** Content hub shows solutions with updates (**Updates** count); select them in list view and **Install/Update** in bulk; standalone content updates automatically, but rules you created from templates don't change, so review them. Only AMA versions released in the past year are supported. See [Patch and config automation](patch-automation.html).
- **Patch exploited flaws in hours, not weeks.** Microsoft patches the Sentinel service; for what you run, upgrade AMA by hand when a fix can't wait (automatic upgrade takes weeks to roll out), patch log-forwarder hosts with an Azure Update Manager one-time update, and install the updated Content hub solution the same day for new detections; within the hour, hunt for exploitation and contain through Defender XDR response actions. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Onboard every Sentinel workspace to the Defender portal before 31 March 2027.** Choose a primary workspace: only it receives Defender XDR alerts, and only its alerts are correlated with Defender data.
- **Rewrite automation rules that break or widen after onboarding.** Incident titles can change and incidents lose their description: use analytics rule names and tags instead. Rules that filtered on incident provider now also run on Defender XDR incidents.
- **Collect Windows events with the Windows Security Events via AMA connector.** Many built-in rules query its `SecurityEvent` table.
- **Finish the move off the Log Analytics agent (MMA).** Retired 31 August 2024; migrate to the Azure Monitor Agent with the **AMA migration tracker** workbook. See [Patch and config automation](patch-automation.html).
- **Deploy custom content from source control.** **Microsoft Sentinel** > **Content management** > **Repositories** (GitHub or Azure DevOps).
:::

## Harden

### Admin access

::: checklist
- **Assign Sentinel roles at the resource group, by job.** Analysts **Microsoft Sentinel Responder**, engineers **Microsoft Sentinel Contributor**, playbook runners **Microsoft Sentinel Playbook Operator**. Roles are cumulative. (E8: restrict administrative privileges)
- **Remove broad Azure Owner, Contributor and Log Analytics roles from the workspace.** They grant Sentinel data and settings outside the Sentinel roles, and the Defender portal still honours them.
- **Restrict who can change retention or delete tables.** Needs **Log Analytics Contributor**-level rights; justified need only (ASD). (E8: event logs are protected from unauthorised modification and deletion)
- **Limit sensitive tables with resource-context or table-level RBAC.** `IdentityInfo` loses table-level RBAC after the move to the Defender portal: check who can query it.
- **Lock down the playbook resource group.** Any automation rule can run any playbook in a resource group Sentinel's service account can reach.
:::

### Configuration

::: checklist
- **Connect the Microsoft Defender XDR connector and turn off Microsoft incident creation rules.** Avoids duplicate incidents. Onboarding to the Defender portal does both automatically.
- **Connect the free Microsoft sources first.** Azure Activity, Office 365 audit logs (SharePoint, Exchange admin and Teams activity), Defender and Entra ID Protection alerts. Entra ID sign-in and audit logs are paid but essential.
- **Collect the Common Windows security event set from domain controllers and key servers.** **Common** keeps a full user audit trail; **Minimal** drops events such as sign-outs. (E8: privileged access events are centrally logged)
- **Turn on analytics rules for every connected source.** Install each source's Content hub solution and enable its rules. In the Defender portal, Defender's correlation engine replaces Fusion.
- **Set retention long enough for late discoveries.** Analytics-tier retention is free up to 90 days; extend total retention in the data lake (up to 12 years). ASD: some incidents take up to 18 months to discover.
- **Keep detection data in the Analytics tier.** Moving a table to the Data Lake tier stops analytics rules, custom detections and hunting on it.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Microsoft Sentinel health and audit monitoring (`SentinelHealth` free; `SentinelAudit` billable).** Records each data connector, analytics rule and automation rule run and every analytics rule change; query with `_SentinelHealth()` and `_SentinelAudit()`; send health-drift notifications to the operations team. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Treat the repository as the baseline for analytics rules.** Review `SentinelAudit` for rule changes made outside it. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Alert on auto-disabled analytics rules.** `SentinelHealth` reason *The analytics rule is disabled and was not executed.*
- **Give every suppression automation rule an owner and an expiration date.** The rule disables itself after that date; the **Incidents** page suggests one when you create a suppression rule.
:::

## Validate

::: checklist
- **Alert when a data connector goes quiet.** Scheduled analytics rule on `SentinelHealth` or `Usage` per critical source; table insights only displays data.
- **Alert on analytics rule changes.** `SentinelAudit` shows who changed or disabled a rule, and when.
- **Turn on UEBA.** ASD recommends considering it to find attackers using built-in admin tools (living off the land).
- **Re-validate the security posture on a schedule (SOC optimization).** Re-review coverage and data value recommendations (recalculated every 24 hours): missing data, unused tables, detection gaps against threats you're exposed to; set and record a target; track the threat-based coverage level (High, Medium, Low).
- **Test each new or changed detection.** Simulate the technique in a test environment; confirm the incident. See [MDR and managed SOC](validate-mdr.html).
- **Confirm repaired connectors leave Connectors that need attention.** **Data & connectors** > **Overview**. See [Vulnerability management as a service](validate-vmaas.html).
:::

::: sources
**Sources:** [Microsoft Sentinel in the Microsoft Defender portal](https://learn.microsoft.com/en-us/azure/sentinel/microsoft-sentinel-defender-portal) · [Transition your Microsoft Sentinel environment to the Defender portal](https://learn.microsoft.com/en-us/azure/sentinel/move-to-defender) · [Roles and permissions in the Microsoft Sentinel platform](https://learn.microsoft.com/en-us/azure/sentinel/roles) · [Manage tables, tiers, and retention in Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/manage-table-tiers-retention) · [Auditing and health monitoring in Microsoft Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/health-audit) · [Plan costs and understand pricing and billing](https://learn.microsoft.com/en-us/azure/sentinel/billing) · [Windows security event sets that can be sent to Microsoft Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/windows-security-event-id-reference) · [ASD Best practices for event logging and threat detection](https://www.cyber.gov.au/publication/best-practices-for-event-logging-and-threat-detection)
· [Monitor data connector health](https://learn.microsoft.com/en-us/azure/sentinel/monitor-data-connector-health) · [Heartbeat table reference](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/heartbeat) · [Install and manage the Azure Monitor Agent](https://learn.microsoft.com/en-us/azure/azure-monitor/agents/azure-monitor-agent-manage) · [MITRE ATT&CK coverage in Microsoft Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/mitre-coverage) · [Migrate to the Azure Monitor Agent](https://learn.microsoft.com/en-us/azure/sentinel/ama-migrate) · [Manage custom content with repository connections](https://learn.microsoft.com/en-us/azure/sentinel/ci-cd) · [Monitor analytics rule health](https://learn.microsoft.com/en-us/azure/sentinel/monitor-analytics-rule-integrity)
· [ASD: ISM Guidelines for system management (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Discover and deploy content from Content hub](https://learn.microsoft.com/en-us/azure/sentinel/sentinel-solutions-deploy) · [Azure Update Manager overview](https://learn.microsoft.com/en-us/azure/update-manager/overview) · [Take response actions on a device](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts)
· [SOC optimization](https://learn.microsoft.com/en-us/azure/sentinel/soc-optimization/soc-optimization-access) · [Automation rules: expiration date](https://learn.microsoft.com/en-us/azure/sentinel/automate-incident-handling-with-automation-rules)
:::
