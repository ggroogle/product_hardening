# Verification log 2: Microsoft SecOps product pages (2026-12-12)

Second fact-check after the one-line condensing (see rewrite-microsoft-secops.md). Pages: microsoft-defender-xdr.md, microsoft-defender-endpoint.md, microsoft-defender-office.md, microsoft-defender-identity.md, microsoft-sentinel.md, microsoft-purview.md (all in guide/content/products/). Live pages were fetched on 2026-12-12; most Microsoft Learn pages were updated 5–8 December 2026. The original pre-rewrite text (git 55dc9de) was compared control by control. Front matter, `::: sources` blocks and internal links are unchanged. build.py was not run.

## Changes (13)

### microsoft-defender-endpoint.md

1. **Scope (log flag 2).** "…on Windows clients and servers, with notes for macOS and Linux." → "…on Windows clients and servers." Reason: the page has no macOS or Linux content. The claim was already in the original.

### microsoft-purview.md

2. **Remove mailbox audit bypass (added item 9).** `-AuditByPassEnabled $false` → `-AuditBypassEnabled $false`. Reason: the `$false` form is documented verbatim as Example 2 ("removes the bypass association"), and the parameter is spelled `AuditBypassEnabled` in the cmdlet reference. PowerShell ignores case, so the old form also worked. Evidence: https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/set-mailboxauditbypassassociation
3. **Review DLP alerts in the Defender portal incident queue.** Added: "Since October 2026 a built-in alert tuning rule shows DLP signals as behaviours, not alerts: disable it in **Settings** > **Microsoft Defender XDR** > **Alert tuning**." Reason: by default, DLP alerts no longer appear in the incident queue ("A built-in alert tuning rule for DLP signals took effect in early October 2026… they don't generate alerts or appear in the incident queue"). Evidence: https://learn.microsoft.com/en-us/defender-xdr/dlp-investigate-alerts-defender

### microsoft-defender-xdr.md

4. **Keep Defender data beyond 30 days in Microsoft Sentinel.** "Advanced hunting keeps 30 days by default." → "Advanced hunting keeps 30 days by default (90 days for supported data with Integrated Security Operations Center on Defender Suite, Microsoft 365 E5 or E7)." Reason: the docs now give E5-level tenants 90 days ("With ISOC, customers who have an eligible Microsoft Defender Suite, Microsoft 365 E5, or Microsoft 365 E7 license receive 90 days of included retention"). Evidence: https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview

### microsoft-defender-office.md

5. **Apply the Standard preset policy to all recipients.** Tag "(Defender for Office 365 P1)" → "(EOP; Defender for Office 365 P1 for its Safe Links, Safe Attachments and impersonation settings)". "Users outside Standard and Strict get only default policies…" → "Users outside preset and custom policies get only default policies…". Reason: EOP-only tenants can apply the Standard preset too, and the Defender for Office 365 parts apply only with a Defender for Office 365 licence. Custom policies sit between the preset policies and Built-in protection in the order of precedence. Evidence: https://learn.microsoft.com/en-us/defender-office-365/preset-security-policies
6. **Turn off automatic forwarding to external domains.** Old: "(outbound spam policy). SCuBA requires it." New: "Outbound spam policy **Automatic forwarding rules**: **Off - Forwarding is disabled**, not **Automatic - System-controlled**. SCuBA requires it (its steps clear **Allow automatic forwarding** on remote domains)." Reason: SCuBA MS.EXO.1.1v2 implements the control through remote domains, not the outbound spam policy. Microsoft says to set On or Off explicitly because the behaviour of Automatic varies by organisation. Evidence: https://learn.microsoft.com/en-us/defender-office-365/outbound-spam-policies-external-email-forwarding · https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/exo.md

### microsoft-sentinel.md

7. **Rewrite automation rules.** Old: "Rewrite automation rules that break after onboarding. Rules that use incident title or description, or filter on incident provider. Use analytics rule names and tags instead." New: "Rewrite automation rules that break or widen after onboarding. Incident titles can change and incidents lose their description: use analytics rule names and tags instead. Rules that filtered on incident provider now also run on Defender XDR incidents." Reason: the provider condition is removed, so those rules don't break. They run on more incidents. The error was already in the original. Evidence: https://learn.microsoft.com/en-us/azure/sentinel/move-to-defender
8. **Connect the Defender XDR connector.** "Enabled automatically when you onboard to the Defender portal." → "Onboarding to the Defender portal does both automatically." Reason: onboarding also turns off Microsoft incident creation rules, not just the connector. Evidence: https://learn.microsoft.com/en-us/azure/sentinel/microsoft-365-defender-sentinel-integration · move-to-defender
9. **Connect the free Microsoft sources first.** "Microsoft 365 (Exchange, SharePoint and Teams audit logs)" → "Office 365 audit logs (SharePoint, Exchange admin and Teams activity)". Reason: the free source covers Exchange **admin** activity, not all Exchange audit data. Evidence: https://learn.microsoft.com/en-us/azure/sentinel/billing

