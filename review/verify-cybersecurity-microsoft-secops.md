# Verification log: cybersecurity-microsoft-secops.md

Checked on 2026-12-12 against live Microsoft Learn, ASD (cyber.gov.au) and CISA ScubaGear (GitHub) pages. File edited: `guide/content/cybersecurity-microsoft-secops.md`. No headings, anchors, front matter or internal links changed.

## Changes (12)

1. **Licensing table, Sentinel row**
   - Old: "Some sources, such as Microsoft 365 audit logs and Defender alerts, are free to ingest."
   - New: "Some sources, such as Office 365 (Exchange, SharePoint and Teams) audit logs and Defender alerts, are free to ingest."
   - Reason: Only the OfficeActivity (Exchange, SharePoint, Teams) audit data is free. Not all Microsoft 365 audit data is free. Entra ID logs are paid.
   - Evidence: https://learn.microsoft.com/en-us/azure/sentinel/billing (Free data sources)

2. **Licensing table, Purview Audit (Premium) row**
   - Old: "extra events such as `MailItemsAccessed` sensitivity labels"
   - New: "extra audit detail, such as the sensitivity label on `MailItemsAccessed` records"
   - Reason: `MailItemsAccessed` is now logged by default (Audit Standard). Premium adds the SensitivityLabel *property* to it. The old wording was garbled.
   - Evidence: https://learn.microsoft.com/en-us/purview/audit-solutions-overview (Audit (Premium) activity properties) and https://learn.microsoft.com/en-us/purview/audit-mailboxes (MailItemsAccessed logged by default)

3. **Defender XDR > Monitor and detect, classify alerts**
   - Old: "This feeds Defender's detection tuning and keeps your metrics honest."
   - New: "Microsoft uses classifications to improve detection quality, and they keep your metrics honest."
   - Reason: Aligned with the source's wording ("Classifying alerts helps Microsoft Defender XDR improve its detection quality"). "Detection tuning" could be confused with alert tuning rules.
   - Evidence: https://learn.microsoft.com/en-us/defender-xdr/investigate-alerts

4. **Defender for Endpoint > Patch and lifecycle, unsupported OS**
   - Old: "Defender keeps updating on unsupported Windows, but the operating system gets no security fixes."
   - New: "Defender can't make up for an operating system that no longer gets security fixes."
   - Reason: The general claim that Defender keeps updating on unsupported Windows isn't supported by the cited sources. (Microsoft Learn documents this only for specific products, such as the MDI sensor.)
   - Evidence: no source supports the original. Server 2016 date confirmed at https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2016

5. **Defender for Endpoint > Harden, ASR bullet**
   - Old: "Block Office and PDF reader child processes"
   - New: "Block Office and Adobe Reader child processes"
   - Reason: The ASR rule is "Block Adobe Reader from creating child processes". It doesn't cover other PDF readers. The E8 mapping (user application hardening, ML2: Office/PDF software blocked from creating child processes, executable content, code injection) is correct.
   - Evidence: https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference and https://www.cyber.gov.au/publication/essential-eight-maturity-model

6. **Defender for Office 365 > Keep current, licensing**
   - Old: "This includes users of shared mailboxes"
   - New: "This includes shared mailboxes that benefit"
   - Reason: The licensing terms require licences for "Shared mailboxes that benefit from Defender for Office 365 protections" (plus any user who accesses a protected mailbox).
   - Evidence: https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-defender-service-description (Licensing terms)

7. **Defender for Office 365 > Keep current, Configuration analyzer**
   - Old: "Microsoft updates the Standard and Strict settings over time. Configuration analyzer shows where custom policies have fallen behind."
   - New: "Configuration analyzer shows where custom policies are weaker than the Standard and Strict settings, and tracks configuration drift over time."
   - Reason: None of the current preset, recommended settings or Configuration analyzer pages state that Microsoft updates the Standard and Strict settings over time. Reworded to what Configuration analyzer is documented to do.
   - Evidence: https://learn.microsoft.com/en-us/defender-office-365/configuration-analyzer-for-security-policies

8. **Defender for Office 365 > Harden, Standard preset**
   - Old: "Preset policies apply Microsoft's recommended settings and stay current."
   - New: "Preset policies apply Microsoft's recommended settings, and almost none of their settings can be changed."
   - Reason: The "stay current" (auto-update) claim isn't on the current page. The page does say "virtually all of the settings in preset security policies aren't configurable".
   - Evidence: https://learn.microsoft.com/en-us/defender-office-365/preset-security-policies

