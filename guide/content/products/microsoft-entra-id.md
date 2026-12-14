---
title: Microsoft Entra ID
vendor: microsoft
practice: security
order: 22
---

Your Entra ID tenant: authentication methods, Conditional Access, privileged roles, emergency access, app consent and guest access, for cloud-only and synced users. Check it against the CISA SCuBA Entra ID baseline and ASD's Blueprint for Secure Cloud.

## Discover

::: checklist
- **Inventory enterprise apps and app registrations, with owners, permissions and credentials.** **Entra ID** > **Enterprise apps** > **All applications**; **App registrations** > **All applications**. See [Exchange, SharePoint and M365 review](discover-m365-review.html).
- **Find every privileged role holder, permanent and eligible (Entra ID P2).** **ID Governance** > **Privileged Identity Management** > **Microsoft Entra roles** > **Discovery and insights (preview)**.
- **Track which users have registered phishing-resistant methods (Entra ID P1).** **Entra ID** > **Authentication methods** > **Activity** > **Registration**.
- **Find users and apps outside Conditional Access (Entra ID P1).** **Entra ID** > **Monitoring & health** > **Workbooks** > **Conditional Access Gap Analyzer** (Log Analytics workspace).
:::

## Prioritise

::: checklist
- **Work Entra recommendations and Identity Secure Score.** **Entra ID** > **Overview** > **Recommendations**, filter **Security**. Some need Entra ID P2. See [Essential Eight gap analysis](prioritise-e8-gap.html).
- **Triage each Entra advisory and ASD alert against the tenant the same day.** Security Update Guide Notifications; ASD's ACSC alerts. Record a decision and an owner. See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
- **Fix identity attack paths and choke points first (Exposure Management).** **Attack surface** > **Attack path** > **Choke points**.
:::

## Patch

::: checklist
- **Replace security defaults with Conditional Access (Entra ID P1).** Microsoft: security defaults are probably not right for P1 or P2 tenants. Disable them (Entra ID > Overview > Properties > **Manage security defaults**) only when replacement policies are ready.
- **Replace per-user MFA with Conditional Access (Entra ID P1).** Microsoft no longer recommends per-user MFA.
- **Review Microsoft-managed Conditional Access policies before they switch on.** Created in report-only mode; turned on no less than 30 days later. Exclude emergency access accounts.
- **Complete the Authentication methods policy migration.** Entra ID > Authentication methods > Policies > **Manage migration** > **Migration Complete**.
- **Move automation off user accounts to workload identities.** Mandatory MFA covers the Azure portal, Entra and Intune admin centers, Microsoft 365 admin center, Azure CLI, Azure PowerShell and Azure Resource Manager API. Use managed identities or service principals.
- **Give every Entra retirement and required change an owner and a date.** **Health** > **Message center** (Microsoft 365 admin center); What's new in Microsoft Entra. See [Patch and config automation](patch-automation.html).
:::

## Harden

### Admin access

::: checklist
- **Phishing-resistant MFA for every admin role (Conditional Access, Entra ID P1).** Built-in *Phishing-resistant MFA* strength: Windows Hello for Business or platform credential, FIDO2 security keys, or multifactor certificate-based authentication. (E8: multi-factor authentication)
- **Separate cloud-only accounts for administration.** No admin roles on synced accounts or on a person's email account. (E8: restrict administrative privileges)
- **Two to eight Global Administrators; least-privileged roles for everything else.** SCuBA baseline range. Use finer roles such as User Administrator or Exchange Administrator where they cover the task.
- **Privileged roles eligible, not permanent (Privileged Identity Management, Entra ID P2).** Require approval to activate Global Administrator. (E8: restrict administrative privileges)
- **At least two cloud-only emergency access accounts.** `.onmicrosoft.com` domain; FIDO2 passkeys or certificate-based authentication, different from normal admin methods; permanent active Global Administrator. Exclude them only from Conditional Access policies that block or restrict sign-in.
- **Test emergency access accounts at least every 90 days.** Confirm sign-in under current policies; update the list of people authorised to use them.
- **Admins sign in only from managed, compliant devices (Conditional Access with Intune).** A separate privileged operating environment.
:::

### Configuration

