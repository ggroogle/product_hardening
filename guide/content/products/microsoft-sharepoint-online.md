---
title: SharePoint Online and OneDrive
vendor: microsoft
practice: collaboration
order: 43
---

Organisation-level settings in the SharePoint admin center; follows the CISA SCuBA baseline. Sites can only match or tighten them; OneDrive can be stricter than SharePoint, never looser.

## Sharing

::: checklist
- **Limit external sharing to Existing guests or Only people in your organization.** **Policies > Sharing**, both SharePoint and OneDrive (SCuBA MS.SHAREPOINT.1.1 and 1.2). `Set-SPOTenant -SharingCapability ExistingExternalUserSharingOnly -OneDriveSharingCapability ExistingExternalUserSharingOnly` (or `Disabled`). **New and existing guests** only on individual sites that need it.
- **Default links: Specific people, View.** **File and folder links** (SCuBA MS.SHAREPOINT.2.1 and 2.2). `Set-SPOTenant -DefaultSharingLinkType Direct -DefaultLinkPermission View`.
- **If you allow Anyone links, make them expire within 30 days and view only.** Advanced settings for Anyone links (SCuBA MS.SHAREPOINT.3.1 and 3.2). `Set-SPOTenant -RequireAnonymousLinksExpireInDays 30 -FileAnonymousLinkType View -FolderAnonymousLinkType View`. Unmanaged-device policies don't apply to Anyone links: turn Anyone links off on sites that use those policies.
- **Limit external sharing to approved domains or security groups.** **Limit external sharing by domain**; **Allow only users in specific security groups to share externally** (SCuBA MS.SHAREPOINT.1.3).
- **Expire guest access; make verification-code users reauthenticate within 30 days.** **Guest access to a site or OneDrive will expire automatically after this many days**; **People who use a verification code must reauthenticate after this many days** = 30 or less (SCuBA MS.SHAREPOINT.3.3). `Set-SPOTenant -ExternalUserExpirationRequired $true -ExternalUserExpireInDays <days> -EmailAttestationRequired $true -EmailAttestationReAuthDays 30`. With Microsoft Entra B2B integration, the Entra one-time passcode setting applies instead.
:::

## Admin access

::: checklist
- **Make SharePoint admin roles eligible, not permanent (Microsoft Entra Privileged Identity Management, Entra ID P2).** SharePoint Administrator and SharePoint Advanced Management Administrator (can remove permissions from content at scale). (E8: restrict administrative privileges)
- **Control who can invite guests (Microsoft Entra external collaboration settings).** Always applies to site sharing; to file and folder sharing when Entra B2B integration is on. Review with SharePoint's sharing settings.
- **Restrict who can create sites (SharePoint Advanced Management Plan 1 add-on).** OneDrive and SharePoint site creation limited to security groups; restrict which non-Microsoft apps can create sites. Needs the Plan 1 add-on even if you get other SharePoint Advanced Management features with Copilot.
:::

## Hardening

::: checklist
- **Limit or block access from unmanaged devices (Microsoft Entra Conditional Access, Entra ID P1).** **Access control > Unmanaged devices** > **Allow limited, web-only access** (browser only; no download, print or sync) or **Block access**. `Set-SPOTenant -ConditionalAccessPolicy AllowLimitedAccess` (or `BlockAccess`). Unmanaged = not hybrid joined and not compliant in Intune.
- **Block apps that don't use modern authentication.** **Access control** > **Apps that don't use modern authentication** > **Block access** (`Set-SPOTenant -LegacyAuthProtocolsEnabled $false`); otherwise they bypass device-based policies. Legacy IDCRL sign-in blocked for SharePoint and OneDrive since 1 May 2026: move remaining scripts and apps to OAuth.
- **Allow OneDrive sync only on managed devices.** Domain-joined PCs: **Allow syncing only on computers joined to specific domains** with your AD domain GUIDs. Microsoft Entra-joined only: Conditional Access requiring a compliant device; see [Intune](microsoft-intune.html).
- **Apply sensitivity labels to sensitive sites and teams (Microsoft Purview).** Container labels set privacy, guest access, external sharing and unmanaged-device access per site. Enable label support for groups and sites in Microsoft Entra first. Labels can let site owners change sharing: configure only options you want owners to control.
- **Reduce oversharing before you roll out Microsoft Copilot (SharePoint Advanced Management).** Restricted content discovery keeps high-risk sites out of Copilot and organisation-wide search; restricted access control limits a site to named groups.
:::

## Monitoring

::: checklist
- **Run data access governance reports to find overshared sites (SharePoint Advanced Management).** Permission state, sharing links and "Everyone except external users" reports. Start site access reviews so site owners fix findings.
- **Search the audit log for sharing and access activity (Microsoft Purview Audit).** Watch for spikes in Anyone links or external sharing from one account.
- **Act on sensitivity label mismatch alerts.** **Detected document sensitivity mismatch**: an upload labelled higher-priority than the site's label.
- **Find and clean up inactive sites (SharePoint Advanced Management).** Inactive site policies notify owners; forgotten content stays reachable by Copilot and search.
:::

::: sources
**Sources:** [CISA M365 Secure Configuration Baseline for SharePoint Online and OneDrive](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/sharepoint.md) · [Manage sharing settings for SharePoint and OneDrive in Microsoft 365](https://learn.microsoft.com/en-us/sharepoint/turn-external-sharing-on-or-off) · [Control access from unmanaged devices](https://learn.microsoft.com/en-us/sharepoint/control-access-from-unmanaged-devices) · [Allow syncing only on computers joined to specific domains](https://learn.microsoft.com/en-us/sharepoint/allow-syncing-only-on-specific-domains) · [Use sensitivity labels to protect collaborative workspaces (groups and sites)](https://learn.microsoft.com/en-us/purview/sensitivity-labels-teams-groups-sites) · [SharePoint Advanced Management overview](https://learn.microsoft.com/en-us/sharepoint/advanced-management) · [Prerequisites for SharePoint Advanced Management](https://learn.microsoft.com/en-us/sharepoint/sharepoint-advanced-management-prerequisites) · [Secure & Governed Data Foundation for Microsoft Copilot - Foundational Deployment Guidance](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-blueprint-oversharing) · [Migrating from IDCRL authentication to modern authentication in SharePoint](https://devblogs.microsoft.com/microsoft365dev/migrating-from-idcrl-authentication-to-modern-authentication-in-sharepoint/)
:::