### microsoft-defender-identity.md

10. **Keep v2.x sensors on supported versions.** **Sensor outdated** → **Sensor outdated (v2)**. Reason: this is the exact health issue name, and a separate "Sensor outdated (v3)" now exists. Evidence: https://learn.microsoft.com/en-us/defender-for-identity/health-alerts
11. **Run `Test-MdiReadiness.ps1`.** "Checks auditing, permissions and connectivity. Also on **Identities** > **Tools**." → "Checks your environment against the prerequisites. Also on **Identities** > **Tools** (preview)." Reason: the docs only say the script checks prerequisites, and the Tools page is marked preview. Evidence: https://learn.microsoft.com/en-us/defender-for-identity/deploy/prerequisites-sensor-version-2
12. **v2.x gMSA action account.** "Reset-password and `userAccountControl` rights only." → "Only reset password and read/write `pwdLastSet` and `userAccountControl` on users (optionally group `members`)." Reason: the documented permission set also includes `pwdLastSet` (force password reset) and an optional group `members` right. Evidence: https://learn.microsoft.com/en-us/defender-for-identity/deploy/manage-action-accounts
13. **Entra Connect database.** "Grant the sensor read access to the Entra Connect (ADSync) database." → "Grant v2.x sensors access to the Entra Connect (ADSync) database when it's on an external SQL Server. Also grant execute on its stored procedures; …". Reason: Microsoft documents this only for v2.x sensors with an external SQL instance, and it needs execute on stored procedures as well as read access. Evidence: https://learn.microsoft.com/en-us/defender-for-identity/deploy/prerequisites-sensor-version-2

## Added items from the rewrite log (task 1)

All 9 added items are confirmed. None were removed.

- **ASR rule names (7), confirmed verbatim** as the rule headings and Intune names on the ASR rules reference (updated 2026-12-05): Block abuse of exploited vulnerable signed drivers (Device); Block credential stealing from the Windows local security authority subsystem; Block persistence through WMI event subscription; Block all Office applications from creating child processes; Block Adobe Reader from creating child processes; Block Office applications from creating executable content; Block Office applications from injecting code into other processes. The page also confirms:
  - The first three are the "Standard protection rules".
  - The LSASS rule "isn't required" where LSA protection is on.
  - Block Win32 API calls from Office macros is named exactly.

  Evidence: https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference
- **`Set-Mailbox -Identity <mailbox> -DefaultAuditSet Admin,Delegate,Owner`**: confirmed. It is the documented example for restoring all three sign-in types. Evidence: https://learn.microsoft.com/en-us/purview/audit-mailboxes
- **`Set-MailboxAuditBypassAssociation … $false`**: confirmed in the cmdlet reference. The parameter spelling was corrected; see change 2.

## Flagged claims from the rewrite log (task 2)

1. **XDR: attack disruption and threat analytics need Defender for Endpoint Plan 2.** Confirmed, no change. The prerequisites page says: "Automatic attack disruption requires Microsoft Defender for Endpoint Plan 2" and "Threat analytics also requires Defender for Endpoint Plan 2." https://learn.microsoft.com/en-us/defender-xdr/prerequisites
2. **Defender for Endpoint scope: "notes for macOS and Linux".** Removed; see change 1.
3. **`DisableLocalAdminMerge` is needed for tamper protection through Intune.** Confirmed, no change. Under "Requirements for Windows management methods > Microsoft Intune", the docs say "Set DisableLocalAdminMerge to `true` on devices." https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-overview
4. **ASR "(Defender for Endpoint P1)" tags.** Kept. ASR rules are a Defender Antivirus feature on any Windows edition. Defender for Endpoint provides "centralized management, reporting, and alerting", and P1 is the lowest Defender for Endpoint tier that includes ASR. This matches the guide's convention of tagging the managed licence tier.
5. **Purview: "SCuBA: 3 months searchable, 12 months retrievable".** Confirmed. MS.SECURITYSUITE.5.2v1: "Audit logs SHALL be retained and searchable for a minimum of 3 months and retrievable for a minimum of 12 months." https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/securitysuite.md
6. **Purview: auditing isn't on by default in Business Basic, Standard or Premium.** Confirmed: "Auditing isn't enabled by default for Small and Medium Business (SMB) licenses, including Microsoft 365 Business Basic, Business Standard, and Business Premium." https://learn.microsoft.com/en-us/purview/audit-log-enable-disable

