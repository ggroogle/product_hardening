---
title: Copilot data access review
pillar: prioritise
order: 4
practices: collaboration, security
vendors: microsoft
service: Copilot data access review
---

Find and fix overshared SharePoint and OneDrive content before Microsoft 365 Copilot surfaces it. Copilot shows each user only what they can already open.

## Own it

::: checklist
- **Give the review to a SharePoint Advanced Management Administrator.** The role can see site metadata across the tenant and remove permissions at scale. Make it eligible, not permanent.
- **Have site owners fix their own sites through site access reviews.** Admins can't see file-level detail for compliance reasons; site owners can.
- **Check what your licences unlock.** One assigned Microsoft Copilot licence turns on SharePoint Advanced Management's Copilot features. Restricted site creation needs the Plan 1 add-on. Copilot DLP for sensitivity labels needs E5.
:::

## Cadence and triggers

::: checklist
- **Review before the first Copilot licences are assigned, and again before each new group of users.** Restricted Content Discovery lists phased Copilot rollouts as a use case.
- **Run the site permissions snapshot report quarterly (SharePoint Advanced Management).** This is your baseline of who can reach what.
- **Run the sharing links and "Everyone except external users" (EEEU) activity reports monthly.** They cover the last 28 days. Without SharePoint Advanced Management, turn on data collection first. It pauses if no report is run for 3 months.
- **Check the weekly data risk assessment (Microsoft Purview DSPM).** **DSPM** > **Discover** > **Data risk assessments**. Runs weekly on the top 100 SharePoint sites by usage; first results after 4 days. Replaces DSPM for AI (classic).
:::

## Do it

::: checklist
- **Find the sites with the broadest access.** SharePoint admin center > **Reports** > **Data access governance** > **Site permissions across your organization**: EEEU, guests, thousands of users. If reports fail, clear **Display concealed user, group, and site names in all reports** in the Microsoft 365 admin center.
- **List every item shared with "Everyone except external users" or "Everyone".** **Sites and files shared via special SharePoint groups** report. Clean up by script instead of waiting on site owners.
- **Send site access reviews for overshared sites.** Up to 100 sites at once from the report, or more with PowerShell; up to 1,000 a month from the site permissions report. Track them under **My review requests**.
- **Hide high-risk sites from Copilot while they're reviewed (Restricted Content Discovery).** `Set-SPOSite -Identity <site-url> -RestrictContentOrgWideSearch $true`. It's temporary and doesn't change permissions. Not available for OneDrive. Sites over 500,000 items can take more than a week.
- **Limit sites that must stay with one team (restricted access control).** `Set-SPOTenant -EnableRestrictedAccessControl $true`, then `Set-SPOSite -Identity <site-url> -RestrictedAccessControl $true` with up to 10 groups. Search and Copilot honour it.
- **Don't start using Restricted SharePoint Search.** It is retiring; new enablement has been blocked since 31 July 2026. If it's on, move to Restricted Content Discovery and turn it off.
- **Stop Copilot processing labelled content (Microsoft Purview DLP, E5).** Custom policy, location **Microsoft Copilot, Copilot Chat, and Copilot Cowork**, condition **Content contains** > **Sensitivity labels**. Run it in simulation first. Changes take up to four hours.
- **Label sensitive content (Microsoft Purview).** Copilot honours the usage rights of label encryption. The assessment's **Protect** tab creates auto-labelling policies for unlabelled sensitive files.
:::

## Prove it

::: checklist
- **Get every site access review completed.** Status and owner comments are under **My review requests**. Chase reviews still pending.
- **Show broad access falling each quarter.** Compare EEEU, guest and large-group counts between snapshot reports.
- **Give every Restricted Content Discovery site an end date.** `Start-SPORestrictedContentDiscoverabilityReport` lists them. RCD and restricted access control changes appear in the Purview audit log.
- **Move Copilot DLP policies from simulation to enforcement.** Check matches in Activity explorer first.
:::

## Product checklists

- [SharePoint Online and OneDrive](microsoft-sharepoint-online.html#harden) — Sharing defaults and admin roles to fix first
- [SharePoint Online and OneDrive](microsoft-sharepoint-online.html#validate) — Data access governance reports and inactive sites
- [Microsoft Purview](microsoft-purview.html#harden) — Turn on file labels, start DLP in simulation
- [Microsoft Teams](microsoft-teams.html#harden) — Guest and external access settings
- [Exchange, SharePoint and M365 review](discover-m365-review.html) — Tenant-wide oversharing, forwarding and legacy sign-ins

::: sources
**Sources:** [Data, Privacy, and Security for Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/plan/microsoft-365-copilot-privacy) · [Secure & Governed Data Foundation for Microsoft Copilot - Foundational Deployment Guidance](https://learn.microsoft.com/en-us/copilot/plan/secure-govern-copilot-foundational-deployment-guidance) · [Prerequisites for SharePoint Advanced Management](https://learn.microsoft.com/en-us/sharepoint/sharepoint-advanced-management-prerequisites) · [Data access governance reports for SharePoint sites](https://learn.microsoft.com/en-us/sharepoint/data-access-governance-reports) · [Sites and files shared via special SharePoint groups report](https://learn.microsoft.com/en-us/sharepoint/data-access-governance-detailed-eeeu-everyone-permissions-report) · [Initiate site access reviews for Data access governance reports](https://learn.microsoft.com/en-us/sharepoint/site-access-review) · [Restrict discovery of SharePoint sites and content](https://learn.microsoft.com/en-us/sharepoint/restricted-content-discovery) · [Restrict SharePoint site access with Microsoft 365 groups and Microsoft Entra security groups](https://learn.microsoft.com/en-us/sharepoint/restricted-access-control) · [Restricted SharePoint Search](https://learn.microsoft.com/en-us/sharepoint/restricted-sharepoint-search) · [Learn about Microsoft Purview Data Security Posture Management (DSPM)](https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about) · [Prevent oversharing with data risk assessments from Microsoft Purview Data Security Posture Management](https://learn.microsoft.com/en-us/purview/data-security-posture-management-oversharing) · [Microsoft Purview DLP for Microsoft 365 Copilot and Cowork](https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-location-learn-about) · [What you need to use Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/plan/copilot-license-options)
:::