9. **Sentinel warning callout**
   - Old: "Moving is free and doesn't change your data or billing."
   - New: "Moving has no extra cost, and your logs stay in your Log Analytics workspace."
   - Reason: The move has no extra cost and log storage in Log Analytics doesn't change. However, the move does change some data handling: Defender XDR data-privacy policies apply, and alerts and incidents are no longer CMK-encrypted. So "doesn't change your data" overstated it.
   - Evidence: https://learn.microsoft.com/en-us/azure/sentinel/move-to-defender

10. **Sentinel > Harden, retention**
    - Old: "Analytics data is kept free for 90 days."
    - New: "Analytics-tier retention is free for up to 90 days."
    - Reason: Default analytics retention is 30 days, and you can extend it to 90 days free. The old wording implied 90 days is the default.
    - Evidence: https://learn.microsoft.com/en-us/azure/sentinel/manage-table-tiers-retention and https://learn.microsoft.com/en-us/azure/sentinel/billing

11. **Sentinel > Monitor and detect, UEBA**
    - Old: "ASD recommends behavioural analytics to find attackers..."
    - New: "ASD recommends considering user and entity behavioural analytics to find attackers..."
    - Reason: The ASD wording is "recommend that organisations consider implementing user and entity behavioural analytics capabilities".
    - Evidence: https://www.cyber.gov.au/publication/best-practices-for-event-logging-and-threat-detection

12. **Purview > Harden, copy audit logs to Sentinel**
    - Old: "Microsoft 365 audit data is free to ingest into Sentinel"
    - New: "Exchange, SharePoint and Teams audit data is free to ingest into Sentinel"
    - Reason: Same as change 1.
    - Evidence: https://learn.microsoft.com/en-us/azure/sentinel/billing

## Omissions

No additions made. The chapter covers what a Microsoft security engineer would expect for these six products within its stated scope. Defender for Cloud Apps has no section of its own, which looks like a scope decision rather than an error.

## Claims confirmed (one line each)

### Intro and licensing
- Microsoft 365 E5 Security and E5 Compliance are now the Microsoft Defender Suite and Microsoft Purview Suite: https://www.microsoft.com/licensing/guidance/Security-Suites
- MDE P1 is in Microsoft 365 E3. MDE P2 is in M365 E5, Defender Suite, Windows 10/11 Enterprise E5 and standalone: Microsoft Defender service description
- Server licences (Defender for Servers P1/P2, MDE for Servers) are required. Microsoft recommends Defender for Servers Plan 2 for most organisations: https://learn.microsoft.com/en-us/defender-endpoint/onboard-server
- Defender for Business is included in Business Premium (up to 300 users): Microsoft Defender service description
- MDO P1 is in M365 E3, Business Premium and Office 365 E3 (O365/M365 E3 since 1 July 2026). P2 is in M365 E5, O365 E5 and Defender Suite: https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-advanced-threat-protection-service-description
- MDI licences are M365 E5, EMS E5, Defender Suite and standalone: Microsoft Defender service description; deploy-sensor-v3
- Sentinel pricing is pay-as-you-go or commitment tiers: Sentinel billing
- Audit (Premium) is in M365 E5, O365 E5, Purview Suite and the E5 eDiscovery & Audit add-on. The 10-year add-on is per user: Purview service description; audit-solutions-overview
- DLP for EXO/SPO/ODB is in M365 E3/E5 and Business Premium. Teams and endpoint DLP need M365 E5, Purview Suite or E5 IP&G: Purview service description
- Secure Score covers Defender, Entra ID, Exchange Online, Teams and more: https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score

