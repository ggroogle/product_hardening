# Write log: framework pillars for Microsoft identity and SecOps pages

Date: 15 December 2026. Scope: 11 product pages in `guide/content/products/`: active-directory, ad-cs, ad-fs, entra-connect, entra-id, defender-xdr, defender-endpoint, defender-office, defender-identity, sentinel, purview.

**What changed.** Each page now has `## Discover` and `## Prioritise` (inserted after the scope paragraph or warning). Patch and Validate checklists gained controls at their ends, and the last Harden checklist (`### Configuration`) gained drift controls. New source links are on a new line inside each `::: sources` block, which is still last. I checked every file against a backup: 0 lines removed, 20 to 26 lines added. Group order is Discover, Prioritise, Patch, Harden, Validate on every page. Every pillar on every page links at least one capability page. The link style (`See [Name](id.html).`) matches the other Microsoft pages done in parallel. I did not run build.py.

## Controls added, per file and pillar

### microsoft-active-directory.md

- **Discover** (4): Inventory every domain controller in the forest at least fortnightly. · Find domain controllers without a Defender for Identity sensor (Defender for Identity). · Find domain-joined servers on unsupported Windows Server releases. · Confirm every Tier 0 server is a classified critical asset (Exposure Management).
- **Prioritise** (4): Subscribe to Security Update Guide Notifications and ASD's ACSC alerts. · Triage each new exploited Windows Server or AD flaw against the DC inventory the same day. · Work Defender for Identity posture assessments in Secure Score (Defender for Identity). · Fix attack-path choke points into Tier 0 first (Exposure Management).
- **Patch** (2): Patch domain controllers in rings: a pilot DC per site, then the rest. · Pre-approve an emergency change for critical or exploited DC fixes, valid during change freezes.
- **Harden** (2): Re-run Policy Analyzer against the current Microsoft baseline after every baseline release or DC GPO change. · Review identity score drops (Exposure Management).
- **Validate** (3): Confirm every domain controller runs the fixed build after each cycle. · Confirm each identity posture fix closes (Defender for Identity). · Test the canary-object alert after every logging or SIEM change.

### microsoft-ad-cs.md

- **Discover** (3): Inventory every enterprise CA and every template in AD. · Record the templates each CA publishes. · Find online CA servers without a Defender for Identity sensor (Defender for Identity).
- **Prioritise** (2): Work the certificate posture assessments first (Defender for Identity). · Triage each new AD CS or Windows Server advisory against the CA inventory the same day.
- **Patch** (1): Patch online CAs in the same ring and emergency change as domain controllers.
- **Harden** (2): Diff published templates against your approved list; set and record a review interval. · Check `EDITF_ATTRIBUTESUBJECTALTNAME2` stays off after every CA change.
- **Validate** (2): Confirm each certificate assessment closes after the fix (Defender for Identity). · Test the issuance alert in a lab.

### microsoft-ad-fs.md

- **Discover** (4): Inventory every AD FS farm node and its behaviour level. · List what each Web Application Proxy publishes; confirm with an external scan. · Inventory relying parties and what still signs in through AD FS (Entra ID P1). · Find AD FS servers without a Defender for Identity sensor (Defender for Identity).
- **Prioritise** (2): Triage every AD FS or WAP flaw the same day; treat KEV entries as emergencies. · Act on Connect Health AD FS alerts and the risky IP report (Entra ID P1).
- **Patch** (2): Pre-approve an emergency change for WAP fixes. · Patch one farm node at a time.
- **Harden** (2): Record token-signing and token-decryption certificate thumbprints; investigate any change. · Re-check proxy-published endpoints after every change.
- **Validate** (2): Confirm every farm node and WAP runs the fixed build. · Test the Golden SAML alerts in a test farm.

### microsoft-entra-connect.md

- **Discover** (4): Find every sync server, including forgotten and staging ones. · Record each server's mode and version. · Confirm every Cloud Sync agent is active. · Find sync servers without a Defender for Identity sensor (Defender for Identity).
- **Prioritise** (3): Act on the Entra Connect recommendations first. · Work the hybrid posture assessments (Defender for Identity). · Triage each new Entra Connect release for security fixes the same day.
- **Patch** (2): Upgrade the staging server first, then switch it to active (swing migration). · Leave Cloud Sync agent automatic upgrade on.
- **Harden** (1): Check the sync hardening flags haven't changed.
- **Validate** (2): Confirm each Entra Connect recommendation closes. · Test the sync alert path in a maintenance window.