## Meaning check (task 3)

All 116 controls were compared with the 55dc9de text. The condensing kept every licence tag, retention period, "not" and scope qualifier, and no controls were wrongly merged. Every change above corrects an error that was already in the original or that came from a doc update after the earlier check. None were introduced by the condensing.

## Confirmed without change (task 4, one line each)

**Defender XDR**
- Unified RBAC: the old model applies until each workload is activated, and Sentinel is activated per workspace. Unified RBAC is the default for new Defender for Office 365 Plan 2 organisations from July 2026. Security Administrators keep their rights. The Authorization permission exists. ARM roles are still honoured. Service principals aren't supported. (manage-rbac)
- Device groups and Defender for Identity scoped access. (manage-rbac)
- **Full - remediate threats automatically** at **System** > **Settings** > **Endpoints** > **Device groups**: Semi still allows attack disruption, and No automated response is for a limited number of devices only. (configure-attack-disruption)
- Attack disruption prerequisites: Standard discovery, the domain controller's LocalSystem account, every Office 365 connector checkbox selected, and the warning about automation that re-enables accounts. (configure-attack-disruption)
- Alert tuning and built-in rules. **Settings** > **Microsoft Defender XDR** > **Alert service settings**: default **High-risk detections only**, other options **High + Medium** and **All detections**. (investigate-alerts)
- Secure Score third-party and alternate-mitigation statuses, and **Exposure Management (read)/(manage)**. (microsoft-secure-score)
- Email remediation actions always wait for approval. (m365d-configure-auto-investigation-response)
- Alert classifications. Exposure Management tags critical assets automatically. **Billing** > **Licenses**.

**Defender for Endpoint**
- Plan 1 and Plan 2 don't include server licences, and Defender for Servers Plan 2 is recommended. KB5005292 and the modern unified solution vs MMA. (onboard-server)
- Windows Server 2016 extended support ends 12 January 2027. (lifecycle)
- Tamper protection: **Settings** > **Endpoints** > **Advanced features**, the settings it protects, exclusions, troubleshooting mode (four hours), `TamperingAttempt` in `DeviceEvents`, and the **Turn on Tamper Protection** recommendation. (tamper-protection-overview, troubleshooting-mode-enable)
- Configuration protection: preview, **Configuration protection (Device)** in Intune, and "select one or the other". (secure-controlled-configuration)
- Cloud-delivered protection is needed for tamper protection in the portal, for EDR in block mode, and for several ASR rules.
- EDR in block mode: Plan 2. ASR rules, network protection and indicators work only in active mode. (edr-in-block-mode)
- Network protection: block mode is needed for indicators and web content filtering outside Edge. `AllowNetworkProtectionOnWinServer`, **Convert warn verdict to block**, QUIC/ECH, and `ExploitGuardNetworkProtectionBlocked`. (network-protection)
- Authenticated telemetry and **Allow unsigned script execution in live response**. (advanced-features)
- Device groups in Plan 1 and Plan 2. Standard discovery is the default. `Asr…Audited` action types. `Get-MpComputerStatus` `AMProductVersion`/`AMEngineVersion`.

**Defender for Office 365**
- EOP's new name. Licensing for shared mailboxes and SharePoint, OneDrive and Teams users. Configuration analyzer and drift tracking.
- Security Suite baseline replaced the Defender baseline in ScubaGear v2.0.0. The SCuBA allowed-domain, IP allow list and safe list wording.
- Email & collaboration toggles. Admin-only release of malware and high-confidence phishing.
- Priority account protection (Plan 2, on by default). Impersonation limits of 350 users and 50 domains (Plan 1).
- **Turn on Defender for Office 365 for SharePoint, OneDrive, and Microsoft Teams** and `Set-SPOTenant -DisallowInfectedFileDownload $true`.
- DMARC rollout, parked domains and `*.onmicrosoft.com`. Honor DMARC record policy (on by default, rejects on p=reject) and trusted ARC sealers.
- User-reported settings, the SecOps mailbox and the DLP exclusion. The four SCuBA alert names. **Detected malware in file**. Attack simulation training (Plan 2).

