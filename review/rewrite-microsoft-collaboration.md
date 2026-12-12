# Rewrite log: Microsoft collaboration product pages (2026-12-12)

Condensed into the December 2026 one-line format (pilot: cisco-catalyst-standalone.md). Front matter unchanged. All `::: sources` links unchanged. All internal links (current-threats-microsoft.html#collaboration, microsoft-*.html) kept. No `::: note` boxes existed in these five files. Originals backed up for this session at /tmp/claude-1000/s/042437175325/scratchpad/orig/ (scratchpad, not durable).

Mechanical checks run after the rewrite: every original link target and every original inline-code value is still present; control counts below.

## Per file

| File | Before | After | Merged | Removed |
|---|---|---|---|---|
| microsoft-exchange-server.md | 23 | 23 | none | none |
| microsoft-exchange-online.md | 17 | 17 | none | none |
| microsoft-sharepoint-server.md | 14 | 14 | none | none |
| microsoft-sharepoint-online.md | 17 | 17 | none | none |
| microsoft-teams.md | 21 | 21 | none | none |
| **Total** | **92** | **92** | | |

Other changes:
- Group headings renamed: Patch / Admin access / Hardening / Monitoring. Pages without a patch step use topic groups:
  - Exchange Online: "Retire legacy access" → **Legacy access**.
  - SharePoint Online: "Set the sharing baseline" → **Sharing**.
  - Teams: "Control external access" → **External access**; "Lock down administration and apps" → **Admin access and apps**; "Harden meetings and calling" → **Meetings and calling**; "Secure Teams Rooms and devices" → **Teams Rooms**.
- Warnings now open with an action ("Replace Exchange 2016 and 2019", "Replace SharePoint Server 2016 and 2019"), as in the Cisco pilot. Dates and facts are unchanged.
- Exchange Online scope line: I dropped the duplicate pointer to Defender for Office 365. The "Apply the Defender for Office 365 policies" control still carries the link.
- "CISA SCuBA MS.x.y" shortened to "SCuBA MS.x.y" in controls. Each scope line still names the CISA SCuBA baseline.
- Removed "why" sentences, for example: EDR "catches post-exploitation activity"; HSTS "forces browsers to use HTTPS"; Teams dial-out "limits the bill if an account is misused"; EM "doesn't replace security updates" (kept, shortened, because it affects action).

## Added items (need expert review): 13

| # | File | Added | Evidence |
|---|---|---|---|
| 1 | exchange-server | `Set-OrganizationConfig -MitigationsEnabled $true` (EM control) | learn.microsoft.com Exchange EM Service page (in sources): org-level `Set-OrganizationConfig -MitigationsEnabled`, default `$true` |
| 2 | exchange-server | Download Domains: "CNAME and certificate name first, then `Set-OwaVirtualDirectory <vdir> -InternalDownloadHostName <host> -ExternalDownloadHostName <host>` and `Set-OrganizationConfig -EnableDownloadDomains $true`" | https://learn.microsoft.com/en-us/exchange/plan-and-deploy/post-installation-tasks/security-best-practices/exchange-download-domains (steps 1 to 4). That page also requires restarting W3SVC and WAS; not added. **This source isn't in the page's sources block; consider adding it.** |
| 3 | exchange-online | `Set-HostedOutboundSpamFilterPolicy <policy> -AutoForwardingMode Off` | learn.microsoft.com Set-HostedOutboundSpamFilterPolicy: accepted values Automatic, Off, On; Off = forwarding disabled with NDR |
| 4 | exchange-online | `Get-SharingPolicy \| Format-List Name,Domains,Enabled` | From my own knowledge (standard EXO cmdlet; the Domains property holds the per-domain sharing actions). Not fetched. |
| 5 | sharepoint-online | `Set-SPOTenant -SharingCapability ExistingExternalUserSharingOnly -OneDriveSharingCapability ExistingExternalUserSharingOnly` (or `Disabled`) | learn.microsoft.com Set-SPOTenant: valid values ExternalUserAndGuestSharing, Disabled, ExternalUserSharingOnly, ExistingExternalUserSharingOnly |
| 6 | sharepoint-online | `Set-SPOTenant -DefaultSharingLinkType Direct -DefaultLinkPermission View` | Set-SPOTenant: Direct = Specific people; DefaultLinkPermission View/Edit |
| 7 | sharepoint-online | `Set-SPOTenant -RequireAnonymousLinksExpireInDays 30 -FileAnonymousLinkType View -FolderAnonymousLinkType View` | Set-SPOTenant parameter reference (0 to 730 days; View/Edit; View/ViewUpload/Edit) |
| 8 | sharepoint-online | `Set-SPOTenant -ExternalUserExpirationRequired $true -ExternalUserExpireInDays <days> -EmailAttestationRequired $true -EmailAttestationReAuthDays 30` | Set-SPOTenant parameter reference (ExternalUserExpireInDays 30 to 730; EmailAttestationReAuthDays 1 to 365). That these map to the two admin centre settings is my own knowledge. |
| 9 | sharepoint-online | `Set-SPOTenant -ConditionalAccessPolicy AllowLimitedAccess` (or `BlockAccess`) | Set-SPOTenant: values AllowFullAccess, AllowLimitedAccess, BlockAccess; references the unmanaged-devices doc |
| 10 | sharepoint-online | `Set-SPOTenant -LegacyAuthProtocolsEnabled $false` | Set-SPOTenant: $False blocks non-modern auth (FBA, IDCRL); can take up to 24 hours. That it maps to the admin centre setting "Apps that don't use modern authentication" is my own knowledge. |
| 11 | teams | `Set-CsTenantFederationConfiguration -AllowTeamsConsumer $false` / `-AllowTeamsConsumerInbound $false` | learn.microsoft.com Set-CsTenantFederationConfiguration (page updated 2026-12-10), parameter descriptions and Example 10 |
| 12 | teams | `Set-CsTenantFederationConfiguration -ExternalAccessWithTrialTenants Blocked` | Same page: values Allowed/Blocked; Example 12 says the default is Blocked |
| 13 | teams | `Set-CsTenantFederationConfiguration -SecurityTeamAllowBlockListDelegation Enabled` | Same page, Example 17: lets the security operations team edit blocked domains and users from Defender for Office 365 (default Disabled). That this is the same feature as the admin centre toggle "Allow my security team to manage blocked domains" is my inference from the description. |

## Possible issues in the original (flagged, not changed)

1. **exchange-server, Client Access Rules: "the first rule can take up to 24 hours to apply".** I'm not sure this applies on-premises; the figure may come from the Exchange Online version of the article. Check it against "Client Access Rules in Exchange 2019".
2. **teams, "Allow my security team to manage blocked domains (in public preview)".** The Set-CsTenantFederationConfiguration reference (updated 10 Dec 2026) documents `SecurityTeamAllowBlockListDelegation` with no preview label. The feature may now be GA; check.
3. **teams, "Teams and Skype for Business users in external organizations".** Skype for Business Online is retired, so the admin centre label may have changed. I didn't check this.
4. **exchange-server, "Request body scanning is on by default from the August 2025 security updates" (AMSI).** I can't confirm the exact SU from memory. Spot-check it against "AMSI integration with Exchange Server".
5. **sharepoint-server, "AMSI ... can't be turned off from the September 2025 PU".** This is a strong claim and I didn't verify it. Spot-check it against "Configure AMSI integration with SharePoint Server".
6. **sharepoint-server sources.** One link title contains a CVE number (MSRC customer guidance). It is only in the sources block, not the checklist, so I left it as is.
