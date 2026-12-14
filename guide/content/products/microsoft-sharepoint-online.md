---
title: SharePoint Online and OneDrive
vendor: microsoft
practice: collaboration
order: 43
---

Organisation-level settings in the SharePoint admin center; follows the CISA SCuBA baseline. Sites can only match or tighten them; OneDrive can be stricter than SharePoint, never looser.

## Discover

::: checklist
- **Inventory every site with owner, sharing setting and sensitivity label.** SharePoint admin center **Sites > Active sites**, export; `Get-SPOSite -Limit All` lists sites, but read `SharingCapability` and `SensitivityLabel` per site with `Get-SPOSite -Identity <url>` (not populated with `-Limit`). See [Exchange, SharePoint and M365 review](discover-m365-review.html).
- **Include on-premises farms connected through hybrid.** See [SharePoint Server](microsoft-sharepoint-server.html).
:::

## Prioritise

::: checklist
- **Fix overshared sites with sensitive content before Copilot or search exposes them (SharePoint Advanced Management).** Start from the data access governance reports and sensitivity labels. See [Copilot data access review](prioritise-copilot-access.html).
- **Review Message center weekly; give every SharePoint and OneDrive change an owner and date.** **Health > Message center**; tags **Retirement** and **Admin impact**. See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy cloud update in the Microsoft 365 Apps admin center for the Office apps (Microsoft 365 E3/E5, Office 365 E3/E5, A3/A5, Business Standard or Business Premium), and set the OneDrive sync app ring centrally (Group Policy **Set the sync app update ring**).** Cloud update, Microsoft's recommended tool for Microsoft 365 Apps, gives channel profiles, rollout waves, deadlines, pause and rollback; the OneDrive sync app updates itself on its ring, whatever the Office update settings. Hybrid SharePoint Server farms use the [SharePoint Server](microsoft-sharepoint-server.html) platform. See [Intune and ConfigMgr endpoint patching](patch-endpoints.html). (E8: patch applications)
- **Patch exploited flaws in hours, not weeks.** OneDrive: Microsoft can bypass the Deferred ring's 60-day grace period for critical updates; push a fixed build with `OneDriveSetup.exe /update /restart` through Configuration Manager. Office: a cloud update deadline of 0 days prompts users as soon as the update arrives. Hybrid farms follow the [SharePoint Server](microsoft-sharepoint-server.html) emergency path. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Keep the OneDrive sync app current.** Rings: Insiders, Production (default), Deferred; Deferred installs automatically after 60 days. See [Intune and ConfigMgr endpoint patching](patch-endpoints.html). (E8: patch applications)
- **Confirm nothing still depends on SharePoint Add-ins or Azure ACS.** Both retired in SharePoint Online on 2 Apr 2026; rebuild remaining integrations with Microsoft Entra ID app registrations.
- **Patch hybrid SharePoint Server farms monthly.** See [SharePoint Server](microsoft-sharepoint-server.html).
:::

## Harden

### Admin access

::: checklist
- **Make SharePoint admin roles eligible, not permanent (Microsoft Entra Privileged Identity Management, Entra ID P2).** SharePoint Administrator and SharePoint Advanced Management Administrator (can remove permissions from content at scale). (E8: restrict administrative privileges)
- **Control who can invite guests (Microsoft Entra external collaboration settings).** Always applies to site sharing; to file and folder sharing when Entra B2B integration is on. Review with SharePoint's sharing settings.
- **Restrict who can create sites (SharePoint Advanced Management Plan 1 add-on).** OneDrive and SharePoint site creation limited to security groups; restrict which non-Microsoft apps can create sites. Needs the Plan 1 add-on even if you get other SharePoint Advanced Management features with Copilot.
:::

### Sharing