### microsoft-entra-id.md

- **Discover** (4): Inventory enterprise apps and app registrations, with owners, permissions and credentials. · Find every privileged role holder, permanent and eligible (Entra ID P2). · Track which users have registered phishing-resistant methods. · Find users and apps outside Conditional Access (Entra ID P1).
- **Prioritise** (3): Work Entra recommendations and Identity Secure Score. · Triage each Entra advisory and ASD alert against the tenant the same day. · Fix identity attack paths and choke points first (Exposure Management).
- **Patch** (1): Give every Entra retirement and required change an owner and a date.
- **Harden** (2): Alert on every Conditional Access policy change (Entra ID P1). · Review the Sensitive Operations Report for new credentials, consents and role changes (Entra ID P1).
- **Validate** (2): Confirm each recommendation closes. · Test Conditional Access after every change.

### microsoft-defender-xdr.md

- **Discover** (2): Keep device and identity inventories complete. · Map how assets connect to critical assets (Exposure Management).
- **Prioritise** (2): Set target scores on Exposure Management initiatives and track them (Exposure Management). · Fix attack-path choke points first (Exposure Management).
- **Patch** (2): Keep every Defender agent and sensor you own on automatic, staged updates. · Pre-approve an emergency change for Defender security fixes.
- **Harden** (2): Review initiative and score drops; set and record a review interval (Exposure Management). · Re-review recommended actions marked risk accepted, third party or alternate mitigation; set and record a review interval.
- **Validate** (2): Confirm fixes register. · Test detection and response end to end.

### microsoft-defender-endpoint.md

- **Discover** (3): Find unmanaged devices and onboard them (Defender for Endpoint P2). · Identify internet-facing devices. · Discover network devices with authenticated scans (Defender for Endpoint P1 or P2).
- **Prioritise** (3): Rank exploited weaknesses first (Defender for Endpoint P2). · Prioritise internet-facing and critical devices. · Send each recommendation to its owner as a remediation request (Defender for Endpoint P2, Intune).
- **Patch** (2): Stage Defender platform and engine updates in rings. · Get every device onto the fixed Defender platform within two weeks; 48 hours at ML3 when critical or exploited.
- **Harden** (1): Assess devices continuously against your security baseline (Defender Vulnerability Management add-on or Standalone).
- **Validate** (2): Confirm remediation landed. · Run the detection test after each onboarding change or new device image.

### microsoft-defender-office.md

- **Discover** (2): Inventory accepted domains and mail connectors. · Review mail flow for unexpected routes.
- **Prioritise** (2): Check exposure to each new email campaign the same day. · Rank Configuration analyzer gaps: Strict-policy users first.
- **Patch** (1): Move users from the Report Message and Report Phishing add-ins to the built-in Report button.
- **Harden** (2): Review configuration drift (EOP). · Review allow entries and never-expiring blocks in the Tenant Allow/Block List.
- **Validate** (2): Confirm each policy fix closes its Configuration analyzer gap. · Test the reporting path end to end.

### microsoft-defender-identity.md

- **Discover** (3): List every sensor with its type, version and health (Defender for Identity). · Find identity servers with no sensor. · Tag sensitive identities.
- **Prioritise** (2): Work identity posture assessments by points and exposed entities (Defender for Identity). · Send health issues to the on-call team.
- **Patch** (2): Stage v2.x sensor updates (Defender for Identity). · Update v3.x sensors with the domain controller's Windows updates.
- **Harden** (1): Re-run `Test-MdiReadiness.ps1` after audit-policy or GPO changes.
- **Validate** (2): Confirm each posture fix shows Completed. · Confirm every sensor reports the current version after each update.

### microsoft-sentinel.md

- **Discover** (2): Inventory every data connector and its health. · Find servers that stopped sending logs.
- **Prioritise** (2): Close coverage gaps with SOC optimization. · Check MITRE ATT&CK coverage against the techniques you face.
- **Patch** (2): Finish the move off the Log Analytics agent (MMA). · Deploy custom content from source control.
- **Harden** (2): Treat the repository as the baseline for analytics rules. · Alert on auto-disabled analytics rules.
- **Validate** (2): Test each new or changed detection. · Confirm repaired connectors leave Connectors that need attention.

