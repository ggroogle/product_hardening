# Verify log: pass 2 (Patch platform + rapid response; Drift and posture), Microsoft identity and SecOps pages

Date: 15 December 2026. Scope: added and changed lines in 11 pages in `guide/content/products/` (microsoft-active-directory, -ad-cs, -ad-fs, -entra-connect, -entra-id, -defender-xdr, -defender-endpoint, -defender-office, -defender-identity, -sentinel, -purview), checked against the pass-2 diffs and the two writer logs (`write-patch-platform-…`, `write-posture-…`). Pages were fetched live on 15 Dec 2026. cyber.gov.au pages were fetched with curl because WebFetch is blocked. build.py was not run.

## Summary

- **Claims checked:** about 95 (platform names, licences, GA/preview status, paths, cmdlets, intervals, ISM/E8 figures, alert and assessment names, third-party status, merges).
- **Errors fixed:** 9 factual or accuracy fixes and 8 duplicate or merge-loss fixes, across all 11 files.
- **Left for a human:** 6 items (end of this log).

## Key checks: all confirmed

| Claim | Result | Evidence |
|---|---|---|
| Tenant Governance configuration monitors exist; built on the Tenant Configuration Management APIs, which are **generally available**. Templates, deployments and cross-tenant monitors are preview. The home-tenant monitors used in the guide are not marked preview | Confirmed | https://learn.microsoft.com/en-us/entra/id-governance/tenant-governance/configuration-management (13 Nov 2026) |
| Monitors run every six hours (default; fixed GMT slots) | Confirmed | https://learn.microsoft.com/en-us/graph/api/resources/configurationmonitor?view=graph-rest-1.0 ; https://learn.microsoft.com/en-us/entra/id-governance/tenant-governance/overview ("each monitor runs at six-hour intervals") |
| Licence: Entra ID P1 or P2 gives 30 monitors and 800 resources per tenant per day; Free gives none | Confirmed | https://learn.microsoft.com/en-us/entra/id-governance/tenant-governance/licensing (8 Dec 2026) |
| UTCM Exchange resources `antiPhishPolicy`, `hostedContentFilterPolicy`, `hostedOutboundSpamFilterPolicy`, `malwareFilterPolicy`, `dkimSigningConfig`, plus `safeLinksPolicy` and `safeAttachmentPolicy`; Security and Compliance resources `dlpCompliancePolicy`, `labelPolicy`, `protectionAlert`; none marked preview | Confirmed (full page headings parsed) | https://learn.microsoft.com/en-us/graph/utcm-exchange-resources ; https://learn.microsoft.com/en-us/graph/utcm-securityandcompliance-resources |
| MDE SDP channels: **Validation Channel** (1% or less), **Release Channel - Early / - Fast / - Broad**, **Delayed Channel** (about 48 h after Broad; critical infrastructure); preview; select before May 2027; existing policies map across | Confirmed | https://learn.microsoft.com/en-us/defender-endpoint/manage-gradual-rollout (10 Dec 2026) |
| MDI posture assessments are in Secure Score **Recommended actions** (filter Identity); need an MDI licence; scores and statuses update every 24 h; CA assessments need a sensor on AD CS; hybrid assessments need a sensor on Entra Connect | Confirmed | https://learn.microsoft.com/en-us/defender-for-identity/security-assessment (17 Nov 2026) |
| Certificate assessments: ESC1 (Preview), ESC2, ESC3, ESC4 for all; ESC6 (Preview), ESC7, ESC8, ESC11, ESC15 need a sensor on AD CS | Confirmed | https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates |
| Hybrid assessments: MSOL_ and AZUREADSSOACC passwords over 90 days; unnecessary replication rights; Domain or Enterprise Admin connector account; unsafe permissions | Confirmed | https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/hybrid-security |
| *Unmonitored domain controllers / ADCS / ADFS / Microsoft Entra Connect servers*; the last three need MDE to detect the role | Confirmed | https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/identity-infrastructure |
| Configuration analyzer: path **Email & collaboration** > **Policies & rules** > **Threat policies** > **Configuration analyzer**. Compares anti-spam, anti-malware and anti-phishing for all cloud mailboxes, plus Safe Links, Safe Attachments and impersonation with Defender for Office 365. Also checks DKIM and Outlook external tagging. Tabs: **Standard recommendations**, **Strict recommendations**, **Configuration drift analysis and history** (90 days; unified auditing needed). CSV export | Confirmed | https://learn.microsoft.com/en-us/defender-office-365/configuration-analyzer-for-security-policies (5 Dec 2026) |
| AUM for Arc servers is billed per server per month. No charge with ESU enabled by Arc, Defender for Servers Plan 2, SA or Windows Server subscription licences, or Windows Server pay-as-you-go enabled by Arc. 24-hour periodic assessment; one-time update; Patch Tuesday schedules; dynamic scope; can use WSUS as the source; Windows 10/11 → Microsoft recommends Intune | Confirmed. The guide's list omits ESU, which is acceptable | https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq (29 Nov 2026) |
| Hotpatch for Arc-connected WS2025 Standard/Datacenter is "now available at no extra cost". Planned and unplanned (zero-day) baselines need a restart. No automatic rollback (uninstall, then reinstall the last baseline). AUM orchestrates it | Confirmed | https://learn.microsoft.com/en-us/windows-server/get-started/hotpatch |
| Arc Tier 0 guidance (DC, CA): dedicated subscription, extension allowlist, `azcmagent config set extensions.allowlist` | Confirmed | https://learn.microsoft.com/en-us/azure/azure-arc/servers/security-overview |
| WSUS is no longer actively developed and is removed from Windows Server 2028 (preview); still supported on earlier releases | Confirmed | https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server (20 Nov 2026) |
| CM manual deployment with **Installation deadline: As soon as possible** | Confirmed | https://learn.microsoft.com/en-us/intune/configmgr/sum/deploy-use/manually-deploy-software-updates |
| Intune expedite: Intune Plan 1 plus a Windows licence with the Autopatch entitlement | Confirmed | https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-quality-updates |
| Autopatch covers Windows, M365 Apps, Edge and Teams; Business Premium, A3+, E3+, F3; "aims to keep at least 90%" of devices on a supported MEC version | Confirmed (wording tightened, see below) | https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/overview/windows-autopatch-overview |
| Security settings management covers non-enrolled devices and servers (WS2012 R2+, DCs); needs an MDE licence, not Defender for Servers alone; **Defender Update controls** profile supported | Confirmed | https://learn.microsoft.com/en-us/intune/device-security/microsoft-defender/security-settings-management (4 Dec 2026) |
| KB4052623 platform, KB5005292 EDR sensor, N-2 support, `MpCmdRun.exe -RevertPlatform` | Confirmed | https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-updates |
| Isolation is in MDE Plan 1 and Plan 2 | Confirmed | https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts |
| Attack disruption needs one of the qualifying subscriptions (M365 E5, MDE P2, MDO P2 and others), and each Defender product deployed for its own actions | Confirmed (writer's fix is correct) | https://learn.microsoft.com/en-us/defender-xdr/configure-attack-disruption (5 Dec 2026) |
| Threat analytics needs any Defender licence except MDE P1 | Confirmed (writer's fix is correct) | https://learn.microsoft.com/en-us/defender-xdr/threat-analytics |
| Exposure Management licence; **Set target score** needs Exposure Management (manage) and access to all device groups | Confirmed (licence wording fixed, see below) | https://learn.microsoft.com/en-us/security-exposure-management/prerequisites |
| MDVM baselines: Standalone or the add-on; CIS/STIG; "only support GPO configurations and not … (Intune)"; Exceptions with justification and duration; `DeviceBaselineComplianceAssessment` | Confirmed | https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-security-baselines |
| **Reports** > **Device health and compliance** > **Microsoft Defender Antivirus health** tab (mode, engine, platform, intelligence versions) | Confirmed | https://learn.microsoft.com/en-us/defender-endpoint/device-health-reports |
| Entra Connect auto upgrade: Express/LocalDB, LocalDB < 8 GB, TLS 1.2, health upload on, `Get-ADSyncAutoUpgrade -Detail`, randomised start, not every release offered | Confirmed | https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-install-automatic-upgrade (8 Dec 2026) |
| Connect Health for AD FS: Entra ID P1 or P2; agents on AD FS and WAP. Best-practices page: "the most important security recommendation … a means in place to keep your AD FS and WAP servers current"; Connect Health "includes monitors and alerts that trigger if an AD FS or WAP machine is missing one of the important updates" | Confirmed (resolves the writer's open question) | https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-health-adfs ; https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/deployment/best-practices-securing-ad-fs |
| Password Protection proxy: auto-upgrade on by default, "We recommend that the automatic upgrade setting always is enabled". DC agent: upgrade with the new MSI; "A reboot is always required". Version cmdlets exist | Confirmed | https://learn.microsoft.com/en-us/entra/identity/authentication/howto-password-ban-bad-on-premises-deploy |
| Private network connectors: updater service; not all releases auto-update; reinstall if the updater is missing | Confirmed | https://learn.microsoft.com/en-us/entra/global-secure-access/concept-connectors |
| Entra recommendations analysed daily; email notifications are preview; with PIM, only active role holders get them | Confirmed | https://learn.microsoft.com/en-us/entra/identity/monitoring-health/overview-recommendations (7 Dec 2026) |
| CA exclusion access reviews need P2, ID Governance or EMS E5 | Confirmed | https://learn.microsoft.com/en-us/entra/id-governance/conditional-access-exclusion |
| MDI alerts: classic *Suspicious additions to sensitive groups*, *Suspicious modification of domain AdminSdHolder*, *Group Policy Tampering* (disables Defender AV), *Suspected AD FS DKM key read*, *Suspicious modification of the trust relationship of AD FS server*, *Suspicious modifications to the AD CS security permissions/settings*; XDR *Suspicious Certificate Authority (CA) certificate and private key theft*, *Suspicious Entra Connect account authentication*, *Suspicious user configuration change activity from Entra ID sync application*, *Sync account risky sign-in to an uncommon app* | All names confirmed. The external IDs in the writer's log (2024, 2430, 2440, 2413, 2420) don't match the page (2010, 2421, 2438, 2006, 2435, 2432). The IDs aren't on the site, so no content change | https://learn.microsoft.com/en-us/defender-for-identity/alerts-mdi-classic ; https://learn.microsoft.com/en-us/defender-for-identity/alerts-xdr |
| MDI v2.x sensors check every few minutes, update one at a time; Delayed update = 72 h; v3.x updates through Windows Update with no per-sensor delay; **Sensor outdated (v2)/(v3)**; notifications support v2.x only; Excluded entities vs alert tuning rules | Confirmed | https://learn.microsoft.com/en-us/defender-for-identity/sensor-settings ; https://learn.microsoft.com/en-us/defender-for-identity/health-alerts ; https://learn.microsoft.com/en-us/defender-for-identity/notifications ; https://learn.microsoft.com/en-us/defender-for-identity/alerts-overview |
| AMA: install by Azure Policy; Arc needed off Azure; automatic extension upgrade "take[s] weeks"; manual upgrade if urgent; "Only agents released in the past year are supported" | Confirmed | https://learn.microsoft.com/en-us/azure/azure-monitor/agents/azure-monitor-agent-manage |
| Content hub **Updates** count, bulk **Install/Update**, standalone content auto-updates, created content "remains untouched"; Sentinel leaves the Azure portal after 31 Mar 2027 | Confirmed | https://learn.microsoft.com/en-us/azure/sentinel/sentinel-solutions-deploy |
| `SentinelHealth` free, `SentinelAudit` billable; `_SentinelHealth()`/`_SentinelAudit()`; health-drift notifications | Confirmed | https://learn.microsoft.com/en-us/azure/sentinel/health-audit |
| Automation rule expiration date disables the rule; the Incidents page suggests one for suppression rules | Confirmed | https://learn.microsoft.com/en-us/azure/sentinel/automate-incident-handling-with-automation-rules |
| SOC optimization recalculated every 24 h; threat-based coverage High/Medium/Low | Confirmed | https://learn.microsoft.com/en-us/azure/sentinel/soc-optimization/soc-optimization-access |
| Compliance Manager: automated testing (built-in, Secure Score, Defender for Cloud), on by default, about 7 days; **Policies**/**Alerts** for score changes; **Reports** up to 6 months; Office 365 or Microsoft 365 | Confirmed (licence wording fixed) | https://learn.microsoft.com/en-us/purview/compliance-manager-setup (8 Dec 2026) |
| Endpoint DLP: anti-malware client 4.18.2110+ (KB4052623), N-2; supported, current M365 Apps; onboarding shared with MDE; Intune/CM/GP/script | Confirmed | https://learn.microsoft.com/en-us/purview/device-onboarding-overview |
| Secure Score statuses include **Risk accepted** | Confirmed | https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score-improvement-actions |
| ASD names PingCastle ("provides an Active Directory security report") and Purple Knight under tools for understanding AD. It names PSPKIAudit ("can identify if AD CS CAs have the ESC1-ESC8 vulnerabilities") and Certify as open-source tools, alongside the built-in certmgr.msc and certutil | Confirmed (last reviewed 15 Sep 2026) | https://www.cyber.gov.au/business-government/detecting-responding-to-threats/detecting-and-mitigating-active-directory-compromises |

### ISM December 2026 (ISM-2183 to ISM-2190)

Source: https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management (curl).

- **ISM-2183:** "When exploitation of a vulnerability against an organisation is detected or reasonably suspected, temporary mitigation is applied within one hour, with permanent remediation applied within 24 hours."
- **ISM-2184:** investigate potentially affected systems for indicators of compromise.
- **ISM-2185:** working exploit, internet-facing or online service: 4 h / 24 h.
- **ISM-2186:** working exploit, other assets: 24 h / 48 h.
- **ISM-2187:** critical with no known exploit, internet-facing: 4 h / 48 h.
- **ISM-2188:** critical, other assets: 7 days.
- **ISM-2189:** non-critical, internet-facing: 7 days.
- **ISM-2190:** non-critical, other assets: two weeks.

The figures 1 h and 24 h are right, but "when exploited" over-reaches. ISM-2183 applies only when exploitation *against your organisation* is detected or suspected. A flaw exploited elsewhere falls under ISM-2185 and ISM-2186 (4 h or 24 h mitigation). Fixed on all 11 pages.

## Fixes (before → after)

1. **All 11 files, "hours" item (ISM accuracy).**
   - Before: "ISM: mitigate within 1 hour, remediate within 24 hours when exploited."
   - After: "ISM: mitigate within 1 hour, remediate within 24 hours when exploitation against you is detected or suspected." (ISM-2183)
2. **microsoft-ad-fs, "hours" item.**
   - Before: "ISM mitigation within 4 hours when a working exploit exists".
   - After: "ISM mitigation within 4 hours and remediation within 24 hours when a working exploit exists" (ISM-2185; the 24-hour remediation was missing).
   - Also restored two things lost in the merge of *Keep AD FS and WAP servers current* and *Pre-approve an emergency change for WAP fixes*: the [Current threats](current-threats-microsoft.html#cybersecurity) link and "(E8: patch operating systems)".
3. **microsoft-ad-fs, Patch platform item.**
   - Before: "Microsoft's most important AD FS recommendation is a means to keep AD FS and WAP current; Connect Health alerts…" (garbled).
   - After: "…security recommendation is having a means to keep AD FS and WAP current, and it recommends Connect Health to monitor this: it alerts…". This states Microsoft's actual recommendation (best-practices page).
4. **microsoft-active-directory, Validate (third-party rule).**
   - Before: "(Defender for Identity; PingCastle or Purple Knight)… with a tool ASD lists".
   - After: "(Defender for Identity)… re-run Policy Analyzer against the Microsoft baseline, or an Active Directory security report such as PingCastle or Purple Knight (third-party, named by ASD)".
   - The tools are out of the bold product bracket, marked third-party, and the control can be done with Microsoft tools alone.
5. **microsoft-ad-cs, Validate (third-party rule).**
   - Before: "(Defender for Identity; PSPKIAudit)… re-run PSPKIAudit, which ASD cites".
   - After: "(Defender for Identity)… re-review templates with `certutil -CATemplates`, or run PSPKIAudit (third-party, named by ASD for finding ESC1–ESC8)". ASD itself names certutil as the built-in method.
   - Sources: "(cited by ASD)" → "(third-party, named by ASD)".
6. **microsoft-defender-xdr, Drift platform.**
   - Licence: "(Microsoft 365 E5 or Defender suite)" → "(Microsoft 365 E5, Defender suite or another qualifying licence)". The prerequisites page also lists E3 with certain add-ons and other qualifying licences.
   - Dropped "continuously": the prerequisites page says exposure data can take up to 72 hours to arrive.
7. **microsoft-defender-xdr and microsoft-defender-endpoint, "hours" item.** Restored "(E8: patch applications)", lost when the emergency-change and "fixed Defender platform within two weeks" lines were merged.
8. **microsoft-defender-office, Patch platform.** "Autopatch keeps Microsoft 365 Apps on a supported Monthly Enterprise Channel version" → "Autopatch aims to keep…". Microsoft states a 90% target, not a guarantee.
9. **microsoft-defender-office, Tenant Governance line.** Added `safeLinksPolicy` and `safeAttachmentPolicy`. The writer couldn't read the whole page; both are confirmed in the full UTCM Exchange page.
10. **microsoft-defender-office, duplicate.** Removed the Patch line *Compare custom policies with Standard and Strict in Configuration analyzer. Also tracks configuration drift.* The new Drift platform line and the existing *Review configuration drift (EOP)* line now cover it word for word.
11. **microsoft-sentinel, duplicate.** Removed the new Drift line *Update Content hub solutions; re-check rules built from them*. It repeats Patch item 1 (Updates count, bulk Install/Update, created rules unchanged).
12. **microsoft-sentinel, Drift platform.** "every rule change" → "every analytics rule change". `SentinelAudit` covers analytics rule changes; the page doesn't claim auditing for automation rules.
13. **microsoft-purview, Drift platform licence.** "(Microsoft 365; …)" → "(Office 365 or Microsoft 365; …)", per the Compliance Manager setup page.
14. **microsoft-entra-id, Drift platform path.** "Entra admin center **Tenant governance**" → "**Tenant governance** > **Monitors**". This adds the menu item the docs name; the writer flagged it as missing.
15. **Duplicate source links added by the writers, removed:**
    - XDR: Microsoft Secure Score; Exposure Management prerequisites.
    - MDE: Security baselines assessment.
    - MDO: Configuration analyzer.
    - MDI: identity-infrastructure assessments; notifications.
    - Sentinel: health-audit; Content hub (listed twice under different titles).
    - Entra Connect: Hybrid security posture assessments.

Sources blocks remain last, and group order is unchanged on every page.

## Vendor recommendation check

Each platform named is Microsoft's own tool for that job:
- AUM through Arc for on-premises servers. Arc's Tier 0 guidance names DCs and CAs explicitly.
- Connect Health for AD FS, which Microsoft recommends on the AD FS best-practices page.
- Entra Connect auto upgrade.
- Intune and security settings management for Defender agents.
- Autopatch for M365 Apps.
- AMA through Policy and Content hub for Sentinel.
- MDI posture assessments, Tenant Governance monitors, Configuration analyzer, Exposure Management, MDVM baselines, Sentinel health/audit and SOC optimization, and Compliance Manager.

No change needed.

## Pre-existing issues noticed (not changed: outside this pass)

- `microsoft-ad-cs.md` sources list the certificates-assessments page twice, under two titles. Both entries predate this pass.
- The Patch groups on AD and Purview still contain hardening and recovery lines, as the writer flagged.

## For a human

1. **ISM wording across the site.** 47 Patch lines on other pages (Cisco, other Microsoft, Palo Alto) still say "…remediate within 24 hours when exploited." Apply the same ISM-2183 wording site-wide so pages stay consistent. Consider also citing ISM-2185/2186 (4 h or 24 h mitigation when a working exploit exists).
2. **PSPKIAudit is unmaintained.** The GitHub repo's last push was February 2024 (per the writer). ASD still names it, but confirm you want to link it.
3. **Hotpatch "no extra cost"** rests on the Hotpatch page banner and a Tech Community post. Microsoft has changed Arc Hotpatch pricing before, so re-check before publishing.
4. **Exposure Management licence list** is vague on Microsoft's side ("Other qualifying licenses"). Confirm against the Microsoft 365 service description if a customer asks.
5. **Sentinel Repositories (preview?).** The writer noted that content-as-code from repositories is "Public preview" in the unified Defender flow. That pre-existing Prioritise/Patch line may need a "(preview)" tag. Not verified here.
6. **Tamper protection naming on MDE.** The writer flagged that the Harden line's "Configuration protection" is now "controlled configuration". The security settings management page (4 Dec 2026) confirms **Controlled Configuration (Device)** supersedes the tamper protection setting. That pre-existing line needs a content update through the normal process.