::: checklist
- **Limit external sharing to Existing guests or Only people in your organization.** **Policies > Sharing**, both SharePoint and OneDrive (SCuBA MS.SHAREPOINT.1.1 and 1.2). `Set-SPOTenant -SharingCapability ExistingExternalUserSharingOnly -OneDriveSharingCapability ExistingExternalUserSharingOnly` (or `Disabled`). **New and existing guests** only on individual sites that need it.
- **Default links: Specific people, View.** **File and folder links** (SCuBA MS.SHAREPOINT.2.1 and 2.2). `Set-SPOTenant -DefaultSharingLinkType Direct -DefaultLinkPermission View`.
- **If you allow Anyone links, make them expire within 30 days and view only.** Advanced settings for Anyone links (SCuBA MS.SHAREPOINT.3.1 and 3.2). `Set-SPOTenant -RequireAnonymousLinksExpireInDays 30 -FileAnonymousLinkType View -FolderAnonymousLinkType View`. Unmanaged-device policies don't apply to Anyone links: turn Anyone links off on sites that use those policies.
- **Limit external sharing to approved domains or security groups.** **Limit external sharing by domain**; **Allow only users in specific security groups to share externally** (SCuBA MS.SHAREPOINT.1.3).
- **Expire guest access; make verification-code users reauthenticate within 30 days.** **Guest access to a site or OneDrive will expire automatically after this many days**; **People who use a verification code must reauthenticate after this many days** = 30 or less (SCuBA MS.SHAREPOINT.3.3). `Set-SPOTenant -ExternalUserExpirationRequired $true -ExternalUserExpireInDays <days> -EmailAttestationRequired $true -EmailAttestationReAuthDays 30`. With Microsoft Entra B2B integration, the Entra one-time passcode setting applies instead.
:::

### Configuration

::: checklist
- **Limit or block access from unmanaged devices (Microsoft Entra Conditional Access, Entra ID P1).** **Access control > Unmanaged devices** > **Allow limited, web-only access** (browser only; no download, print or sync) or **Block access**. `Set-SPOTenant -ConditionalAccessPolicy AllowLimitedAccess` (or `BlockAccess`). Unmanaged = not hybrid joined and not compliant in Intune.
- **Block apps that don't use modern authentication.** **Access control** > **Apps that don't use modern authentication** > **Block access** (`Set-SPOTenant -LegacyAuthProtocolsEnabled $false`); otherwise they bypass device-based policies. Legacy IDCRL sign-in blocked for SharePoint and OneDrive since 1 May 2026: move remaining scripts and apps to OAuth.
- **Allow OneDrive sync only on managed devices.** Domain-joined PCs: **Allow syncing only on computers joined to specific domains** with your AD domain GUIDs. Microsoft Entra-joined only: Conditional Access requiring a compliant device; see [Intune](microsoft-intune.html).
- **Apply sensitivity labels to sensitive sites and teams (Microsoft Purview).** Container labels set privacy, guest access, external sharing and unmanaged-device access per site. Enable label support for groups and sites in Microsoft Entra first. Labels can let site owners change sharing: configure only options you want owners to control.
- **Reduce oversharing before you roll out Microsoft Copilot (SharePoint Advanced Management).** Restricted content discovery keeps high-risk sites out of Copilot and organisation-wide search; restricted access control limits a site to named groups.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy SharePoint Advanced Management change history reports (Microsoft Copilot licence or SharePoint Advanced Management Plan 1).** Shows who changed which organisation settings (sharing, access control, unmanaged devices, sync) and site settings, over up to 180 days: **Reports > Change history > Create report** > **Organization settings**; download the CSV and compare it with your baseline. Needs audit logging on. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Re-run ScubaGear against the SharePoint baseline on a set schedule and after changes.** `Invoke-SCuBA -ProductNames sharepoint`; set and record a target for each failure. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Alert on unusual external sharing (Defender portal alert policies, E5 or Defender for Office 365 Plan 2).** Keep the default **Unusual volume of external file sharing** policy on and route it to the security team: **Email & collaboration > Policies & rules > Alert policy**.
- **Give every accepted ScubaGear exception an owner and an expiry date (ScubaGear `OmitPolicy`).** In the YAML config: `Rationale` (name the owner) and `Expiration` (yyyy-mm-dd); omitted policies show grey, and are assessed again after the expiry date.
:::

## Validate

