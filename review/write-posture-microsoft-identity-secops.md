# Long-term posture and drift controls: Microsoft identity and SecOps pages

Date: 15 December 2026. Scope: 11 pages in `guide/content/products/` (AD, AD CS, AD FS, Entra Connect, Entra ID, Defender XDR, Defender for Endpoint, Defender for Office 365, Defender for Identity, Sentinel, Purview). Only `## Harden`, `## Validate` and `::: sources` were edited. Edits were applied by script (exact-line moves, no rewording of moved lines); build.py was not run.

Each page now ends `## Harden` with `### Drift and posture`. Its first item is the platform control. Moved lines keep their wording. Each page has one `Re-validate the security posture on a schedule (<Tool>)` line in `## Validate`.

Pages were fetched live on 15 December 2026. cyber.gov.au returns 403 to WebFetch, so I fetched the ASD AD page with curl and searched its text.

## Shared evidence

| Claim | Evidence |
|---|---|
| MDI posture assessments are in Secure Score **Recommended actions** (filter Identity). They need an MDI licence. Assessments update in near real time; scores and statuses every 24 hours. CA assessments need a sensor on AD CS; hybrid assessments need a sensor on Entra Connect | https://learn.microsoft.com/en-us/defender-for-identity/security-assessment (updated 2026-11-17) |
| Tenant Governance configuration management: monitors compare a JSON baseline and report drift per property. It is built on the Tenant Configuration Management APIs, which are **generally available**. Templates, deployments, cross-tenant monitors, drift remediation and applyOnce are preview (not used). | https://learn.microsoft.com/en-us/entra/id-governance/tenant-governance/configuration-management (2026-11-13); https://learn.microsoft.com/en-us/graph/unified-tenant-configuration-management-concept-overview (2026-11-17) |
| Monitors run every 6 hours (default; fixed GMT slots) | https://learn.microsoft.com/en-us/graph/api/resources/configurationmonitor?view=graph-rest-1.0 ; https://learn.microsoft.com/en-us/entra/id-governance/tenant-governance/overview ("each monitor runs at six-hour intervals") |
| Licence: Entra ID P1 or P2 gives 30 monitors and 800 resources per tenant per day. ID Governance adds capacity. Free tier: none. | https://learn.microsoft.com/en-us/entra/id-governance/tenant-governance/licensing (2026-12-08) |
| Secure Score: real-time score, daily sync. No review cadence stated. | https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score (2026-12-05) |
| Exposure Management licence: Microsoft 365 E5, E3 with certain add-ons, or Defender suite. Initiatives support **Set target score** and History; **Exposure insights** > **Events** tracks initiative and metric score drops. | https://learn.microsoft.com/en-us/security-exposure-management/prerequisites ; https://learn.microsoft.com/en-us/security-exposure-management/initiatives (2026-10-09) |
| ASD names PSPKIAudit (and Certify) for finding AD CS ESC1–ESC8. It lists BloodHound, PingCastle ("provides an Active Directory security report") and Purple Knight as tools for understanding AD. | ASD *Detecting and mitigating Active Directory compromises* (curl, 15 Dec 2026) |
| Locksmith: not referenced by ASD or Microsoft, so not used. | same |

## Per file

