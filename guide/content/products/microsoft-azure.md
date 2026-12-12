---
title: Azure subscriptions
vendor: microsoft
practice: hybrid-cloud
order: 13
---


Management group and subscription structure, Azure admin access, and shared services: networking, Key Vault, Azure Backup and logging. Entra ID and Conditional Access: [Identity](microsoft-entra-id.html).

## Governance and patch

::: checklist
- **Organise subscriptions under an Azure landing zone management group hierarchy.** Intermediate root with Platform (Identity, Management, Connectivity, Security), Landing zones (Corp, Online), Sandboxes and Decommissioned. Three or four levels.
- **Stop new subscriptions landing under the tenant root.** Set a default management group (e.g. Sandboxes); turn on Azure RBAC authorisation for management group operations (by default any user can create management groups).
- **Enforce guardrails with Azure Policy at management group scope.** Assign where all subscriptions below need the same settings; keep root assignments to a minimum.
- **Turn on Defender for Cloud everywhere; work the recommendations (Foundational CSPM, free).** Microsoft cloud security benchmark is assigned by default and drives secure score.
- **Track ISM alignment (Defender CSPM or another paid Defender plan).** Assign `Australian Government ISM Protected`; add `APRA CPS 234 2019` if APRA-regulated. No Essential Eight standard: map those controls yourself.
- **Patch Azure VMs on a schedule (Azure Update Manager).** Free for Azure VMs. Maintenance schedules; same Essential Eight timeframes as on premises. Azure Edition images also support Hotpatch. (E8: patch operating systems)
:::

## Admin access

::: checklist
- **Confirm mandatory MFA is enforced for Azure management.** Azure portal, Entra and Intune admin centres and, from 1 Oct 2025, create, update and delete through Azure CLI, PowerShell, IaC tools and REST API. Phase 2 could be postponed only until 1 Jul 2026. Check the banners at `aka.ms/managemfaforazure` and `aka.ms/postponePhase2MFA`.
- **Require phishing-resistant MFA for Azure admins (Microsoft Entra Conditional Access, Entra ID P1).** Mandatory MFA accepts any method; ML2 needs phishing-resistant MFA for privileged users. Break-glass accounts: passkey (FIDO2) or certificate-based authentication. (E8: multi-factor authentication)
- **Make Azure roles eligible, not permanent (Microsoft Entra PIM, Entra ID P2 or Entra ID Governance).** MFA and approval to activate Owner, Contributor and User Access Administrator. Platform teams get management group access only through PIM. (E8: restrict administrative privileges)
- **Keep to three or fewer subscription Owners.** Assign roles to groups, not users, at the narrowest scope. Job-function roles over privileged administrator roles; no wildcards in custom roles.
- **Move automation off user accounts to managed identities or service principals.** Mandatory MFA doesn't apply to workload identities but breaks user accounts used as service accounts. Azure CLI 2.76+ and Azure PowerShell 14.3+.
:::

## Hardening

::: checklist
- **Never expose RDP or SSH to the internet (Azure Bastion).** No public IP on VMs; sessions over TLS on 443. Premium adds session recording and private-only deployment. The free Developer SKU is for dev/test only.
- **Open management ports only on request (just-in-time VM access, Defender for Servers Plan 2).** Deny rules in NSGs and Azure Firewall; opens the port to the requester's IP for a set time. Not supported on firewalls managed by Azure Firewall Manager.
- **Reach PaaS through private endpoints; turn off public network access on each resource.** A private endpoint alone doesn't block public access. Private DNS must resolve names to the private address.
- **Lock down Key Vault (Azure RBAC, purge protection).** Azure RBAC permission model, not legacy access policies (no PIM support). Purge protection on (irreversible: `az keyvault update --name <vault> --enable-purge-protection true`), public network access disabled, managed identities, one vault per app and environment.
- **Make backups immutable and protect critical operations (Azure Backup).** Soft delete always on in public regions: 14 days default, up to 180. Vault immutability `Enabled and locked` (irreversible). Multi-user authorisation with a Resource Guard owned by someone else. (E8: regular backups)
- **Put Delete locks on critical shared resources.** Removing a `CanNotDelete` lock needs lock permissions (e.g. Owner, User Access Administrator): keep those roles in PIM. Locks cover management operations, not data. Don't lock the resource group Azure Backup creates for restore points; backups fail.
- **Test restores, including cross-subscription restore away from production.** (E8: regular backups)
:::

## Monitoring

::: checklist
- **Send every subscription's Activity log to a central Log Analytics workspace.** Azure keeps it only 90 days. One diagnostic setting per subscription (management group settings miss some events). Ingestion is free; retention up to 12 years.
- **Turn on resource logs for key services.** Not collected by default (e.g. Key Vault access). Diagnostic settings for Key Vault, Azure Backup and other platform services.
- **Review Microsoft Entra sign-in logs for failed and non-MFA sign-ins.** The Activity log doesn't record requests rejected at authentication or authorisation.
- **Enable Defender for Cloud workload plans and act on alerts.** Defender for Servers, Defender for SQL Servers on Machines, Defender for Key Vault; alerts to [Microsoft Sentinel](add-ons-microsoft.html#sentinel).
- **Alert on role assignments, lock removals and policy changes.** (E8: restrict administrative privileges)
- **Check backup security levels.** A vault rates Excellent only with locked immutability or always-on soft delete, plus multi-user authorisation; fix any rated Fair or Poor.
- **Revalidate Azure role assignments yearly (Microsoft Entra access reviews, Entra ID P2 or Entra ID Governance).** Remove access unused for 45 days. (E8: restrict administrative privileges)
:::

::: sources
**Sources:** [Management groups - Cloud Adoption Framework](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/design-area/resource-org-management-groups) · [Plan for mandatory Microsoft Entra multifactor authentication (MFA)](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-mandatory-multifactor-authentication) · [Best practices for Azure RBAC](https://learn.microsoft.com/en-us/azure/role-based-access-control/best-practices) · [Regulatory compliance in Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-regulatory-compliance-standards) · [What is Azure Bastion?](https://learn.microsoft.com/en-us/azure/bastion/bastion-overview) · [Understand Just-in-time Virtual Machine Access](https://learn.microsoft.com/en-us/azure/defender-for-cloud/just-in-time-access-overview) · [Secure your Azure Key Vault](https://learn.microsoft.com/en-us/azure/key-vault/general/secure-key-vault) · [Concept of Immutable Vault for Azure Backup](https://learn.microsoft.com/en-us/azure/backup/backup-azure-immutable-vault-concept) · [Overview of security and cyber recovery in Azure Backup](https://learn.microsoft.com/en-us/azure/backup/security-overview) · [Lock your Azure resources to protect your infrastructure](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources) · [Activity Log in Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/activity-log)
:::
