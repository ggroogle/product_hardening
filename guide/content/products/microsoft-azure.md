---
title: Azure subscriptions
vendor: microsoft
practice: hybrid-cloud
order: 13
---


Management group and subscription structure, Azure admin access, and shared services: networking, Key Vault, Azure Backup and logging. Entra ID and Conditional Access: [Identity](microsoft-entra-id.html).

## Discover

::: checklist
- **Inventory every subscription and resource (Azure Resource Graph).** `resourcecontainers | where type =~ 'microsoft.resources/subscriptions'`; check each sits in the management group hierarchy. See [Azure and hybrid cloud posture review](discover-azure-posture.html).
- **List every public IP address.** `Resources | where type contains 'publicIPAddresses' and isnotempty(properties.ipAddress) | project name, properties.ipAddress`; each needs an owner and a reason.
- **Map internet exposure and attack paths (Defender CSPM).** Defender for Cloud **Cloud security explorer** and **Attack path analysis**.
:::

## Prioritise

::: checklist
- **Work recommendations by risk level (Defender CSPM).** Defender for Cloud **Recommendations** sorted by **Risk level** (Critical, High, Medium, Low); Foundational CSPM ranks by severity and secure score only. See [Vulnerability scanning and pen testing](prioritise-vuln-scanning.html).
- **Alert on Azure Service Health security advisories.** **Service Health > Security advisories**; **Create service health alert** with event type **Security advisories**. Impacted resources need Owner or Contributor to view. See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Azure Update Manager with maintenance configurations, enforced by Azure Policy (free for Azure VMs).** Assessment every 24 hours, schedules by dynamic scope, one-time installs, alerts and reports for every VM and Arc server; automatic VM guest patching and Hotpatch for supported images. Use one patching method per VM: overlapping tools cause failed updates. Same Essential Eight timeframes as on premises. See [Patch and config automation](patch-automation.html). (E8: patch operating systems)
- **Patch exploited flaws in hours, not weeks.** **Update Manager > Overview > One-time update > Install now** (maximum duration 235 minutes); Hotpatch on Windows Server Azure Edition images installs security updates without a restart. Until the fix lands, apply the advisory's documented workaround, restrict network access to the VM or isolate it (Defender for Endpoint **Isolate device**). ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Organise subscriptions under an Azure landing zone management group hierarchy.** Intermediate root with Platform (Identity, Management, Connectivity, Security), Landing zones (Corp, Online), Sandboxes and Decommissioned. Three or four levels.
- **Stop new subscriptions landing under the tenant root.** Set a default management group (e.g. Sandboxes); turn on Azure RBAC authorisation for management group operations (by default any user can create management groups).
- **Enforce guardrails with Azure Policy at management group scope.** Assign where all subscriptions below need the same settings; keep root assignments to a minimum.
- **Turn on Defender for Cloud everywhere; work the recommendations (Foundational CSPM, free).** Microsoft cloud security benchmark is assigned by default and drives secure score.
- **Track ISM alignment (Defender CSPM or another paid Defender plan).** Assign `Australian Government ISM Protected`; add `APRA CPS 234 2019` if APRA-regulated. No Essential Eight standard: map those controls yourself.
- **Patch VMs in rings by tag (Azure Update Manager dynamic scopes).** One maintenance configuration per ring; **Patch orchestration** = **Customer Managed Schedules**. See [Patch and config automation](patch-automation.html).
- **Enforce update assessment on every VM and Arc server (Azure Policy).** `Configure periodic checking for missing system updates on azure virtual machines` and `Configure periodic checking for missing system updates on azure Arc-enabled servers`; assign Windows and Linux separately.
- **Move off retiring Azure services before their dates (Azure Advisor).** **Advisor > Workbooks > Gallery > Service Retirement**.
:::

## Harden

### Admin access

::: checklist
- **Confirm mandatory MFA is enforced for Azure management.** Azure portal, Entra and Intune admin centres and, from 1 Oct 2025, create, update and delete through Azure CLI, PowerShell, IaC tools and REST API. Phase 2 could be postponed only until 1 Jul 2026. Check the banners at `aka.ms/managemfaforazure` and `aka.ms/postponePhase2MFA`.
- **Require phishing-resistant MFA for Azure admins (Microsoft Entra Conditional Access, Entra ID P1).** Mandatory MFA accepts any method; ML2 needs phishing-resistant MFA for privileged users. Break-glass accounts: passkey (FIDO2) or certificate-based authentication. (E8: multi-factor authentication)
- **Make Azure roles eligible, not permanent (Microsoft Entra PIM, Entra ID P2 or Entra ID Governance).** MFA and approval to activate Owner, Contributor and User Access Administrator. Platform teams get management group access only through PIM. (E8: restrict administrative privileges)
- **Keep to three or fewer subscription Owners.** Assign roles to groups, not users, at the narrowest scope. Job-function roles over privileged administrator roles; no wildcards in custom roles.
- **Move automation off user accounts to managed identities or service principals.** Mandatory MFA doesn't apply to workload identities but breaks user accounts used as service accounts. Azure CLI 2.76+ and Azure PowerShell 14.3+.
:::