::: checklist
- **Run data access governance reports to find overshared sites (SharePoint Advanced Management).** Permission state, sharing links and "Everyone except external users" reports. Start site access reviews so site owners fix findings.
- **Search the audit log for sharing and access activity (Microsoft Purview Audit).** Watch for spikes in Anyone links or external sharing from one account.
- **Act on sensitivity label mismatch alerts.** **Detected document sensitivity mismatch**: an upload labelled higher-priority than the site's label.
- **Find and clean up inactive sites (SharePoint Advanced Management).** Inactive site policies notify owners; forgotten content stays reachable by Copilot and search.
- **Re-validate the security posture on a schedule (ScubaGear, SharePoint Online PowerShell).** Confirm tenant sharing settings still match your baseline (`Get-SPOTenant | Format-List SharingCapability,OneDriveSharingCapability,DefaultSharingLinkType,RequireAnonymousLinksExpireInDays`) and compare each ScubaGear run with the last (`Invoke-SCuBADiff`); set and record a target; track the trend. See [Vulnerability management as a service](validate-vmaas.html).
- **Test restoring a site and a OneDrive (Microsoft 365 Backup, pay-as-you-go).** Restores are free. See [Backup, restore and DR testing](validate-backup-dr.html).
:::

::: sources
**Sources:** [CISA M365 Secure Configuration Baseline for SharePoint Online and OneDrive](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/sharepoint.md) · [Manage sharing settings for SharePoint and OneDrive in Microsoft 365](https://learn.microsoft.com/en-us/sharepoint/turn-external-sharing-on-or-off) · [Control access from unmanaged devices](https://learn.microsoft.com/en-us/sharepoint/control-access-from-unmanaged-devices) · [Allow syncing only on computers joined to specific domains](https://learn.microsoft.com/en-us/sharepoint/allow-syncing-only-on-specific-domains) · [Use sensitivity labels to protect collaborative workspaces (groups and sites)](https://learn.microsoft.com/en-us/purview/sensitivity-labels-teams-groups-sites) · [SharePoint Advanced Management overview](https://learn.microsoft.com/en-us/sharepoint/advanced-management) · [Prerequisites for SharePoint Advanced Management](https://learn.microsoft.com/en-us/sharepoint/sharepoint-advanced-management-prerequisites) · [Secure & Governed Data Foundation for Microsoft Copilot - Foundational Deployment Guidance](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-blueprint-oversharing) · [Migrating from IDCRL authentication to modern authentication in SharePoint](https://devblogs.microsoft.com/microsoft365dev/migrating-from-idcrl-authentication-to-modern-authentication-in-sharepoint/)
· [Get-SPOSite](https://learn.microsoft.com/en-us/powershell/module/sharepoint-online/get-sposite) · [Message center in Microsoft 365](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/message-center) · [The OneDrive sync app update process](https://learn.microsoft.com/en-us/sharepoint/sync-client-update-process) · [SharePoint Add-In retirement in Microsoft 365](https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/retirement-announcement-for-add-ins) · [Azure ACS retirement in Microsoft 365](https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/retirement-announcement-for-azure-acs) · [ScubaGear parameters](https://github.com/cisagov/ScubaGear/blob/main/docs/configuration/parameters.md) · [Microsoft 365 Backup overview](https://learn.microsoft.com/en-us/microsoft-365/backup/backup-overview)
· [Overview of cloud update in the Microsoft 365 Apps admin center](https://learn.microsoft.com/en-us/microsoft-365-apps/admin-center/cloud-update) · [Requirements for cloud update](https://learn.microsoft.com/en-us/microsoft-365-apps/admin-center/cloud-update-requirements) · [Configure rollout waves and update deadline (cloud update)](https://learn.microsoft.com/en-us/microsoft-365-apps/admin-center/cloud-update-waves-deadline) · [Guidelines for system management (ISM December 2026, ASD)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management)
· [Create change history reports](https://learn.microsoft.com/en-us/sharepoint/change-history-report) · [SharePoint Advanced Management features in Microsoft Copilot licenses](https://learn.microsoft.com/en-us/sharepoint/sharepoint-advanced-management-features-copilot-license) · [Alert policies in the Microsoft Defender portal](https://learn.microsoft.com/en-us/defender-xdr/alert-policies) · [ScubaGear configuration file (CISA)](https://github.com/cisagov/ScubaGear/blob/main/docs/configuration/configuration.md) · [Invoke-SCuBADiff (CISA)](https://github.com/cisagov/ScubaGear/blob/main/docs/execution/diff.md)
:::