### Defender XDR portal and RBAC
- Attack disruption and threat analytics need MDE P2. Licences are under Billing > Licenses: https://learn.microsoft.com/en-us/defender-xdr/prerequisites
- Unified RBAC became the default for new MDO P2 organisations from July 2026 (MC1246006): https://learn.microsoft.com/en-us/defender-xdr/manage-rbac
- Workloads must be activated, and the old model applies until then. Sentinel is activated per workspace: manage-rbac
- Security Administrators keep their rights. The Authorization permission delegates role management: manage-rbac
- Sentinel pages honour ARM roles, and service principals aren't supported in URBAC: manage-rbac
- DLP and IRM are governed by Purview RBAC, not Defender URBAC: manage-rbac
- Device group path is System > Settings > Endpoints > Device groups. Full is recommended, Semi still triggers disruption, and "no automated response" is for a limited number of devices only: https://learn.microsoft.com/en-us/defender-xdr/configure-attack-disruption
- Disruption prerequisites are Standard discovery, MDI LocalSystem action account and the MDCA M365 connector with all boxes ticked. Automation that re-enables accounts can interfere: configure-attack-disruption
- Email remediation actions always await approval in the Action center: https://learn.microsoft.com/en-us/defender-xdr/m365d-configure-auto-investigation-response
- Entra ID Protection alert setting is under Settings > Microsoft Defender XDR > Alert service settings. Default is High-risk detections only, with High + Medium and All detections as options: investigate-alerts
- Alert tuning and built-in tuning rules, classification values and critical asset auto-tagging by Exposure Management: investigate-alerts
- Exposure Management (read)/(manage) permissions for Secure Score, and the alternate mitigation / third-party status: microsoft-secure-score
- Advanced hunting keeps 30 days: network-protection (Advanced hunting section); manage-table-tiers-retention

### Defender for Endpoint
- Configuration protection is in preview. Intune shows "Configuration protection (Device)" and Microsoft recommends choosing one of tamper or configuration protection: https://learn.microsoft.com/en-us/defender-endpoint/secure-controlled-configuration
- Tamper protection covers real-time, behaviour monitoring, cloud protection and exclusions. Via Intune it needs DisableLocalAdminMerge. Troubleshooting mode, the TamperingAttempt event and the "Turn on Tamper Protection" recommendation: tamper-protection-overview
- Advanced features path, live response settings, "Allow unsigned script execution in live response", authenticated telemetry and device groups in P1/P2: https://learn.microsoft.com/en-us/defender-endpoint/advanced-features
- Modern unified solution for 2012 R2/2016 (expanded features vs MMA) and KB5005292: onboard-server
- Minimum platform/engine versions and AMProductVersion/AMEngineVersion via Get-MpComputerStatus: edr-in-block-mode; tamper-protection-overview
- Windows Server 2016 extended support ends 12 January 2027: Microsoft lifecycle / Windows Server blog
- Three standard protection rules, and the LSASS rule isn't needed with LSA protection: ASR rules reference
- Cloud-delivered protection is required by tamper protection (portal), EDR in block mode and several ASR rules: tamper-protection-overview; edr-in-block-mode; ASR reference
- Win32 API calls from Office macros is an ML2 requirement for restrict Microsoft Office macros: E8 maturity model
- Network protection block mode is needed for indicators and WCF in non-Edge browsers. AllowNetworkProtectionOnWinServer, Convert warn verdict to block, ExploitGuardNetworkProtectionBlocked, and the QUIC/ECH requirement: network-protection
- EDR in block mode is P2, and ASR, network protection and indicators need active mode: edr-in-block-mode
- Standard discovery is the default and finds workstations, servers and network devices. Contain device needs it: device-discovery; configure-attack-disruption
- E8 automated asset discovery at least fortnightly falls under patch applications/OS: E8 maturity model

### Defender for Office 365 / EOP
- "Built-in security features for all cloud mailboxes" naming, and the P1/P2 feature split (Threat Explorer, AIR, priority account protection, AST in P2): mdo-about
- Built-in protection for users outside Standard/Strict, impersonation limits of 350 users and 50 custom domains, accepted domains automatic, Strict quarantines more bulk/spam: preset-security-policies
- Priority account protection is on by default (P2), and Microsoft recommends not turning it off: priority-accounts-turn-on-priority-account-protection
- Safe Attachments toggle name, Set-SPOTenant -DisallowInfectedFileDownload and the "Detected malware in file" alert: safe-attachments-for-spo-odfb-teams-configure
- Defender for Office 365 and Exchange Online permissions toggles, and EXO/SCC PowerShell still using Exchange roles: manage-rbac; safe-attachments-for-spo-odfb-teams-configure
- DMARC none → quarantine → reject, parked domains and *.onmicrosoft.com `v=DMARC1; p=reject`, Honor DMARC record policy, ARC sealers preferred, dedicated DMARC report mailbox: email-authentication-dmarc-configure
- "Monitor reported messages in Outlook", built-in Report button, Microsoft and reporting mailbox, SecOps mailbox in advanced delivery, exclude from DLP: submissions-user-reported-messages-custom-mailbox
- ScubaGear v2.0.0 (22 Oct 2026) introduced the Security Suite baseline. defender.md is no longer in the baselines folder: GitHub cisagov/ScubaGear (baselines listing, latest release)
- SCuBA MS.SECURITYSUITE.6.2 (allowed domains SHALL NOT), 8.1/8.2 (IP allow lists/safe lists SHOULD NOT) and 4.1 (alert names as listed): securitysuite.md
- SCuBA MS.EXO.1.1 (automatic forwarding to external domains SHALL be disabled): exo.md

