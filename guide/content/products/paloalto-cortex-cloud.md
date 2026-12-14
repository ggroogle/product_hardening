---
title: Cortex Cloud (formerly Prisma Cloud)
vendor: paloalto
practice: security
order: 33
---

Cortex Cloud (Prisma Cloud rebuilt on the Cortex platform): posture management (CSPM, CIEM, DSPM and more), application security and runtime security, with the Cortex XDR/XSIAM SOC tools. Sold as Cortex Cloud Posture Management and Cortex Cloud Runtime Security; posture also comes as Cortex XDR add-ons and in Cortex XSIAM Premium. Applies wherever you onboard cloud accounts into Cortex.

## Discover

::: checklist
- **Confirm every cloud account is onboarded.** `Inventory > Assets > All Cloud Assets`: cloud accounts per provider; compare with your AWS organisations, Azure tenants and Google Cloud organisations. ([Azure and hybrid cloud posture review](discover-azure-posture.html))
- **Give every asset an owner.** `owner` or `owned_by` cloud tags, or the ServiceNow CMDB integration, fill the Owners field in the asset inventory.
- **List every Kubernetes Connector and Cortex XDR agent.** `Settings > Data Sources & Integrations > Kubernetes > Kubernetes Connectors`; agents and their Agent Version in All Endpoints. ([End-of-life hardware and software review](discover-end-of-life.html))
:::

## Prioritise