### microsoft-active-directory
- **Platform:** Defender for Identity posture assessments (https://learn.microsoft.com/en-us/defender-for-identity/security-assessment; assessment names from https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/identity-infrastructure).
- Added: platform line; **Act on Defender for Identity alerts for high-risk directory changes**: *Suspicious additions to sensitive groups* (2024), *Suspicious modification of domain AdminSdHolder* (2430), *Group Policy Tampering* (2440, a GPO change that disables Defender AV). Source: https://learn.microsoft.com/en-us/defender-for-identity/alerts-mdi-classic (2026-12-08). Also added **Give every accepted posture exception an owner and an expiry date** (Secure Score **Risk accepted** plus notes).
- Moved from `### Configuration`: *Re-run Policy Analyzer…*; *Review initiative and Secure Score drops that affect identity…*
- Validate added: **Re-validate… (Defender for Identity; PingCastle or Purple Knight)**. The third-party tools are named because ASD lists them.
- Sources added: MDI classic alerts; Microsoft Secure Score.

### microsoft-ad-cs
- **Platform:** Defender for Identity certificate posture assessments (https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates, 2026-11-17). ESC1 and ESC6 are marked **(Preview)** on the page and in the line. ESC6, ESC7, ESC8, ESC11 and ESC15 need a sensor on an AD CS server.
- Added: **Act on Defender for Identity alerts for CA changes**. Sources: *Suspicious modifications to the AD CS security permissions/settings* (classic, 2435); *Suspicious Certificate Authority (CA) certificate and private key theft* (XDR format, https://learn.microsoft.com/en-us/defender-for-identity/alerts-xdr, 2026-11-18). Also added **Give every template that keeps a risky setting an owner and an expiry date**.
- Moved: *Diff published templates against your approved list…*; *Check `EDITF_ATTRIBUTESUBJECTALTNAME2` stays off…*
- Validate added: **Re-validate… (Defender for Identity; PSPKIAudit)**. ASD cites PSPKIAudit for ESC1–ESC8 on CAs. GitHub repo GhostPack/PSPKIAudit is not archived; last push February 2024.
- Sources added: MDI classic alerts; MDI XDR alerts; PSPKIAudit (cited by ASD).

### microsoft-ad-fs
- **Platform:** Microsoft Entra Connect Health for AD FS (Entra ID P1 or P2: https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-health-adfs). Alerts verified in the catalog (https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-health-alert-catalog, 2026-12-08): *Extranet Lockout Protection Disabled for AD FS*, *AD FS Auditing is disabled*, *The Required end points for Microsoft Entra ID (for Microsoft 365) aren't enabled*, *The trust between the proxy server and federation server isn't valid*, *AD FS SSL certificate is self-signed*, and SSL, token-signing and token-decrypting certificates expiring within 90 days.
- Added: **Act on Defender for Identity alerts for AD FS key and trust changes**: *Suspected AD FS DKM key read* (2413) and *Suspicious modification of the trust relationship of AD FS server* (2420), from MDI classic alerts.
- Moved: *Record token-signing and token-decryption certificate thumbprints…*; *Re-check proxy-published endpoints…*
- Validate added: **Re-validate… (Entra Connect Health; Defender for Identity)**: no open Connect Health alerts; *Unmonitored ADFS servers* empty.
- Sources added: Connect Health alert catalog; MDI classic alerts.

### microsoft-entra-connect
- **Platform:** Defender for Identity hybrid security assessments (https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/hybrid-security, 2026-11-17). Checks: MSOL_ password over 90 days; seamless SSO account password over 90 days; unnecessary replication permissions; Domain or Enterprise Admin as connector account; unsafe permissions on Entra Connect accounts. All need a sensor on the Entra Connect server.
- Added: **Act on Defender for Identity alerts for the sync accounts**: *Suspicious Entra Connect account authentication*, *Suspicious user configuration change activity from Entra ID sync application*, *Sync account risky sign-in to an uncommon app*, from MDI XDR alerts.
- Moved: *Check the sync hardening flags haven't changed.*
- Validate added: **Re-validate… (Defender for Identity; Entra recommendations)**.
- Sources added: hybrid security assessments; MDI XDR alerts.

### microsoft-entra-id
- **Platform:** Tenant Governance configuration monitors (Entra ID P1). Evidence is in the shared table. The tenant-level Conditional Access example comes from the licensing page's E3 scenario ("authentication methods, Conditional Access policies, role settings"). The resource `microsoft.entra.conditionalaccesspolicy` comes from the configuration-management page.
- Added: **Review users excluded from Conditional Access with recurring access reviews (Entra ID P2 or Entra ID Governance)** (https://learn.microsoft.com/en-us/entra/id-governance/conditional-access-exclusion, 2026-12-08; access reviews need P2, ID Governance or EMS E5). Also added **Act on new Entra recommendations**: daily analysis; email notifications are preview and go only to active role holders, so PIM-eligible admins get none (https://learn.microsoft.com/en-us/entra/identity/monitoring-health/overview-recommendations, 2026-12-07).
- Moved: *Alert on every Conditional Access policy change (Entra ID P1)…*; *Review the Sensitive Operations Report…*
- Validate **rewritten**: *Assess the tenant against the CISA SCuBA Entra ID baseline* became **Re-validate… (CISA ScubaGear)**. It keeps "CISA's free ScubaGear tool" and the ASD Blueprint sentence.
- Sources added: Tenant Governance configuration management; licensing; TCM API overview; configurationMonitor; CA exclusions with access reviews.

### microsoft-defender-xdr
- **Platform:** Microsoft Security Exposure Management (Microsoft 365 E5 or Defender suite). Evidence is in the shared table.
- Added: **Set a target score for each initiative you rely on (Exposure Management)**. This needs **Exposure Management (manage)** and access to all device groups (prerequisites page).
- Moved: *Review initiative and score drops; set and record a review interval…*; *Re-review recommended actions marked risk accepted…* (this line is the exceptions control).
- Validate **rewritten**: *Review Microsoft Secure Score monthly* became **Re-validate… (Microsoft Secure Score; Exposure Management)**. **"Monthly" was dropped**: no Microsoft or ASD page found states a cadence, so the line now says "set and record a target" (STYLE rule). The owner and third-party/alternate-mitigation sentences are kept.
- Sources added: Microsoft Secure Score; Exposure Management prerequisites.

### microsoft-defender-endpoint
- **Platform:** Defender Vulnerability Management security baselines assessment (https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-security-baselines, 2026-12-05). The old Configuration line *Assess devices continuously against your security baseline…* was a duplicate, so it was **replaced by** the platform line, which keeps its licence, path, CIS/STIG and baselines link. The "or Defender for Servers P2" licence was verified in the earlier review (verify-framework log). New detail: Microsoft says benchmarks support Group Policy configurations, not Intune; advanced hunting table `DeviceBaselineComplianceAssessment`.
- Added: **Watch antivirus mode and update versions for drift**: **Reports** > **Device health and compliance** > **Microsoft Defender Antivirus health** (https://learn.microsoft.com/en-us/defender-endpoint/device-health-reports). Also added **Give every baseline exception a justification and an expiry**: Exceptions tab, justification and duration (baselines page).
- Validate added: **Re-validate… (Defender Vulnerability Management)**.
- Sources added: baselines assessment; device health reporting.

### microsoft-defender-office
- **Platform:** Configuration analyzer with preset security policies (https://learn.microsoft.com/en-us/defender-office-365/configuration-analyzer-for-security-policies, 2026-12-05). It covers anti-spam, anti-malware and anti-phishing for all cloud mailboxes, plus Safe Links, Safe Attachments and impersonation with MDO. It also checks DKIM and Outlook external tagging and exports to CSV. It is on demand and does not alert.
- Added: **Monitor threat policies with Tenant Governance configuration monitors (Entra ID P1)**. Supported resources are `antiPhishPolicy`, `hostedContentFilterPolicy`, `hostedOutboundSpamFilterPolicy`, `malwareFilterPolicy` and `dkimSigningConfig` (https://learn.microsoft.com/en-us/graph/utcm-exchange-resources). Safe Links, Safe Attachments and preset-policy rule resources are **not confirmed**: the page is 340k characters and I read only the first 200k, so they were left out.
- Moved: *Review configuration drift (EOP)…*; *Review allow entries and never-expiring blocks in the Tenant Allow/Block List…* (this line is the exceptions control).
- Validate added: **Re-validate… (Configuration analyzer)**.
- Sources added: Configuration analyzer; UTCM Exchange resources; Tenant Governance configuration management.

### microsoft-defender-identity
- **Platform:** Defender for Identity coverage assessments and health issue notifications. *Unmonitored domain controllers/ADCS/ADFS/Microsoft Entra Connect servers* come from the identity-infrastructure page; the last three need MDE to detect the role. Notifications are at **Settings** > **Identities** > **Health issues notifications** and support only **v2.x sensors** (https://learn.microsoft.com/en-us/defender-for-identity/notifications, 2026-11-18).
- Added: **Give every detection exclusion an owner and an expiry date**. Classic alerts use **Settings** > **Identities** > **Excluded entities**; Defender-format alerts use alert tuning rules (https://learn.microsoft.com/en-us/defender-for-identity/alerts-overview). Exclusions have no built-in expiry, so the expiry is a process step.
- Moved: *Re-run `Test-MdiReadiness.ps1`…*
- Validate added: **Re-validate… (Defender for Identity)**.
- Sources added: identity infrastructure assessments; MDI notifications; MDI alerts overview.

### microsoft-sentinel
- **Platform:** Sentinel health and audit monitoring (https://learn.microsoft.com/en-us/azure/sentinel/health-audit, 2026-12-05). `SentinelHealth` is free and `SentinelAudit` is billable. It covers data connectors, analytics rules and automation rules, and Microsoft suggests notifications of health drifts.
- **Moved from Validate:** *Turn on Sentinel auditing and health monitoring* was removed. Its content (free/billable, `_SentinelHealth()`/`_SentinelAudit()`) now sits in the platform line, which avoids a duplicate.
- Added: **Update Content hub solutions; re-check rules built from them**. The **Updates** count exists, and active content created from solutions "remains untouched" (https://learn.microsoft.com/en-us/azure/sentinel/sentinel-solutions-deploy). Also added **Give every suppression automation rule an owner and an expiration date**: rules disable after the date, and the Incidents page suggests one (https://learn.microsoft.com/en-us/azure/sentinel/automate-incident-handling-with-automation-rules).
- Moved: *Treat the repository as the baseline for analytics rules.*; *Alert on auto-disabled analytics rules.*
- Validate **rewritten**: *Act on SOC optimization recommendations* became **Re-validate… (SOC optimization)**. Recommendations are recalculated every 24 hours; coverage levels are High, Medium and Low (https://learn.microsoft.com/en-us/azure/sentinel/soc-optimization/soc-optimization-access).
- Sources added: health-audit; SOC optimization; Content hub; automation rules.

### microsoft-purview
- **Platform:** Compliance Manager automated testing and alert policies. Testing draws on built-in, Secure Score and Defender for Cloud signals, is on by default, and takes about 7 days for first results. **Policies** and **Alerts** pages cover score changes; **Reports** keeps 6 months of history (https://learn.microsoft.com/en-us/purview/compliance-manager-setup, 2026-12-08). Licence: Office 365 or Microsoft 365. The Data Protection Baseline is included; premium templates are extra, and A5/E5/G5 get three free (https://learn.microsoft.com/en-us/purview/compliance-manager-regulations-list). The E8 template itself is already in Prioritise, so it is not repeated.
- Added: **Monitor DLP and label policies with Tenant Governance configuration monitors (Entra ID P1)**. Resources `dlpCompliancePolicy`, `labelPolicy` and `protectionAlert` are confirmed (https://learn.microsoft.com/en-us/graph/utcm-securityandcompliance-resources).
- Moved: *Compare DLP policy and label settings with your record…*
- Validate added: **Re-validate… (Compliance Manager)**.
- Sources added: Compliance Manager; Compliance Manager setup; UTCM security and compliance resources.

## Uncertain or left out

- **Tenant Governance portal path:** the docs say to open **Tenant governance** in the Entra admin center and choose **Monitors** under **Tenant management**. The line says only "Entra admin center **Tenant governance**".
- **Exposure Management licence:** "(Microsoft 365 E5 or Defender suite)" simplifies "E5, E3 with certain add-ons, Defender suite, other qualifying licences".
- **Secure Score "Risk accepted" plus notes** (AD, AD CS exception lines): the status name matches the existing XDR line, and the Secure Score page confirms notes. Secure Score has no expiry field, so the expiry goes in the notes.
- **Existing Harden line, not changed (out of scope):** the Defender for Endpoint tamper-protection line says "Configuration protection (preview; Intune shows Configuration protection (Device))". The live tamper-protection page (2026-12-08) now calls this **controlled configuration**. Recommend a follow-up content check.
- **Not used:** Locksmith (not referenced by ASD or Microsoft); Purview DSPM (learn.microsoft.com/en-us/purview/dspm returned 404, no time to locate the current page); Defender portal settings-change alerting for XDR (no source found); a Secure Score review cadence (none found).
- **Third-party tools named:** PingCastle, Purple Knight and PSPKIAudit, only because ASD's AD guidance names them. The claims use ASD's wording.
