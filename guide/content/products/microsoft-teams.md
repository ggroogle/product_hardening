---
title: Microsoft Teams
vendor: microsoft
practice: collaboration
order: 44
---

Teams admin center settings and policies, Teams Phone calling restrictions and Teams Rooms; follows the CISA SCuBA baseline. Organisers can change meeting policy defaults in **Meeting options**: enforce sensitive settings with templates or labels.

## Discover

::: checklist
- **Inventory every Teams Rooms and Android Teams device (Teams Rooms Pro Management portal).** Android device inventory moved from the Teams admin center from Jun 2026. Access needs a Teams Rooms Pro, Basic or Standard, or Teams Shared Space licence, or a device already enrolled. See [End-of-life hardware and software review](discover-end-of-life.html).
- **Inventory apps in use.** **Analytics & reports > Usage reports** > **View reports** > **Apps usage**. See [Exchange, SharePoint and M365 review](discover-m365-review.html).
- **Record external access and federation settings.** `Get-CsTenantFederationConfiguration`.
:::

## Prioritise

::: checklist
- **Review Message center weekly; give every Teams change an owner and date.** **Health > Message center**; tags **Retirement** and **Admin impact**. See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
- **Work Teams actions in Microsoft Secure Score.** security.microsoft.com/securescore > **Recommended actions**; each shows its product.
:::

## Patch

::: checklist
- **Keep Teams desktop clients current.** Teams updates twice a month; clients more than three months old get a blocking page. See [Intune and ConfigMgr endpoint patching](patch-endpoints.html). (E8: patch applications)
- **Update Teams Rooms in rings (Teams Rooms Pro Management portal, Teams Rooms Pro).** **Updates** tab: Staging, General, Executive rings; Android devices: **Updates > Update management > Android updates**. Basic and legacy licences update in the nightly maintenance window.
- **Replace Office 365 connectors with Workflows.** Connectors stopped working after the May 2026 retirement; rebuild remaining integrations in Workflows (Power Automate).
:::

## Harden

### Admin access and apps

::: checklist
- **Make Teams admin roles eligible, not permanent (Microsoft Entra Privileged Identity Management, Entra ID P2).** Teams Administrator, not Global Administrator, for Teams admin center work. (E8: restrict administrative privileges)
- **Block third-party and custom apps unless approved.** **Manage apps > Org-wide app settings**: turn off **Third-party apps** and, for custom apps, **Let users install and use available apps by default** (SCuBA MS.TEAMS.5.2 and 5.3). Make approved apps available to named users or groups with app centric management.
- **Check an app's certification before you allow it.** App **Security and Compliance** tab: Microsoft 365 certification and publisher attestation.
- **Turn off channel email unless you need it.** **Users can send emails to a channel email address** Off (SCuBA MS.TEAMS.4.1).
:::

### External access

::: checklist
- **Allow external access only for domains you work with.** **Users > External access** > **Teams and Skype for Business users in external organizations** > **Allow only specific external domains** (SCuBA MS.TEAMS.2.1). Default allows every external domain.
- **Stop unmanaged Teams accounts contacting your users.** Turn off **People in my organization can communicate with unmanaged Teams accounts** (`Set-CsTenantFederationConfiguration -AllowTeamsConsumer $false`), or at least clear **External users with Teams accounts not managed by an organization can contact users in my organization** (`-AllowTeamsConsumerInbound $false`) (SCuBA MS.TEAMS.2.2 and 2.3).
- **Keep federation with Teams trial-only tenants blocked.** `ExternalAccessWithTrialTenants` defaults to `Blocked`; reset with `Set-CsTenantFederationConfiguration -ExternalAccessWithTrialTenants Blocked`.
- **Review guests regularly (Microsoft Entra access reviews, Entra ID P2 or Entra ID Governance).** Teams guests are Microsoft Entra B2B accounts: apply Conditional Access and MFA, limit inviting with the Guest Inviter role, schedule recurring access reviews.
- **Turn off anonymous meeting join if you don't need it.** **Meetings > Meeting policies**, every policy: **Anonymous users can join a meeting unverified** Off and **Anonymous users can join a meeting after verifying** = **No** (Teams Premium). Microsoft is retiring the org-wide **Anonymous users can join a meeting** setting. While on, people from blocked domains can still join anonymously.
:::

### Meetings and calling

::: checklist
- **Don't let anonymous users or dial-in callers start meetings.** **Anonymous users and dial-in callers can start a meeting** Off (default; SCuBA MS.TEAMS.1.2).
- **Make external and anonymous participants wait in the lobby.** **Who can bypass the lobby** = **People in my org**; **People dialing in can bypass the lobby** Off (SCuBA MS.TEAMS.1.3 to 1.5). Sensitive meetings: **Only organizers and co-organizers**, enforced with a meeting template or sensitivity label (Teams Premium).
- **Stop external participants controlling shared screens.** **External participants can give or request control** Off (SCuBA MS.TEAMS.1.1).
- **Restrict PSTN calls and meeting dial-out to domestic numbers by default (Teams Phone).** Both allow international by default. `Grant-CsDialoutPolicy -PolicyName DialoutCPCandPSTNDomestic -Global`; grant international calling only to users who need it.
:::