::: checklist
- **Fix internet-exposed assets first.** Network exposure detection: which assets, protocols, ports and services are exposed to the internet, and the network path to them.
- **Raise issue severity for internet-facing and critical asset groups.** `Posture Management > Rules & Policies > Policies > Vulnerability Management` > +Add Policy: scope to the asset group, set the issue severity, place above generic policies. ([Vulnerability scanning and pen testing](prioritise-vuln-scanning.html))
- **Review the Vulnerability Management dashboard on a set cadence.** `Posture Management > Vulnerability Management` > View Full Dashboard: most pressing risks, change over time, remediation progress. Set and record a target for each severity.
- **Subscribe to Cortex Cloud and Cortex XDR Agent advisories.** [RSS feed](https://security.paloaltonetworks.com/rss.xml) or Customer Support Portal email; match against your tenant and agents the same day. ([Current threats](current-threats-paloalto.html#cybersecurity))
:::

## Patch

::: checklist
- **Patch from a central platform: deploy the Cortex Cloud console's upgrade controls for agents, Kubernetes Connectors and Broker VMs.** Cortex XDR agents on cloud VMs: auto-upgrade in an Agent Settings profile (off by default; not for VDI or Terminal Server), or `Endpoint Control > Upgrade Agent Version` ([Cortex XDR checklist](paloalto-cortex-xdr.html)); Kubernetes Connector: Auto Upgrade (`Data Sources & Integrations > Kubernetes > Kubernetes Connectors`); Broker VMs: Auto Upgrade (`Settings > Configurations > Data Broker > Broker VMs` > Configure; on by default). (E8: patch applications) See [Patch and config automation](patch-automation.html).
- **Patch exploited flaws in hours, not weeks.** Push fixed agents with Upgrade Agent Version (up to 5,000 endpoints per action, tracked in the Action Center); move affected Kubernetes Connectors to Latest Available Version (GA), upgraded immediately; leave Broker VM Auto Upgrade at Any time; apply the advisory's workaround meanwhile; run it under a pre-approved emergency change. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)). [Current threats](current-threats-paloalto.html#cybersecurity).
- **Plan and date your move from Prisma Cloud.** Link tenants (both run in parallel during the move), copy supported global, CSPM, CWP and application security config, convert migrated custom rules to XQL, migrate Cortex CLI workflows. Self-paced: set a target date and track it.
- **Replace legacy XDR Automation rules.** Tenants migrated from Prisma Cloud keep a legacy XDR Automation menu; move the logic to `Investigation & Response > Automation > Automation Rules`.
- **Keep licensed capacity above your workload count.** Usage = 90-day average of protected workloads. Check `Settings > Cortex License` so new accounts and clusters aren't left unprotected.
- **Stage Kubernetes Connector upgrades.** Auto Upgrade Upgrade Strategy: Latest Available Version (GA) on test clusters, One release before the latest one (N-1) on production; Advanced to upgrade immediately or after a set number of days. ([Patch and config automation](patch-automation.html))
- **Block unpatched images after a grace period (vulnerability prevention policy).** `Posture Management > Rules & Policies > Vulnerability Management > Vulnerability Policies - Prevention`: Prevent new deployment requests or Fail the build; grace period days = your recorded target.
:::

## Harden

### Admin access

::: checklist
- **SSO with MFA for every user (SAML 2.0 identity provider).** Map IdP groups to Cortex Cloud user groups and roles; MFA and conditional access in the IdP; one backup Customer Support Portal account with 2FA. (E8: multi-factor authentication)
- **Narrowest predefined or custom role.** Predefined include Viewer, Developer, AppSec Admin, CLI Read Only Role, Security Admin. Account Admin and Instance Administrator for a few named people. (E8: restrict administrative privileges)
- **Scope teams to their asset groups (Scope-Based Access Control).** Users see compliance profiles, assessment results and reports only for their scope. Assign scopes before turning it on.
- **Restrict console and API access to approved IP ranges.** `Settings > Configurations > General > Security Settings`: approved IP ranges, session expiry 1 to 24 hours, inactivity logout.
- **API keys: Advanced security level, least-privilege role, expiry.** `Settings > Configurations > Integrations > API Keys`. The predefined CLI Role has Credentials = None, so pipeline keys with it can't read the credential store.
- **Limit who can edit playbooks and automation rules.** Automated actions run as the system, ignoring the creator's scope. Creating rules needs Scripts and Playbooks permissions with Edit Public Playbooks: grant sparingly.
:::

### Configuration

::: checklist
- **Onboard at organisation scope.** AWS organisations or OUs; Azure management groups or tenants. New accounts are covered automatically. Review the generated CloudFormation, ARM or Terraform template before running it.
- **Onboard read-only unless you need remediation.** Base AWS role uses AWS-managed read-only policies such as `ReadOnlyAccess` and `SecurityAudit`. Write-capable capabilities such as Automation are opt-in: enable only where Cortex should act.
- **No static cloud keys for Cortex.** Discovery and scanning use AWS STS `AssumeRole` with an `sts:ExternalId` condition; audit logs use OIDC federation. Don't create IAM users or access keys.
- **Collect audit logs for every onboarded account.** Optional at onboarding, but cloud detection and response and analytics need them to see activity, not just config.
- **Assess accounts against the Essential Eight or ISM.** Standards catalog: ACSC Essential Eight (Levels 1 to 3), ISM (2026 and Latest), APRA CPS 234, AESCSF. `Posture Management > Compliance > Assessment Profiles`: pick an asset group, schedule an emailed report. Covers cloud config only, not a full Essential Eight maturity assessment.
- **Protect workloads with the Cortex XDR agent (Cortex Cloud Runtime Security).** Cloud Optimized agent type (low footprint) on Linux VMs and Kubernetes nodes, or Standard for full Cortex XDR agent capabilities. Standard: XDR Agent Tampering Protection on in the Linux Agent Settings profile, and a strong uninstall password.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Cortex Cloud Posture Management CSPM (Cloud Posture Management licence).** Periodically rescans every onboarded account and updates each finding to the asset's current state; the Default Cloud Posture Security Policy (on by default; CIS benchmarks and Palo Alto research) turns misconfiguration findings into issues. Keep it on, or cover every account with a custom policy: `Posture Management > Rules & Policies > Policies > Cloud Security`. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Review the Ignored CVEs, Asset Groups, and Assets policy at each review.** Policy 0 in `Posture Management > Rules & Policies > Policies > Vulnerability Management`; remove entries without a current owner and reason. ([Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html))
- **Review disabled cloud security rules at each review.** `Posture Management > Rules & Policies > Rules > Cloud Security`: a disabled rule stops evaluating assets. Re-enable it, or record an owner and a reason.
:::

## Validate

::: checklist
- **Sync issues to Jira or ServiceNow.** Install the content pack, add an instance, create a sync profile, add an automation rule that creates tickets. Only the first matching automation rule runs: order carefully.
- **Forward issues and management audit logs to your SIEM.** `Settings > Configurations > General > Notifications > Add Forwarding Configuration`. Issues: Splunk, syslog, Amazon S3, Amazon SQS, AWS Security Hub, webhook. Audit logs: syslog or email. Filter by severity or issue domain.
- **Act on connector health warnings.** Missing or revoked permissions show on the connector dashboard; a broken connector is a blind spot.
- **Re-validate the security posture on a schedule (Cortex Cloud compliance assessment profiles).** Review the Essential Eight or ISM assessment profile results and the Compliance Overview dashboard; assign owners to failing controls and keep the scheduled reports as audit evidence; set and record a target; track the trend.
- **Review management audit logs for policy, role and API key changes.** Audit logs kept 365 days; ingested data 31 days; cases and issues 186 days unless you buy a retention add-on. (E8: restrict administrative privileges)
- **After each fix window, prove it landed.** After the next scan, check the Vulnerabilities and Vulnerable Assets pages no longer list the fixed CVEs on the asset; agents at the target release (Agent Version and Last upgrade status in All Endpoints). ([Vulnerability management as a service](validate-vmaas.html))
:::

::: sources
**Sources:** [What is Cortex Cloud?](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/get-started/what-is-cortex-cloud) · [Palo Alto Networks introduces Cortex Cloud](https://www.paloaltonetworks.com/company/press/2025/palo-alto-networks-introduces-cortex-cloud--the-future-of-real-time-cloud-security) · [Upgrade from Prisma Cloud to Cortex Cloud](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/onboard-and-configure/deployment-steps-and-checklist/upgrade-from-prisma-cloud-to-cortex-cloud) · [Understand license plans](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/get-started/understand-license-plans) · [Access control and authentication](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/insights-and-tips-cortex-cloud/data-and-platform-administration/access-control-and-authentication) · [Manage API keys](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/onboard-and-configure/deployment-steps-and-checklist/manage-api-keys) · [Onboard Amazon Web Services](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/onboard-and-configure/deployment-steps-and-checklist/cloud-service-provider-csp-onboarding/amazon-web-services-cloud-onboarding/onboard-amazon-web-services) · [AWS security model and authentication](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/onboard-and-configure/deployment-steps-and-checklist/cloud-service-provider-csp-onboarding/amazon-web-services-cloud-onboarding/aws-security-model-and-authentication) · [Amazon Web Services (AWS) provider permissions](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/onboard-and-configure/deployment-steps-and-checklist/cloud-service-provider-csp-onboarding/amazon-web-services-cloud-onboarding/amazon-web-services-aws-provider-permissions) · [Standards catalog](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/compliance/monitor-and-track-compliance-adherence/choose-compliance-standards-from-the-compliance-catalog/standards-catalog) · [Use an assessment profile to run compliance checks on your assets](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/compliance/monitor-and-track-compliance-adherence/use-an-assessment-profile-to-run-compliance-checks-on-your-assets) · [Install and manage endpoints](https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/endpoint-security/install-and-manage-endpoints) · [Onboard the Kubernetes Connector](https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/onboard-and-configure/deployment-steps-and-checklist/onboard-the-kubernetes-connector) · [Issue syncing](https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/cases-and-issues/investigation-and-response/investigate-issues/issue-syncing) · [Create an automation rule](https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/cases-and-issues/investigation-and-response/automation/create-an-automation-rule) · [Configure notification forwarding](https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/onboard-and-configure/post-deployment-steps/set-up-your-environment/data-and-log-forwarding/forward-logs-and-data-from-cortex-cloud-to-external-services/configure-notification-forwarding) · [Audit logs](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/insights-and-tips-cortex-cloud/data-and-platform-administration/audit-logs) · [All cloud assets](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/cloud-inventory-and-environment/all-cloud-assets) · [Asset ownership](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/cloud-inventory-and-environment/asset-ownership) · [About network exposure detection](https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/network-exposure-detection/network-exposure-detection) · [Create a vulnerability policy](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/vulnerability-management/vulnerability-policies/create-a-vulnerability-policy) · [Vulnerability Management dashboard](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/vulnerability-management/vulnerability-management-in-cortex-cloud/vulnerability-management-dashboard) · [Palo Alto Networks Security Advisories](https://security.paloaltonetworks.com/) · [Security advisories RSS feed](https://security.paloaltonetworks.com/rss.xml) · [Configure a block grace period](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/vulnerability-management/vulnerability-policies/configure-a-block-grace-period) · [Update the Ignored CVEs, Asset Groups, and Assets policy](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/vulnerability-management/vulnerability-policies/update-the-ignored-cves-asset-groups-and-assets-policy) · [Cortex XDR agent upgrade and rollout control (Cortex Cloud)](https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/insights-and-tips-cortex-cloud/endpoint-and-cortex-xdr-agent-management/cortex-xdr-agent-upgrade-and-rollout-control) · [ASD: ISM (December 2026), Guidelines for system management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Edit Broker VM Configuration (Cortex Cloud)](https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/data-management/broker-vm/manage-broker-vm/edit-broker-vm-configuration) · [What is Cortex Cloud Posture Management?](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/get-started/what-is-cortex-cloud-posture-management) · [Issues, findings and events](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/cases-and-issues/case-concepts/issues-findings-and-events) · [Cloud security policies](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/rules-and-policies/cloud-security-rules-and-policies/cloud-security-policies) · [Enable or disable a rule](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/rules-and-policies/cloud-security-rules-and-policies/create-and-manage-cloud-security-rules/enable-or-disable-a-rule)
:::