### Configuration

::: checklist
- **Never expose RDP or SSH to the internet (Azure Bastion).** No public IP on VMs; sessions over TLS on 443. Premium adds session recording and private-only deployment. The free Developer SKU is for dev/test only.
- **Open management ports only on request (just-in-time VM access, Defender for Servers Plan 2).** Deny rules in NSGs and Azure Firewall; opens the port to the requester's IP for a set time. Not supported on firewalls managed by Azure Firewall Manager.
- **Reach PaaS through private endpoints; turn off public network access on each resource.** A private endpoint alone doesn't block public access. Private DNS must resolve names to the private address.
- **Lock down Key Vault (Azure RBAC, purge protection).** Azure RBAC permission model, not legacy access policies (no PIM support). Purge protection on (irreversible: `az keyvault update --name <vault> --enable-purge-protection true`), public network access disabled, managed identities, one vault per app and environment.
- **Make backups immutable and protect critical operations (Azure Backup).** Soft delete always on in public regions: 14 days default, up to 180. Vault immutability `Enabled and locked` (irreversible). Multi-user authorisation with a Resource Guard owned by someone else. (E8: regular backups)
- **Put Delete locks on critical shared resources.** Removing a `CanNotDelete` lock needs lock permissions (e.g. Owner, User Access Administrator): keep those roles in PIM. Locks cover management operations, not data. Don't lock the resource group Azure Backup creates for restore points; backups fail.
- **Test restores, including cross-subscription restore away from production.** (E8: regular backups)
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Defender for Cloud at management group scope (Foundational CSPM, free; Defender CSPM adds risk-based prioritisation).** Continually assesses every subscription against the Microsoft cloud security benchmark (assigned by default); secure score recalculates each control every eight hours; with a qualifying paid Defender plan, **Regulatory compliance** shows pass and fail per control. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Remediate Azure Policy non-compliance.** **Policy > Compliance**; **Create Remediation Task** for `deployIfNotExists` and `modify` policies; set and record a target for the rest. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Track the ISM in the compliance dashboard (Defender for Cloud regulatory compliance; any Defender plan except Defender for Servers Plan 1 or Defender for APIs Plan 1).** **Regulatory compliance > Manage compliance policies** > scope > **Security policies**: turn on **Australian Government ISM Protected** (and **APRA CPS 234 2019** if APRA-regulated) at the highest scope.
- **Give every recommendation an owner and a due date (Defender for Cloud governance rules, Defender CSPM).** **Environment settings > Governance rules**: by severity or risk level; owner from a resource tag or email; due in 7, 14, 30 or 90 days; weekly email to owners, overdue tasks to their managers; **Governance report**.
- **Make every exception expire (Defender for Cloud and Azure Policy exemptions).** **Mitigated** or **Risk accepted** with an expiration date (`expiresOn`); record requester and approver; revisit exemptions regularly and delete expired ones.
:::

## Validate