::: checklist
- **Block legacy authentication for every user (Conditional Access, Entra ID P1).** All resources; client apps *Exchange ActiveSync clients* and *Other clients*; grant *Block access*. Tenants without P1: security defaults.
- **Phishing-resistant MFA for all users (Conditional Access, Entra ID P1).** Required for online services from Essential Eight Maturity Level Two. Until every user is ready, require at least MFA for everyone. (E8: multi-factor authentication)
- **Block device code flow except where needed (Conditional Access, Entra ID P1).** Abused for phishing. Scope exceptions narrowly, e.g. Teams Rooms devices.
- **Disable SMS, voice call and email one-time passcode.** In the Authentication methods policy, once users have stronger methods.
- **Block high-risk users; require MFA for risky sign-ins (ID Protection, Entra ID P2).** User risk and sign-in risk conditions in Conditional Access.
- **Restrict user consent and app registration.** Enterprise apps > Consent and permissions > User consent settings: *Allow user consent for apps from verified publishers, for selected permissions*, or turn user consent off. Enable the admin consent workflow. Only admins register applications.
- **Lock down guest access.** Entra ID > External Identities > External collaboration settings: *Guest user access is restricted to properties and memberships of their own directory objects (most restrictive)*; *Only users assigned to specific admin roles can invite guest users*; limit invitations to approved domains. Review cross-tenant access settings.
- **Alert on every Conditional Access policy change (Entra ID P1).** Audit logs to Log Analytics; alert rule on `AuditLogs | where OperationName in ("Add Conditional Access policy", "Update Conditional Access policy", "Delete Conditional Access policy")`. See [Identity: MFA and admin access review](harden-identity.html).
- **Review the Sensitive Operations Report for new app credentials, permission grants and service principal role changes (Entra ID P1).** **Entra ID** > **Monitoring & health** > **Workbooks** > **Sensitive Operations Report**.
:::

## Validate

::: checklist
- **Entra sign-in and audit logs to your SIEM (Microsoft Sentinel).** Diagnostic settings to a Log Analytics workspace. Centrally log successful and failed MFA events. (E8: multi-factor authentication)
- **Alert on every emergency access account sign-in.** Treat each as an incident; review what the account did.
- **Alert on privileged role assignments and Global Administrator activations (Privileged Identity Management, Entra ID P2).** Review eligible and active assignments to highly privileged roles.
- **Review risky users and risky sign-ins regularly (ID Protection, Entra ID P2).** P1 and Free tenants see only limited risk information.
- **Review enterprise app permissions and app credentials regularly.** Look for high-privilege permissions you didn't approve. SCuBA: block application passwords (client secrets) or limit them to 180 days; limit app certificates to 365 days.
- **Assess the tenant against the CISA SCuBA Entra ID baseline.** CISA's free ScubaGear tool reports gaps; ASD's Blueprint gives Australian Conditional Access designs.
- **Confirm each recommendation closes.** Status **Completed** is set automatically when every impacted resource is fixed; data refreshes every 24 hours. See [Vulnerability management as a service](validate-vmaas.html).
- **Test Conditional Access after every change.** **Entra ID** > **Conditional Access** > **Policies** > **What If** for admins, guests and emergency access accounts; confirm the change alert fired. See [MDR and managed SOC](validate-mdr.html).
:::

::: sources
**Sources:** [CISA SCuBA Microsoft Entra ID baseline](https://cisagov.github.io/ScubaGear/PowerShell/ScubaGear/baselines/aad.html) · [ASD's Blueprint for Secure Cloud: Conditional Access](https://blueprint.asd.gov.au/design/platform/identity/conditional-access/) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Block legacy authentication with Conditional Access](https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-block-legacy-authentication) · [Conditional Access authentication strengths](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-strengths) · [Manage emergency access admin accounts](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access) · [Microsoft-managed Conditional Access policies](https://learn.microsoft.com/en-us/entra/identity/conditional-access/managed-policies) · [Security defaults](https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults) · [Plan for mandatory Microsoft Entra MFA](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-mandatory-multifactor-authentication) · [Configure how users consent to applications](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-user-consent) · [Configure external collaboration](https://learn.microsoft.com/en-us/entra/external-id/external-collaboration-settings-configure) · [Microsoft Entra licensing](https://learn.microsoft.com/en-us/entra/fundamentals/licensing)
· [View enterprise applications](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/view-applications-portal) · [PIM Discovery and insights for Microsoft Entra roles](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-security-wizard) · [Authentication methods activity](https://learn.microsoft.com/en-us/entra/identity/authentication/howto-authentication-methods-activity) · [Conditional Access gap analyzer workbook](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/workbook-conditional-access-gap-analyzer) · [Microsoft Entra recommendations](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/overview-recommendations) · [How to use Microsoft Entra recommendations](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-use-recommendations) · [Identity Secure Score](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-identity-secure-score) · [ASD's ACSC alerts and advisories](https://www.cyber.gov.au/alerts-and-advisories) · [MSRC technical security notifications](https://www.microsoft.com/en-us/msrc/technical-security-notifications) · [Exposure Management attack paths](https://learn.microsoft.com/en-us/security-exposure-management/work-attack-paths-overview) · [Microsoft 365 Message center](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/message-center) · [What's new in Microsoft Entra](https://learn.microsoft.com/en-us/entra/fundamentals/whats-new) · [Troubleshoot Conditional Access policy changes](https://learn.microsoft.com/en-us/entra/identity/conditional-access/troubleshoot-policy-changes-audit-log) · [Microsoft Entra audit log activity reference](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-audit-activities) · [Sensitive Operations Report workbook](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/workbook-sensitive-operations-report) · [Conditional Access What If tool](https://learn.microsoft.com/en-us/entra/identity/conditional-access/what-if-tool)
:::
