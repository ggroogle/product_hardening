---
title: Microsoft Entra ID
vendor: microsoft
practice: security
order: 22
---

Your Entra ID tenant: authentication methods, Conditional Access, privileged roles, emergency access, app consent and guest access, for cloud-only and synced users. Check it against the CISA SCuBA Entra ID baseline and ASD's Blueprint for Secure Cloud.

## Patch

::: checklist
- **Replace security defaults with Conditional Access (Entra ID P1).** Microsoft: security defaults are probably not right for P1 or P2 tenants. Disable them (Entra ID > Overview > Properties > **Manage security defaults**) only when replacement policies are ready.
- **Replace per-user MFA with Conditional Access (Entra ID P1).** Microsoft no longer recommends per-user MFA.
- **Review Microsoft-managed Conditional Access policies before they switch on.** Created in report-only mode; turned on no less than 30 days later. Exclude emergency access accounts.
- **Complete the Authentication methods policy migration.** Entra ID > Authentication methods > Policies > **Manage migration** > **Migration Complete**.
- **Move automation off user accounts to workload identities.** Mandatory MFA covers the Azure portal, Entra and Intune admin centers, Microsoft 365 admin center, Azure CLI, Azure PowerShell and Azure Resource Manager API. Use managed identities or service principals.
:::

## Admin access

::: checklist
- **Phishing-resistant MFA for every admin role (Conditional Access, Entra ID P1).** Built-in *Phishing-resistant MFA* strength: Windows Hello for Business or platform credential, FIDO2 security keys, or multifactor certificate-based authentication. (E8: multi-factor authentication)
- **Separate cloud-only accounts for administration.** No admin roles on synced accounts or on a person's email account. (E8: restrict administrative privileges)
- **Two to eight Global Administrators; least-privileged roles for everything else.** SCuBA baseline range. Use finer roles such as User Administrator or Exchange Administrator where they cover the task.
- **Privileged roles eligible, not permanent (Privileged Identity Management, Entra ID P2).** Require approval to activate Global Administrator. (E8: restrict administrative privileges)
- **At least two cloud-only emergency access accounts.** `.onmicrosoft.com` domain; FIDO2 passkeys or certificate-based authentication, different from normal admin methods; permanent active Global Administrator. Exclude them only from Conditional Access policies that block or restrict sign-in.
- **Test emergency access accounts at least every 90 days.** Confirm sign-in under current policies; update the list of people authorised to use them.
- **Admins sign in only from managed, compliant devices (Conditional Access with Intune).** A separate privileged operating environment.
:::

## Hardening

::: checklist
- **Block legacy authentication for every user (Conditional Access, Entra ID P1).** All resources; client apps *Exchange ActiveSync clients* and *Other clients*; grant *Block access*. Tenants without P1: security defaults.
- **Phishing-resistant MFA for all users (Conditional Access, Entra ID P1).** Required for online services from Essential Eight Maturity Level Two. Until every user is ready, require at least MFA for everyone. (E8: multi-factor authentication)
- **Block device code flow except where needed (Conditional Access, Entra ID P1).** Abused for phishing. Scope exceptions narrowly, e.g. Teams Rooms devices.
- **Disable SMS, voice call and email one-time passcode.** In the Authentication methods policy, once users have stronger methods.
- **Block high-risk users; require MFA for risky sign-ins (ID Protection, Entra ID P2).** User risk and sign-in risk conditions in Conditional Access.
- **Restrict user consent and app registration.** Enterprise apps > Consent and permissions > User consent settings: *Allow user consent for apps from verified publishers, for selected permissions*, or turn user consent off. Enable the admin consent workflow. Only admins register applications.
- **Lock down guest access.** Entra ID > External Identities > External collaboration settings: *Guest user access is restricted to properties and memberships of their own directory objects (most restrictive)*; *Only users assigned to specific admin roles can invite guest users*; limit invitations to approved domains. Review cross-tenant access settings.
:::

## Monitoring

::: checklist
- **Entra sign-in and audit logs to your SIEM (Microsoft Sentinel).** Diagnostic settings to a Log Analytics workspace. Centrally log successful and failed MFA events. (E8: multi-factor authentication)
- **Alert on every emergency access account sign-in.** Treat each as an incident; review what the account did.
- **Alert on privileged role assignments and Global Administrator activations (Privileged Identity Management, Entra ID P2).** Review eligible and active assignments to highly privileged roles.
- **Review risky users and risky sign-ins regularly (ID Protection, Entra ID P2).** P1 and Free tenants see only limited risk information.
- **Review enterprise app permissions and app credentials regularly.** Look for high-privilege permissions you didn't approve. SCuBA: block application passwords (client secrets) or limit them to 180 days; limit app certificates to 365 days.
- **Assess the tenant against the CISA SCuBA Entra ID baseline.** CISA's free ScubaGear tool reports gaps; ASD's Blueprint gives Australian Conditional Access designs.
:::

::: sources
**Sources:** [CISA SCuBA Microsoft Entra ID baseline](https://cisagov.github.io/ScubaGear/PowerShell/ScubaGear/baselines/aad.html) · [ASD's Blueprint for Secure Cloud: Conditional Access](https://blueprint.asd.gov.au/design/platform/identity/conditional-access/) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Block legacy authentication with Conditional Access](https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-block-legacy-authentication) · [Conditional Access authentication strengths](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-strengths) · [Manage emergency access admin accounts](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access) · [Microsoft-managed Conditional Access policies](https://learn.microsoft.com/en-us/entra/identity/conditional-access/managed-policies) · [Security defaults](https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults) · [Plan for mandatory Microsoft Entra MFA](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-mandatory-multifactor-authentication) · [Configure how users consent to applications](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-user-consent) · [Configure external collaboration](https://learn.microsoft.com/en-us/entra/external-id/external-collaboration-settings-configure) · [Microsoft Entra licensing](https://learn.microsoft.com/en-us/entra/fundamentals/licensing)
:::