### Defender for Identity
- v3.x is for Windows Server 2019+, uses MDE onboarding or onboarding without MDE, and needs the September 2026 CU / sensor 3.0.10+. LocalSystem only, "Automatically use the sensor's local system account", Test-MdiReadiness on Identities > Tools, remove workspace DSA after full migration: deploy-sensor-v3
- v2.x supports RODCs, AD FS (not WAP), online AD CS CA and active+staging Entra Connect. High Performance power plan, fully allocated VM memory, LSO disabled on VMware. 2012 R2/2016 sensors keep reporting but some features may not work: prerequisites-sensor-version-2
- LocalSystem is the recommended default. gMSA should not be reused on non-DCs or as the DSA. Permissions are reset password/pwdLastSet and userAccountControl: manage-action-accounts
- Health issues path, Sensor stopped communicating / service failed to start / Sensor outdated, NTLM 8004, ADSync DB permission, 7-day suppression and reopen to auto-close, Automatic Windows auditing configuration under Settings > Identities > Advanced features: health-alerts
- ASD AD guidance covers Kerberoasting and password spraying (and DCSync): https://www.cyber.gov.au/publication/detecting-and-mitigating-active-directory-compromises
- E8 "privileged user account and security group management events are centrally logged" (restrict administrative privileges, ML2): E8 maturity model

### Sentinel
- Azure portal support ends 31 March 2027, redirection is already in place, and there's no extra cost: microsoft-sentinel-defender-portal; move-to-defender
- Primary workspace only gets XDR alerts and correlation. Automation rules using description, title or incident provider need changes. Fusion is replaced by the Defender correlation engine. Microsoft incident creation rules are deactivated. IdentityInfo loses table-level RBAC: move-to-defender
- Built-in roles, resource-group scope, roles cumulative, Owner/Contributor/Log Analytics roles grant broad access, the playbook service-account resource group caveat, and resource-context/table-level RBAC: roles
- Changing tables needs workspaces/write and tables/write (e.g. Log Analytics Contributor). Data Lake tier stops analytics rules, custom detections and hunting. Total retention is up to 12 years: manage-table-tiers-retention
- SentinelHealth is free and SentinelAudit is billable, with _SentinelHealth()/_SentinelAudit() and analytics rule change auditing: health-audit
- Free sources are Azure Activity, OfficeActivity (Exchange/SPO/Teams) and Defender/Entra ID Protection alerts. Entra ID raw logs are paid: billing
- Windows Security Events via AMA writes to SecurityEvent. Common is a full user audit trail, and Minimal omits sign-out 4634: windows-security-event-id-reference
- ASD: incidents can take up to 18 months to discover, and only personnel with a justified requirement should modify or delete logs: best-practices-for-event-logging-and-threat-detection

### Purview
- Auditing is not on by default for Business Basic/Standard/Premium. Get-AdminAuditLogConfig UnifiedAuditLogIngestionEnabled, the Audit Logs role in Compliance Management and Organization Management, and Search-UnifiedAuditLog -Operations Set-AdminAuditLogConfig: audit-log-enable-disable
- SCuBA MS.SECURITYSUITE.5.1 requires UAL, and 5.2 requires 3 months searchable and 12 months retrievable: securitysuite.md
- Mailbox auditing is on by default (AuditDisabled False). Customising stops new default actions. Set-Mailbox -DefaultAuditSet Admin,Delegate,Owner restores them. Set/Get-MailboxAuditBypassAssociation: audit-mailboxes
- Attack disruption needs MailItemsAccessed and UpdateInboxRules (plus MoveToDeletedItems, SoftDelete, HardDelete): configure-attack-disruption
- Audit Standard keeps 180 days. Premium keeps Entra ID/Exchange/SharePoint/OneDrive for 1 year, others 180 days, with custom retention policies and a 10-year per-user add-on: audit-solutions-overview
- Set-SPOTenant -EnableAIPIntegration $true, label-encrypted files not processed by DLP/search/eDiscovery until enabled, test users first (one hour, then one day), "Removed/Changed sensitivity label" audit events: sensitivity-labels-sharepoint-onedrive-files
- Simulation-mode DLP alerts stay in the simulation tab and don't flow to Defender: dlp-simulation-mode-learn