### microsoft-purview.md

- **Discover** (2): Inventory DLP policies, sensitivity labels and label policies. · Find where labelled and sensitive data sits.
- **Prioritise** (3): Track the ASD Essential Eight assessment in Compliance Manager. · Find and rank oversharing before Copilot and agents use it. · Act on DSPM's prioritised actions.
- **Patch** (1): Give every Purview retirement and required change an owner and a date.
- **Harden** (1): Compare DLP policy and label settings with your record; set and record a review interval.
- **Validate** (2): Test each DLP policy with sample data after every change. · Confirm Compliance Manager improvement actions close after the fix.

## Evidence: each new cmdlet, path or fact, with its source

All pages were fetched live on 15 December 2026. "Verbatim" means I checked the wording against the page text.

### Essential Eight and process (ASD, MSRC, CISA)
| Claim | Evidence |
|---|---|
| Automated asset discovery at least fortnightly (ML1–3). Scanner daily for internet-facing server OS and online services; weekly for security products; fortnightly for other servers and workstations | https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model (verbatim) |
| OS of internet-facing servers: 48 h if critical or exploited, otherwise 2 weeks. Non-internet-facing servers: 1 month (ML2), 48 h at ML3 if critical or exploited | same (verbatim, ML2 and ML3) |
| Security products: 2 weeks (ML2); 48 h at ML3 if critical or exploited | same (verbatim, ML2 and ML3) |
| Emergency patching allowed during change freezes; regularly check patches applied | https://www.cyber.gov.au/publication/patching-applications-and-operating-systems |
| ASD alert sign-up ("Sign up to receive the latest cyber security alerts") | https://www.cyber.gov.au/alerts-and-advisories |
| "Security Update Guide Notifications": free email notifications | https://www.microsoft.com/en-us/msrc/technical-security-notifications ; https://www.microsoft.com/en-us/msrc/faqs-security-update-guide |
| CISA KEV | https://www.cisa.gov/known-exploited-vulnerabilities-catalog |

### Active Directory, AD CS, AD FS
| Cmdlet / path | Evidence |
|---|---|
| `(Get-ADForest).Domains \| %{ Get-ADDomainController -Filter * -Server $_ }` | https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adforest (Example 5, verbatim) |
| `Get-ADComputer -Filter … -Properties OperatingSystem, LastLogonDate` | https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adcomputer |
| `Get-ADUser -Filter 'SamAccountName -like "MSOL_*"'` | https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser ; MSOL_ prefix: https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/reference-connect-accounts-permissions |
| `Get-HotFix -ComputerName` | https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-hotfix |
| Secure Score actions **Unmonitored domain controllers**, **Unmonitored ADCS servers**, **Unmonitored ADFS servers**, **Unmonitored Microsoft Entra Connect servers**; **Disable Print spooler service on domain controllers** | https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/identity-infrastructure |
| **Unsecure Kerberos delegation**, **Remove non-admin accounts with DCSync permissions** | https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/accounts |
| Posture assessments are in Secure Score > **Recommended actions**, category **Identity**; statuses update every 24 h; status **Completed**; template assessments need no CA sensor, CA assessments do; needs a Defender for Identity licence | https://learn.microsoft.com/en-us/defender-for-identity/security-assessment |
| ESC4, ESC7 and ESC11 assessment names | https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates |
| **Exposure management** > **Critical assets** | https://learn.microsoft.com/en-us/security-exposure-management/critical-asset-management |
| **Attack surface** > **Attack path**, **Choke points** tab; **Graph** > **View in map** | https://learn.microsoft.com/en-us/security-exposure-management/work-attack-paths-overview |
| **Exposure management** > **Exposure insights** > **Events** (initiative and metric score drops); custom target score per initiative | https://learn.microsoft.com/en-us/security-exposure-management/initiatives |
| Secure Score **Metrics & trends** > **Regression trend** | https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score-history-metrics-trends |
| Azure Update Manager schedules Arc-connected machines; WSUS deprecated but supported | https://learn.microsoft.com/en-us/azure/update-manager/overview ; https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/get-started/windows-server-update-services-wsus |
| `certutil -ADCA`, `-ADTemplate`, `-CATemplates`, `-getreg`, `-config Machine\CAName` | https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/certutil (verbatim) |
| `Get-AdfsFarmInformation` (behaviour level and farm nodes) | https://learn.microsoft.com/en-us/powershell/module/adfs/get-adfsfarminformation |
| `Get-AdfsRelyingPartyTrust` | https://learn.microsoft.com/en-us/powershell/module/adfs/get-adfsrelyingpartytrust |
| `Get-WebApplicationProxyApplication` | https://learn.microsoft.com/en-us/powershell/module/webapplicationproxy/get-webapplicationproxyapplication |
| `Get-AdfsCertificate -CertificateType Token-Signing` / `Token-Decrypting` | https://learn.microsoft.com/en-us/powershell/module/adfs/get-adfscertificate (accepted values verbatim) |
| `Get-AdfsEndpoint` output has `Proxy` (bool), `AddressPath`, `Enabled` | https://learn.microsoft.com/en-us/powershell/module/adfs/get-adfsendpoint |
| **Entra ID** > **Enterprise apps** > **Usage & Insights** > **AD FS application migration**; needs Entra ID P1 or P2 and Connect Health AD FS agents | https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/migrate-adfs-application-activity |
| Connect Health > **AD FS services** > **Security Reporting** (risky IP report) | https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-health-adfs |