::: checklist
- **Send every subscription's Activity log to a central Log Analytics workspace.** Azure keeps it only 90 days. One diagnostic setting per subscription (management group settings miss some events). Ingestion is free; retention up to 12 years.
- **Turn on resource logs for key services.** Not collected by default (e.g. Key Vault access). Diagnostic settings for Key Vault, Azure Backup and other platform services.
- **Review Microsoft Entra sign-in logs for failed and non-MFA sign-ins.** The Activity log doesn't record requests rejected at authentication or authorisation.
- **Enable Defender for Cloud workload plans and act on alerts.** Defender for Servers, Defender for SQL Servers on Machines, Defender for Key Vault; alerts to [Microsoft Sentinel](add-ons-microsoft.html#sentinel).
- **Alert on role assignments, lock removals and policy changes.** (E8: restrict administrative privileges)
- **Check backup security levels.** A vault rates Excellent only with locked immutability or always-on soft delete, plus multi-user authorisation; fix any rated Fair or Poor.
- **Revalidate Azure role assignments yearly (Microsoft Entra access reviews, Entra ID P2 or Entra ID Governance).** Remove access unused for 45 days. (E8: restrict administrative privileges)
- **Prove patch compliance across every subscription (Azure Resource Graph).** `patchinstallationresources` (30 days): no `Failed` runs; `patchassessmentresources`: no Critical or Security updates left after the window. See [Vulnerability management as a service](validate-vmaas.html).
- **Re-validate the security posture on a schedule (Defender for Cloud).** Secure score per subscription and management group (**Secure Score Over Time** workbook), regulatory compliance for the Microsoft cloud security benchmark and the ISM (compliance over time workbook; download the audit report as evidence), overdue governance tasks; set and record a target; track the trend.
:::

::: sources
**Sources:** [Management groups - Cloud Adoption Framework](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/design-area/resource-org-management-groups) · [Plan for mandatory Microsoft Entra multifactor authentication (MFA)](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-mandatory-multifactor-authentication) · [Best practices for Azure RBAC](https://learn.microsoft.com/en-us/azure/role-based-access-control/best-practices) · [Regulatory compliance in Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-regulatory-compliance-standards) · [What is Azure Bastion?](https://learn.microsoft.com/en-us/azure/bastion/bastion-overview) · [Understand Just-in-time Virtual Machine Access](https://learn.microsoft.com/en-us/azure/defender-for-cloud/just-in-time-access-overview) · [Secure your Azure Key Vault](https://learn.microsoft.com/en-us/azure/key-vault/general/secure-key-vault) · [Concept of Immutable Vault for Azure Backup](https://learn.microsoft.com/en-us/azure/backup/backup-azure-immutable-vault-concept) · [Overview of security and cyber recovery in Azure Backup](https://learn.microsoft.com/en-us/azure/backup/security-overview) · [Lock your Azure resources to protect your infrastructure](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources) · [Activity Log in Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/activity-log)
· [Azure Resource Graph supported tables](https://learn.microsoft.com/en-us/azure/governance/resource-graph/reference/supported-tables-resources) · [Azure Resource Graph starter queries](https://learn.microsoft.com/en-us/azure/governance/resource-graph/samples/starter) · [Build queries with cloud security explorer](https://learn.microsoft.com/en-us/azure/defender-for-cloud/how-to-manage-cloud-security-explorer) · [Risk prioritization in Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/risk-prioritization) · [Security advisories in Azure Service Health](https://learn.microsoft.com/en-us/azure/service-health/security-advisories-elevated-access) · [Create Service Health alerts in the Azure portal](https://learn.microsoft.com/en-us/azure/service-health/alerts-activity-log-service-notifications-portal) · [Overview of dynamic scoping (Azure Update Manager)](https://learn.microsoft.com/en-us/azure/update-manager/dynamic-scope-overview) · [Enable periodic assessment at scale using Azure Policy](https://learn.microsoft.com/en-us/azure/update-manager/periodic-assessment-at-scale) · [Service Retirement workbook (Azure Advisor)](https://learn.microsoft.com/en-us/azure/advisor/advisor-workbook-service-retirement) · [Remediate non-compliant resources with Azure Policy](https://learn.microsoft.com/en-us/azure/governance/policy/how-to/remediate-resources) · [Query resources with Azure Resource Graph in Azure Update Manager](https://learn.microsoft.com/en-us/azure/update-manager/query-logs)
· [Azure Update Manager overview](https://learn.microsoft.com/en-us/azure/update-manager/overview) · [Azure Update Manager FAQ](https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq) · [Deploy updates now (Azure Update Manager)](https://learn.microsoft.com/en-us/azure/update-manager/deploy-updates) · [Hotpatch for Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/hotpatch) · [Automated Patching - SQL Server on Azure VMs](https://learn.microsoft.com/en-us/azure/azure-sql/virtual-machines/windows/automated-patching) · [Take response actions on a device (Defender for Endpoint)](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts) · [Guidelines for system management (ISM December 2026, ASD)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management)
· [Cloud secure score in Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/secure-score-security-controls) · [Assign regulatory compliance standards](https://learn.microsoft.com/en-us/azure/defender-for-cloud/assign-regulatory-compliance-standards) · [Drive remediation with governance rules](https://learn.microsoft.com/en-us/azure/defender-for-cloud/governance-rules) · [Exempt resources from recommendations](https://learn.microsoft.com/en-us/azure/defender-for-cloud/exempt-resource) · [Azure Policy exemption structure](https://learn.microsoft.com/en-us/azure/governance/policy/concepts/exemption-structure) · [Get policy compliance data](https://learn.microsoft.com/en-us/azure/governance/policy/how-to/get-compliance-data)
:::
