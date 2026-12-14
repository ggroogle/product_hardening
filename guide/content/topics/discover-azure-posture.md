---
title: Azure and hybrid cloud posture review
pillar: discover
order: 3
practices: hybrid-cloud
vendors: microsoft, paloalto
service: Azure and hybrid cloud posture review
---

Find every subscription, cloud account and hybrid server, then see what is misconfigured, internet-exposed or over-privileged, so the gaps go straight into Prioritise.

## Own it

::: checklist
- **Name an owner for every subscription, management group and cloud account.** Record them in the outsourced cloud service register (ISM-1637); each system has a designated owner (ISM-1071).
- **Put on-premises and other-cloud servers in the same view (Azure Arc-enabled servers).** Each machine gets an Azure resource ID; Foundational CSPM covers Arc machines in asset inventory, recommendations and secure score.
- **Connect AWS and GCP to one posture tool (Defender for Cloud connectors, or Cortex Cloud).** From 30 June 2026, over 200 more AWS and GCP recommendations count towards Defender for Cloud secure score. Cortex Cloud Posture Management covers CSPM, CIEM, DSPM and cloud attack surface management.
:::

## Cadence and triggers

::: checklist
- **Review posture on a fixed cycle.** Defender for Cloud recalculates secure score controls every eight hours; Azure Policy re-evaluates every 24 hours. No standard sets a review interval: set and record a target.
- **Check every new or moved subscription as it lands (Azure Policy).** Policy targeting subscriptions evaluates in about 30 minutes; force a scan with `az policy state trigger-scan` or `Start-AzPolicyComplianceScan`.
- **Act on every PIM alert for Azure roles.** "Roles are being assigned outside of Privileged Identity Management" is High severity. Privileged access is disabled after 12 months unless revalidated, and after 45 days unused. (E8: restrict administrative privileges)
- **Chase Arc servers that stop reporting.** `Azure Arc > Machines`: status goes to Disconnected 15–30 minutes after heartbeats stop, and can go to Expired after 45 days.
:::

## Do it

::: checklist
- **Inventory every resource across subscriptions (Azure Resource Graph).** Free; KQL across subscriptions and management groups; 14 days of resource change history.
- **Report secure score for every subscription in one query (Azure Resource Graph).** `SecurityResources | where type == 'microsoft.security/securescores'`; highest-value controls: Enable MFA (10), Secure management ports (8), Apply system updates (6), Remediate vulnerabilities (6).
- **Find what the internet can reach (Defender CSPM internet exposure analysis).** Cloud security explorer query for internet-exposed resources; attack paths from exposed IPs. Includes Defender EASM outside-in scanning with no separate EASM licence.
- **Prioritise by risk, not count (Cloud Secure Score, Defender portal).** `Exposure Management > Secure score`, Cloud initiative; weights internet exposure, data sensitivity and asset criticality.
- **Report policy compliance by assignment (Azure Policy).** `az policy state summarize` or `Get-AzPolicyStateSummary`; export with Azure Resource Graph.
- **Find privileged role sprawl (Microsoft Entra PIM alerts, Entra ID P2 or Entra ID Governance).** `ID Governance > Privileged Identity Management > Azure resources > Alerts`: Too many owners, Too many permanent owners, Roles assigned outside PIM.
- **Trace attack paths across on-premises and cloud (Microsoft Security Exposure Management).** Hybrid attack paths and choke points; Azure, AWS and GCP through Defender for Cloud.
- **Review multi-cloud exposure and entitlements (Cortex Cloud Posture Management).** Cloud attack surface management and CIEM for every account onboarded to Cortex Cloud.
:::

## Prove it

::: checklist
- **Trend secure score over time (Secure Score Over Time workbook).** Defender for Cloud workbooks; explain every drop.
- **Show every subscription and cloud account in scope.** Resource Graph subscription list matches Defender for Cloud environments and the register.
- **Close each review with no open PIM alerts and no unexplained internet exposure.** Anything left gets an owner and an expiry date.
:::

## Product checklists

- [Azure subscriptions](microsoft-azure.html#discover) — Subscriptions, public IP addresses and attack paths
- [Windows Server](microsoft-windows-server.html#discover) — Arc server inventory and servers not onboarded
- [Microsoft Entra ID](microsoft-entra-id.html#discover) — Privileged role holders and Conditional Access gaps
- [Microsoft Sentinel](microsoft-sentinel.html#discover) — Data connector health and servers not logging
- [Cortex Cloud](paloalto-cortex-cloud.html#discover) — Onboarded cloud accounts and asset owners
- [Attack surface and asset discovery](discover-attack-surface.html) — External exposure beyond the cloud
- [Rapid Exposure Assessment](prioritise-rapid-exposure.html) — Act on what the review finds

::: sources
**Sources:** [What is Cloud Security Posture Management (CSPM)?](https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-cloud-security-posture-management) · [Cloud secure score in Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/secure-score-security-controls) · [Internet exposure analysis](https://learn.microsoft.com/en-us/azure/defender-for-cloud/internet-exposure-analysis) · [External attack surface management in Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-easm) · [Get policy compliance data](https://learn.microsoft.com/en-us/azure/governance/policy/how-to/get-compliance-data) · [Overview of Azure Resource Graph](https://learn.microsoft.com/en-us/azure/governance/resource-graph/overview) · [Azure Arc-enabled servers overview](https://learn.microsoft.com/en-us/azure/azure-arc/servers/overview) · [Configure security alerts for Azure roles in PIM](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-resource-roles-configure-alerts) · [Discover Azure resources to manage in PIM](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-resource-roles-discover-resources) · [What is Microsoft Security Exposure Management?](https://learn.microsoft.com/en-us/security-exposure-management/microsoft-security-exposure-management) · [Cortex Cloud: understand license plans](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/get-started/understand-license-plans) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ISM: Guidelines for procurement and outsourcing (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-procurement-and-outsourcing) · [ISM: Guidelines for cyber security roles (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-cyber-security-roles)
:::