### Entra Connect, Entra ID
| Cmdlet / path | Evidence |
|---|---|
| `Get-ADSyncScheduler` → `StagingModeEnabled` | https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-sync-staging-server |
| Connect Health > **Sync services** | https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-health-sync |
| **Entra Connect** > **Cloud Sync** > **Agents**; agent automatic upgrade (Agent Updater) | https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/how-to-install ; https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/how-to-automatic-upgrade |
| Swing migration recommended for substantial configuration changes | https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-upgrade-previous-version (verbatim) |
| `Get-MgDirectoryOnPremiseSynchronization` | https://learn.microsoft.com/en-us/powershell/module/microsoft.graph.identity.directorymanagement/get-mgdirectoryonpremisesynchronization |
| Alert **Microsoft Entra Connect Sync Service isn't running** | https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-health-alert-catalog (verbatim) |
| **Entra ID** > **Overview** > **Recommendations**. Names **Rotate password for Microsoft Entra Connect AD DS Connector account** and **Remove unsafe permissions on sensitive Microsoft Entra Connect accounts**. Status set to Completed automatically; data refreshes every 24 h | https://learn.microsoft.com/en-us/entra/identity/monitoring-health/overview-recommendations ; https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-use-recommendations |
| Identity Secure Score; **Security** filter | https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-identity-secure-score |
| **Change password for Microsoft Entra seamless SSO account** (MDI hybrid) | https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/hybrid-security |
| **Entra ID** > **Enterprise apps** > **All applications** | https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/view-applications-portal |
| **ID Governance** > **Privileged Identity Management** > **Microsoft Entra roles** > **Discovery and insights (preview)** | https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-security-wizard |
| **Entra ID** > **Authentication methods** > **Activity** (Registration tab) | https://learn.microsoft.com/en-us/entra/identity/authentication/howto-authentication-methods-activity |
| **Monitoring & health** > **Workbooks** > **Conditional Access Gap Analyzer** / **Sensitive Operations Report** (P1 and Log Analytics) | https://learn.microsoft.com/en-us/entra/identity/monitoring-health/workbook-conditional-access-gap-analyzer ; https://learn.microsoft.com/en-us/entra/identity/monitoring-health/workbook-sensitive-operations-report |
| Audit activities "Add / Update / Delete Conditional Access policy"; `AuditLogs \| where OperationName == "Update Conditional Access policy"` | https://learn.microsoft.com/en-us/entra/identity/conditional-access/troubleshoot-policy-changes-audit-log |
| **Entra ID** > **Conditional Access** > **Policies** > **What If** | https://learn.microsoft.com/en-us/entra/identity/conditional-access/what-if-tool (verbatim) |
| **Health** > **Message center**; What's new in Entra tells admins to watch Message center | https://learn.microsoft.com/en-us/microsoft-365/admin/manage/message-center ; https://learn.microsoft.com/en-us/entra/fundamentals/whats-new |