### Teams Rooms

::: checklist
- **Protect each Teams Rooms resource account with Conditional Access and Intune compliance (Entra ID P1).** No interactive MFA: use Microsoft's supported Conditional Access and compliance policies. Prefer cloud-only resource accounts. See [Intune](microsoft-intune.html).
- **Change the default Admin password on every Teams Rooms on Windows device.** Manage it with Windows LAPS. Don't give the local Skype account admin rights or change its settings, or the room won't sign in.
- **Change the local admin password on Teams Android devices (Teams Rooms Pro Management portal).** Device settings and firmware updates moved there from Teams admin center configuration profiles in 2026.
- **Put Teams Rooms devices in an isolated segment with direct internet access.** No internal LAN access needed. Wired where possible.
- **Leave Microsoft Defender on; onboard rooms to Defender for Endpoint (Teams Rooms Pro).** Reporting only: no protection rules that change device configuration. Let Teams Rooms install Windows updates itself overnight.
- **Re-run ScubaGear against the Teams baseline on a set schedule and after changes.** `Invoke-SCuBA -ProductNames teams`; set and record a target for each failure. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
:::

## Validate

::: checklist
- **Review the PSTN usage report for unexpected international calls.** **Analytics & reports > Usage reports**. Calling Plan records show domestic or international, destination and charge; export CSV to your SIEM.
- **Search the audit log for external access, meeting and app setting changes (Microsoft Purview Audit).** A loosened setting can signal a compromised admin account.
- **Let your security team block malicious external domains (Defender for Office 365 Plan 1 or Plan 2).** **Allow my security team to manage blocked domains** (`Set-CsTenantFederationConfiguration -SecurityTeamAllowBlockListDelegation Enabled`): Security Administrators block Teams domains from the Tenant Allow/Block List. Works only with external access set to **Allow all external domains** or **Block only specific external domains**.
- **Confirm every Teams Rooms device finished its update ring.** Pro Management portal **Updates** tab; ring updates must complete within 60 days. See [Vulnerability management as a service](validate-vmaas.html).
:::

::: sources
**Sources:** [CISA M365 Secure Configuration Baseline for Teams](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/teams.md) · [Manage external meetings and chat with people and organizations using Microsoft identities](https://learn.microsoft.com/en-us/microsoftteams/trusted-organizations-external-meetings-chat) · [Guest access in Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/guest-access) · [Manage anonymous participant access to Teams meetings and events (IT admins)](https://learn.microsoft.com/en-us/microsoftteams/anonymous-users-in-meetings) · [Block domains and addresses in Microsoft Teams using the Tenant Allow/Block List](https://learn.microsoft.com/en-us/defender-office-365/tenant-allow-block-list-teams-domains-configure) · [Manage lobby options in Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/who-can-bypass-meeting-lobby) · [Manage your apps in the Microsoft Teams admin center](https://learn.microsoft.com/en-us/microsoftteams/manage-apps) · [Outbound call restrictions - Audio Conferencing & PSTN calls](https://learn.microsoft.com/en-us/microsoftteams/outbound-calling-restriction-policies) · [Microsoft Teams Rooms on Windows and Teams Android device security](https://learn.microsoft.com/en-us/microsoftteams/rooms/security) · [Microsoft Teams PSTN usage report](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/pstn-usage-report)
· [Unified device management in the Teams Rooms Pro Management portal](https://learn.microsoft.com/en-us/microsoftteams/rooms/aboutunifieddevicemanagement-pmp1) · [Teams app usage report](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/app-usage-report) · [Get-CsTenantFederationConfiguration](https://learn.microsoft.com/en-us/powershell/module/microsoftteams/get-cstenantfederationconfiguration) · [Message center in Microsoft 365](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/message-center) · [Teams client updates](https://learn.microsoft.com/en-us/microsoftteams/teams-client-update) · [Teams Rooms update management](https://learn.microsoft.com/en-us/microsoftteams/rooms/update-management) · [Android update management in the Pro Management portal](https://learn.microsoft.com/en-us/microsoftteams/rooms/androidupdatemanagementinpmp) · [Retirement of Office 365 connectors within Microsoft Teams](https://devblogs.microsoft.com/microsoft365dev/retirement-of-office-365-connectors-within-microsoft-teams/) · [ScubaGear parameters](https://github.com/cisagov/ScubaGear/blob/main/docs/configuration/parameters.md)
:::