**Defender for Identity**
- Sensor v3.x on Windows Server 2019 or later, with the September 2026 cumulative update (3.0.10). Onboarding without Defender for Endpoint.
- Windows Server 2012 R2/2016 wording. **Automatically use the sensor's local system account**. The Directory Service Account gMSA and its removal after v3.x.
- RODC, AD FS (not WAP), online AD CS CAs, and active and staging Entra Connect servers.
- **Automatic Windows auditing configuration** at **Settings** > **Identities** > **Advanced features**, and NTLM event 8004.
- High Performance power plan, no dynamic memory, and LSO on VMware.
- Health issues path and names, seven-day suppression, and automatic closing.
- `IdentityDirectoryEvents`, `IdentityLogonEvents`, `IdentityQueryEvents`.

**Sentinel**
- 31 March 2027, the redirects, no extra cost, and data staying in Log Analytics. Primary workspace correlation.
- Content hub. Windows Security Events via AMA → `SecurityEvent`.
- Responder, Contributor and Playbook Operator roles, assigned at resource group scope; roles are cumulative. Broad Azure roles grant Sentinel access.
- Log Analytics Contributor-level rights to change retention. `IdentityInfo` loses table-level RBAC. Playbook resource-group permissions.
- **Common** vs **Minimal** (sign-out 4634). Fusion replaced.
- 90 days free and 12 years in the data lake. The Data Lake tier stops analytics and hunting.
- `SentinelHealth` (free) and `SentinelAudit` (billable), `_SentinelHealth()`/`_SentinelAudit()`. A scheduled rule on `SentinelHealth` or `Usage`.
- SOC optimisation.
- ASD on UEBA, justified log modification and deletion, and 18 months. (cyber.gov.au best-practices-for-event-logging-and-threat-detection)

**Purview**
- `Get-AdminAuditLogConfig | Format-List UnifiedAuditLogIngestionEnabled`. The Audit Logs role in Compliance Management and Organization Management. `Search-UnifiedAuditLog` for `Set-AdminAuditLogConfig`. (audit-log-enable-disable)
- `Get-OrganizationConfig | Format-List AuditDisabled` = False. `MailItemsAccessed` and `UpdateInboxRules` are audited by default. Customising actions stops new Microsoft-managed actions being added. (audit-mailboxes)
- Standard 180 days. Premium one year for Entra ID, Exchange, SharePoint and OneDrive, other services 180 days, retention policies, and the 10-year add-on. (audit-solutions-overview)
- `Set-SPOTenant -EnableAIPIntegration $true`. Labels: one hour, then a day.
- Simulation alerts don't reach Defender. DLP licensing (E3 vs E5-level). DLP and insider risk management use Purview RBAC. The label removal and change audit activity names.

## Unresolved or for editorial decision

1. **Configuration protection naming.** The tamper protection overview (updated 2026-12-08) calls the feature "Controlled configuration" and says the tamper protection setting "is renamed to controlled configuration". The configuration protection page (updated 2026-10-01) still says "Configuration protection" and **Configuration protection (Device)**. The page follows the second one. Re-check when Microsoft aligns the names.
2. **Purview, "Copy audit logs to Sentinel":** "Exchange, SharePoint and Teams audit data is free to ingest" is broadly right. The billing page specifies Exchange **admin** activity (the change 9 wording). Left unchanged because it doesn't alter the action.
3. **Purview, 12-month retention:** Premium's one-year default applies only to users with E5-level audit licences. Guests and non-E5 users stay at 180 days. The "(Purview Audit (Premium))" tag covers this, but the page doesn't say it outright.
4. **Not added (outside a minimal edit):**
   - The SCuBA Security Suite requires three more alerts: "Messages have been delayed", "Tenant restricted from sending unprovisioned email" and "Tenant restricted from sending email". The page says "Including".
   - Defender for Office 365 licensing also covers users of Microsoft 365 apps and Teams when Safe Links is on.
   - Unified RBAC for Email & collaboration requires Defender for Office 365 Plan 2 (no trials).
   - AIR in Defender for Endpoint stopped running as a separate investigation experience on 1 September 2026 (Action center page).