### Defender XDR, Defender for Endpoint, Defender for Office 365, Defender for Identity
| Cmdlet / path | Evidence |
|---|---|
| **Assets** > **Devices**; filter **Onboarding status** "Can be onboarded"; **Tags**; **Criticality level**; **Export** (CSV) | https://learn.microsoft.com/en-us/defender-endpoint/machines-view-overview |
| `internet facing` tag, Windows only, removed after 48 h without events | https://learn.microsoft.com/en-us/defender-endpoint/internet-facing-devices |
| Device discovery: Defender for Endpoint P2 | https://learn.microsoft.com/en-us/defender-endpoint/device-discovery ("Applies to") |
| **System** > **Settings** > **Device discovery** > **Authenticated scans**; P1, P2 or DVM | https://learn.microsoft.com/en-us/defender-endpoint/device-discovery ; https://learn.microsoft.com/en-us/defender-endpoint/network-devices |
| **Vulnerability management** > **Weaknesses**; **Threats** filter "Exploit is available" / "Exploit is verified" | https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-weaknesses |
| **Request remediation**; **Microsoft Intune connection** under **Settings** > **Endpoints** > **General** > **Advanced features** | https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-remediation ; https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-security-recommendation |
| **Remediation** page, **Completed by**: "System confirmation" | https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-remediation |
| Exposure score recalculates daily; allow up to 24 h | https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-exposure-score |
| GPO *Select the channel for Microsoft Defender monthly platform updates* / *engine updates*; Preview pilot, Staged about 10%, Broad; SDP channels after May 2027 | https://learn.microsoft.com/en-us/defender-endpoint/configure-updates (verbatim GPO names) ; https://learn.microsoft.com/en-us/defender-endpoint/manage-gradual-rollout |
| **Vulnerability management** > **Baselines assessment**; CIS or STIG; DVM add-on, Standalone or Defender for Servers P2 | https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-security-baselines ; https://learn.microsoft.com/en-us/defender-vulnerability-management/defender-vulnerability-management-capabilities |
| Detection test: alert in about 10 minutes | https://learn.microsoft.com/en-us/defender-endpoint/run-detection-test |
| Secure Score statuses (to address, planned, risk accepted, resolved through third party, alternate mitigation, completed) | https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score-improvement-actions |
| Exposure Management licences (Microsoft 365 E5, E3 with add-ons, Defender suite) | https://learn.microsoft.com/en-us/security-exposure-management/prerequisites |
| `Get-AcceptedDomain`, `Get-InboundConnector`, `Get-OutboundConnector` | https://learn.microsoft.com/en-us/powershell/module/exchange/get-accepteddomain (and get-inboundconnector, get-outboundconnector) |
| Exchange admin center **Reports** > **Mail flow** (mail flow reports moved to the EAC) | https://learn.microsoft.com/en-us/defender-office-365/reports-email-security |
| Threat analytics tabs **Impacted assets**, **Recommended actions** | https://learn.microsoft.com/en-us/defender-xdr/threat-analytics |
| Configuration analyzer tabs **Standard recommendations**, **Strict recommendations**, **Configuration drift analysis and history** (90 days, unified auditing); applies to all cloud mailboxes (EOP) | https://learn.microsoft.com/en-us/defender-office-365/configuration-analyzer-for-security-policies |
| Report Message and Report Phishing add-ins in maintenance mode and to be deprecated | https://learn.microsoft.com/en-us/defender-office-365/submissions-users-report-message-add-in-configure (verbatim) |
| Tenant Allow/Block List expiry: domain, file and URL blocks 30 days by default; spoofed senders and IPs never expire | https://learn.microsoft.com/en-us/defender-office-365/tenant-allow-block-list-about (verbatim) |
| **Settings** > **Identities** > **On-premises** > **Sensor management**: columns Type, Version, Health status, Delayed update; Delayed update = 72 h; v2.x auto-update; v3.x updates via Windows Update | https://learn.microsoft.com/en-us/defender-for-identity/sensor-settings |
| **Health issues notifications** (v2.x only) | https://learn.microsoft.com/en-us/defender-for-identity/notifications |
| **Assets** > **Identities**: Tags (Sensitive), Criticality level | https://learn.microsoft.com/en-us/defender-for-identity/identity-inventory |

### Sentinel, Purview
| Cmdlet / path | Evidence |
|---|---|
| **Setup & configuration** > **Data & connectors** > **Overview** (preview); "Connectors that need attention" | https://learn.microsoft.com/en-us/azure/sentinel/monitor-data-connector-health (verbatim) |
| `Heartbeat` table | https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/heartbeat |
| **SOC optimization**; **Your Optimizations**; **Coverage** type | https://learn.microsoft.com/en-us/azure/sentinel/soc-optimization/soc-optimization-access |
| **Microsoft Sentinel** > **Threat management** > **MITRE ATT&CK** (preview); **Simulated rules** | https://learn.microsoft.com/en-us/azure/sentinel/mitre-coverage |
| Log Analytics agent retired 31 August 2024; **AMA migration tracker** workbook | https://learn.microsoft.com/en-us/azure/sentinel/ama-migrate |
| **Content management** > **Repositories** (GitHub, Azure DevOps) | https://learn.microsoft.com/en-us/azure/sentinel/ci-cd |
| SentinelHealth reason "The analytics rule is disabled and was not executed." | https://learn.microsoft.com/en-us/azure/sentinel/monitor-analytics-rule-integrity |
| `Get-DlpCompliancePolicy`, `Get-Label`, `Get-LabelPolicy` (Security & Compliance PowerShell) | https://learn.microsoft.com/en-us/powershell/module/exchange/get-dlpcompliancepolicy ; .../get-label ; .../get-labelpolicy |
| **Solutions** > **Data Lifecycle Management** > **Explorers** > **Content explorer**; Content Explorer List viewer / Content viewer roles | https://learn.microsoft.com/en-us/purview/data-classification-content-explorer |
| Compliance Manager template **Australia - ASD Essential 8 Maturity Level 2**; A5/E5/G5 get three premium regulations | https://learn.microsoft.com/en-us/purview/compliance-manager-regulations-list |
| **Solutions** > **DSPM for AI (classic)**: data risk assessments for oversharing | https://learn.microsoft.com/en-us/purview/dspm-for-ai |
| **Solutions** > **DSPM**: suggested prioritised actions per outcome | https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about |

## Uncertain or worth a reviewer's look

1. **Licence tiers I could not verify, so I left them out:** Purview Content explorer, DSPM and DSPM for AI (likely E5-level), and Sentinel/Purview controls generally. Exposure Management controls use "(Exposure Management)" to match the existing Defender XDR page; the prerequisites page lists Microsoft 365 E5, E3 with add-ons, or Defender suite.
2. **`Get-ADDomainController` properties** `Site`, `OperatingSystem` and `IsReadOnly` aren't listed on the cmdlet page. The page says all properties are returned and suggests `Get-Member` to list them. These are the standard ADDomainController object properties.
3. **`Heartbeat` table:** the reference page describes it as written by "Log Analytics agents". I've assumed the Azure Monitor Agent also writes heartbeats; check before publishing.
4. **Entra Connect sync-alert test** stops the sync service on the active server. That's only safe in a maintenance window, and I didn't verify how quickly Connect Health alerts.
5. **Connect Health licence:** one Microsoft page says P1 and another says P1 or P2. I kept the existing "(Entra ID P1)" wording.
6. **MSRC subscription path:** I verified that the "Security Update Guide Notifications" product exists, but not the exact profile-menu click path, so the pages name the service only.
7. **Existing site inconsistency (not changed):** the framework.md E8 table says workstation and other-server OS scans are "Weekly". E8 ML2 and ML3 say **fortnightly** ("at least fortnightly … workstations, non-internet-facing servers"). Worth fixing in framework.md.
8. **Capability link text** (e.g. "Attack surface discovery", "Vulnerability management as a service") is my guess at the parallel pages' titles. The ids match the brief; update the link text if the final titles differ.
9. **Pages that didn't load:** `defender-for-identity/security-posture-assessments` (404, used `security-assessment` instead) and `entra/.../concept-microsoft-health-monitoring-alerts` (404, so I didn't add Entra Health alerts). `security-assessment` is also the source for "Secure Score > Recommended actions, category Identity".
