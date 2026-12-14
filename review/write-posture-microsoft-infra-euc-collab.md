# Long-term posture and drift review: Microsoft infrastructure, EUC and collaboration

Date: 2026-12-15. Scope: `## Harden`, `## Validate` and `::: sources` in 12 files under `guide/content/products/`. Discover, Prioritise and Patch were not touched. `build.py` was not run.

In every file:
- `## Harden` now ends with `### Drift and posture`.
- Its first item is the platform control: "Watch for drift from a central platform: deploy <Tool> (<licence>)."
- Existing drift lines were moved into it with their wording unchanged.
- Validate gained one "Re-validate the security posture on a schedule (<Tool>)" item. SharePoint Online is the exception: an existing re-validation line was rewritten into that form.

## Evidence used (live pages, fetched 2026-12-15)

| Topic | Page (updated) | Key fact relied on |
|---|---|---|
| Defender for Cloud OS baseline | https://learn.microsoft.com/en-us/azure/defender-for-cloud/apply-security-baseline (8 Aug 2026) | Needs Defender for Servers Plan 2 plus the Azure Machine Configuration extension. Recommendation: "Vulnerabilities in security configuration on your Windows machines should be remediated (powered by Guest Configuration)". Results can be queried in Azure Resource Graph. |
| Defender for Servers plans | https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-servers-overview (5 Dec 2026) | Plan 2 only: OS baseline misconfigurations (MCSB); Defender Vulnerability Management premium features (Defender portal only); file integrity monitoring. |
| Defender Vulnerability Management baselines | https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-security-baselines (5 Dec 2026) | CIS (Windows 10, Windows 11, Windows Server 2008 R2+) and STIG benchmarks; changes identified in real time. Needs the Defender Vulnerability Management add-on or Standalone. Group Policy only, not Intune-set values. Constrained Language Mode must be off, or Defender for Endpoint scripts allowed through App Control. |
| Machine Configuration | https://learn.microsoft.com/en-us/azure/governance/machine-configuration/overview/01-overview-concepts (30 Oct 2026) | Audit; Apply and Monitor; Apply and Autocorrect. Covers Azure and Arc machines. Supports Windows Server 2012–2025 and Windows client 10–11. |
| Arc benefits | https://learn.microsoft.com/en-us/azure/azure-arc/servers/windows-server-management-overview (11 Nov 2026) | Machine Configuration, Change Tracking and Inventory, Update Manager and Best Practices Assessment cost nothing extra with Software Assurance or subscription attestation, or Windows Server pay-as-you-go. Without that, Machine Configuration and Change Tracking can be bought. |
| Azure Policy evaluation | https://learn.microsoft.com/en-us/azure/governance/policy/how-to/get-compliance-data (18 Mar 2026) | Standard re-evaluation every 24 hours; on-demand scans are available. |
| Azure Policy exemptions | https://learn.microsoft.com/en-us/azure/governance/policy/concepts/exemption-structure (4 Aug 2026) | `Waiver` / `Mitigated`, `expiresOn` (record kept, no longer honoured), `metadata` (requestedBy, approvedBy). "Regularly revisit your exemptions." |
| Defender for Cloud exemptions | https://learn.microsoft.com/en-us/azure/defender-for-cloud/exempt-resource (9 Nov 2026) | **Recommendations > Exempt**: optional expiration date; **Mitigated** or **Risk accepted**. |
| Secure score (Azure) | https://learn.microsoft.com/en-us/azure/defender-for-cloud/secure-score-security-controls (7 Jul 2026) | MCSB assigned by default. Each control is calculated every eight hours. Track over time with the **Secure Score Over Time** workbook. |
| Regulatory compliance | https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-regulatory-compliance-standards (17 Jun 2026) and https://learn.microsoft.com/en-us/azure/defender-for-cloud/assign-regulatory-compliance-standards (8 Aug 2026) | "Australian Government ISM Protected" (Azure) and "APRA CPS 234 2019" are available. Path: **Regulatory compliance > Manage compliance policies > Security policies**. Needs any Defender plan except Servers Plan 1 or APIs Plan 1. Compliance over time workbook; downloadable audit reports. |
| Governance rules | https://learn.microsoft.com/en-us/azure/defender-for-cloud/governance-rules (8 Aug 2026) | Defender CSPM. Owner from a tag or email; due in 7, 14, 30 or 90 days; weekly emails; overdue tasks to managers; Governance report. |
| SQL vulnerability assessment | https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-sql-on-machines-vulnerability-assessment (5 Dec 2026) | Scans every 12 hours, read-only; baseline; continuous export; exemptions. |
| SQL best practices assessment | https://learn.microsoft.com/en-us/sql/sql-server/azure-arc/assess (19 Oct 2026) | Software Assurance or pay-as-you-go only; Windows only. Default schedule Sunday 12:00 AM local. **New**/**Resolved**/**Trends**. Azure Policy definition name as quoted. Up to 10% CPU. |
| Intune security baselines | https://learn.microsoft.com/en-us/intune/device-security/security-baselines/overview (17 Nov 2026) | Windows baseline current 26H2. Older versions go read-only. CIS audit baseline is in preview (Intune Advanced Analytics). |
| Intune CIS audit | https://learn.microsoft.com/en-us/intune/device-security/security-baselines/cis-audit-baseline (3 Dec 2026) | Public preview. CIS Microsoft Intune for Windows 11 Benchmark v5.0.0, 404 settings, audit-only. **Audit report**; results in 24 hours or more. |
| Intune baseline monitoring | https://learn.microsoft.com/en-us/intune/device-security/security-baselines/monitor-baselines (17 Nov 2026) | Per setting status: Success, Error, Conflict. |
| AVD multi-session in Intune | https://learn.microsoft.com/en-us/intune/solutions/azure-virtual-desktop-multi-session (2 Dec 2026) | "Security baselines are available for Windows Enterprise multi-session" as settings-catalog values. Only certificate and device-tunnel VPN templates are supported; everything else reports Not applicable. |
| Tenant Configuration Management (TCM) | https://learn.microsoft.com/en-us/graph/unified-tenant-configuration-management-concept-overview (17 Nov 2026); https://learn.microsoft.com/en-us/entra/id-governance/tenant-governance/configuration-management (13 Nov 2026); https://techcommunity.microsoft.com/blog/microsoft-entra-blog/tenant-configuration-management-apis-are-now-generally-available/4513157 (23 Apr 2026) | APIs **GA** (v1.0). Workloads: Defender, Entra, Exchange Online, Intune, Purview, Teams. Agent and Copilot workloads are in preview. **SharePoint isn't supported.** Templates, remediation and applyOnce are preview. Monitors run every six hours. Snapshots are kept 7 days. The service principal needs read permissions. Portal: Entra admin center **Tenant governance**. |
| TCM monitor | https://learn.microsoft.com/en-us/graph/api/resources/configurationmonitor?view=graph-rest-1.0 | Default frequency six hours; `monitorOnly` mode. |
| TCM licensing | https://learn.microsoft.com/en-us/entra/id-governance/tenant-governance/licensing (8 Dec 2026) | Entra P1/P2: up to 30 monitors and 800 resources per tenant per day. Free tier: none. |
| TCM resource lists | https://learn.microsoft.com/en-us/graph/utcm-exchange-resources, …/utcm-intune-resources, …/utcm-teams-resources (25 Mar 2026) | Exchange: transportconfig, hostedoutboundspamfilterpolicy, remotedomain, sharingpolicy, casmailboxplan, dkimsigningconfig, organizationconfig, antiphishpolicy, safelinkspolicy. Intune: devicecompliancepolicywindows10, antivirus, ASR, EDR, applicationcontrol, roledefinition, roleassignment, deviceenrollmentplatformrestriction, Autopilot profiles. Teams: federationconfiguration (incl. `AllowTeamsConsumer`, `ExternalAccessWithTrialTenants`), meetingpolicy, meetingconfiguration, apppermissionpolicy. |
| Secure Score trends | https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score-history-metrics-trends (5 Dec 2026) | **Metrics & trends** > **Regression trend** ("points that have regressed because of configuration, user, or device changes"). |
| Purview alert policies | https://learn.microsoft.com/en-us/defender-xdr/alert-policies (8 Dec 2026) | Default policies: **Elevation of Exchange admin privilege** (E1/E3/E5) and **Unusual volume of external file sharing** (E5 or Defender for Office 365 P2). Path: **Email & collaboration > Policies & rules > Alert policy**. |
| ScubaGear | https://github.com/cisagov/ScubaGear (v2.0.0, 22 Oct 2026), docs/configuration/configuration.md, docs/execution/diff.md | `OmitPolicy` with `Rationale` and `Expiration` (yyyy-mm-dd). `Invoke-SCuBADiff -BeforePath -AfterPath` compares two ScubaResults.json files. |
| SharePoint change history | https://learn.microsoft.com/en-us/sharepoint/change-history-report (1 Jul 2026); …/sharepoint-advanced-management-features-copilot-license (18 Aug 2026); …/sharepoint-advanced-management-prerequisites (18 Aug 2026) | **Reports > Change history**: organisation and site settings, up to 180 days. Microsoft's best practice is to compare the reports with the desired state. Included with a Copilot licence or the SAM Plan 1 add-on. Needs audit logging. |
| SharePoint Health Analyzer | https://learn.microsoft.com/en-us/sharepoint/administration/configure-sharepoint-health-analyzer-rules (31 Mar 2025); https://learn.microsoft.com/en-us/sharepoint/technical-reference/amsi-protection-may-not-be-working | Rules are scheduled hourly, daily, weekly, monthly or on demand; scope is all servers or any server. Path: **Monitoring > Health Analyzer > Review rule definitions**. The AMSI rule applies to 2016, 2019 and Subscription Edition. |
| Exchange Health Checker | https://microsoft.github.io/CSS-Exchange/Diagnostics/HealthChecker/ (29 Oct 2025); …/RunHCViaSchedTask/ (13 Jan 2023) | Scheduled task, daily, weekly or monthly: `-ScriptUpdateOnly`, then the run, then `-BuildHtmlServersReport`. Dedicated account in View-Only Organization Management plus local Administrators. The check pages include AMSI, TLS, certificate and vulnerability checks. |

## Per file

### microsoft-windows-server.md
- **Platform:** Defender for Cloud OS baseline assessment (Defender for Servers Plan 2 + Machine Configuration; Arc on-premises). Evidence: apply-security-baseline.
- **Moved:** "Audit every server against the Azure compute security baseline (Azure Machine Configuration)" (from Configuration).
- **Added:**
  - "Measure servers against CIS or STIG benchmarks as well" (Defender Vulnerability Management baselines; add-on or Defender for Servers Plan 2).
  - "Give every baseline exception an owner and an expiry date (Azure Policy exemptions)".
- **Validate:** "Re-validate the security posture on a schedule (Defender for Cloud)".
- **Not moved:** "Apply the Microsoft security baseline and application control; correct drift" stays in Configuration because it is the baseline itself. The Validate line "Watch for configuration drift and unexpected change" stays where it is, since Validate lines weren't in scope to move.

### microsoft-hyper-v.md
- **Platform:** Defender for Cloud OS baseline assessment on hosts (Plan 2 through Arc).
- **Moved:** "Audit hosts against the Azure compute security baseline…".
- **Added:**
  - "Track changes to host software, services, files and registry (Azure Change Tracking and Inventory)".
  - "Give every host baseline exception an owner and an expiry date (Azure Policy exemptions)".
- **Validate:** "Re-validate … (Defender for Cloud)".

### microsoft-sql-server.md
- **Platform:** Microsoft Defender for SQL Servers on Machines (vulnerability assessment every 12 hours). Evidence: defender-for-sql-on-machines-vulnerability-assessment.
- **Moved:** "Set an approved vulnerability assessment baseline; treat new findings as drift".
- **Added:**
  - "Run the best practices assessment weekly (SQL Server enabled by Azure Arc; Software Assurance or pay-as-you-go)".
  - "Give accepted findings an expiry date (Defender for Cloud exemptions)".
- **Validate:** "Re-validate … (Defender for SQL Servers on Machines, best practices assessment)".

### microsoft-azure.md
- **Platform:** Defender for Cloud at management group scope (Foundational CSPM free; Defender CSPM for risk). Evidence: secure-score-security-controls.
- **Moved:** "Remediate Azure Policy non-compliance".
- **Added:**
  - "Track the ISM in the compliance dashboard" (ISM PROTECTED, APRA CPS 234).
  - "Give every recommendation an owner and a due date (governance rules, Defender CSPM)".
  - "Make every exception expire (Defender for Cloud and Azure Policy exemptions)".
- **Validate:** "Re-validate … (Defender for Cloud)": secure score, compliance over time, audit report, overdue governance tasks.
- **Overlap:** Patch already has "Turn on Defender for Cloud everywhere; work the recommendations". The Harden platform line is about continuous assessment and score. Accepted as complementary.

### microsoft-windows-11.md
- **Platform:** Intune security baselines and compliance policies (Intune Plan 1). Evidence: monitor-baselines and security-baselines overview.
- **Moved:** "Watch baseline drift per setting (Intune security baselines)"; "Track device misconfigurations (Microsoft Secure Score for Devices)".
- **Added:**
  - "Audit devices against the CIS benchmark without changing them (Intune CIS audit baseline, preview; Intune Advanced Analytics)".
  - "Re-baseline with each Windows 11 baseline version".
- **Validate:** "Re-validate … (Intune, Microsoft Secure Score)": per-setting status, compliance, CIS audit report, Regression trend.
- **Why not Defender Vulnerability Management baselines:** it reads only Group Policy values, not Intune-set ones.

### microsoft-intune.md
- **Platform:** Tenant Configuration Management monitors (Entra ID P1). Chosen over "Intune security baselines" because this page covers Intune's own tenant configuration. TCM monitors Intune compliance, endpoint security, RBAC, enrolment restrictions and Autopilot profiles. Evidence: TCM overview, utcm-intune-resources, Tenant Governance licensing.
- **Moved:** "Fix security baseline errors and conflicts".
- **Added:** "Snapshot the Intune configuration after each approved change (Tenant Configuration Management)" (snapshots kept 7 days).
- **Validate:** "Re-validate … (Tenant Configuration Management, Intune reports)".

### microsoft-virtual-desktops.md
- **Platform:** Defender for Cloud OS baseline assessment for session hosts (Plan 2) and Intune security baselines for Cloud PCs.
- **Moved:** "Watch Cloud PC baseline drift (Windows 365 Security Baseline, Intune)"; "Audit host pool settings with Azure Policy".
- **Added:**
  - "Set baseline values on multi-session hosts through the settings catalog (Intune)".
  - "Give every baseline exception an owner and an expiry date (Azure Policy exemptions)".
- **Validate:** "Re-validate … (Defender for Cloud, Intune)". The existing line "Turn on Defender for Cloud and work through its recommendations" is kept; it is about enabling the service, not a scheduled re-validation.

### microsoft-exchange-server.md
- **Platform:** Exchange Health Checker as a scheduled task (CSS-Exchange, free). Evidence: RunHCViaSchedTask.
- **Moved:** "Re-check Extended Protection and TLS on every server after any change".
- **Added:** "Watch the Windows baseline on every Exchange server (Defender for Cloud OS baseline assessment)".
- **Validate:** "Re-validate … (Exchange Health Checker)".

### microsoft-exchange-online.md
- **Platform:** Tenant Configuration Management monitors (Entra ID P1). Evidence: utcm-exchange-resources.
- **Moved:** "Re-run ScubaGear against the Exchange Online baseline…"; "Check protection policy drift (Configuration analyzer)".
- **Added:**
  - "Alert when anyone gains Exchange admin rights" (default **Elevation of Exchange admin privilege** alert policy).
  - "Give every accepted ScubaGear exception an owner and an expiry date (`OmitPolicy`)".
- **Validate:** "Re-validate … (ScubaGear, Microsoft Secure Score)": `Invoke-SCuBADiff` plus Regression trend.

### microsoft-sharepoint-server.md
- **Platform:** SharePoint Health Analyzer rules (built in). Evidence: configure-sharepoint-health-analyzer-rules.
- **Moved:** "Re-check AMSI mode and machine key rotation after every PU".
- **Added:**
  - "Watch the Windows baseline on every farm server (Defender for Cloud OS baseline assessment)".
  - "Track changes to farm server files, services and registry (Azure Change Tracking and Inventory)".
- **Validate:** "Re-validate … (SharePoint Health Analyzer, Defender for Cloud)".

### microsoft-sharepoint-online.md
- **Platform:** SharePoint Advanced Management change history reports (Copilot licence or SAM Plan 1). Evidence: change-history-report. TCM was not used because it doesn't cover SharePoint.
- **Moved:** "Re-run ScubaGear against the SharePoint baseline…".
- **Added:**
  - "Alert on unusual external sharing" (default alert policy; E5 or Defender for Office 365 P2).
  - "Give every accepted ScubaGear exception an owner and an expiry date (`OmitPolicy`)".
- **Validate:** rewrote "Confirm tenant sharing settings still match your baseline" as "Re-validate the security posture on a schedule (ScubaGear, SharePoint Online PowerShell)". It keeps the `Get-SPOTenant` command and the VMaaS link, and adds `Invoke-SCuBADiff`.

### microsoft-teams.md
- **Platform:** Tenant Configuration Management monitors (Entra ID P1). Evidence: utcm-teams-resources.
- **Moved:** "Re-run ScubaGear against the Teams baseline…". It had been appended to the end of the Teams Rooms checklist.
- **Added:** "Give every accepted ScubaGear exception an owner and an expiry date (`OmitPolicy`)".
- **Validate:** "Re-validate … (ScubaGear, Microsoft Secure Score)": `Invoke-SCuBADiff`, open TCM drifts, Regression trend.

## Uncertain or left out

- **Defender for Servers plan for the OS baseline.** The Defender for Servers plan table marks "OS baseline misconfigurations (MCSB)" as Plan 2 only. Its footnote 2 says the same assessment is "included in the free foundational posture management". apply-security-baseline lists Plan 2 as a prerequisite. The pages wrote "Defender for Servers Plan 2". Re-check before publishing.
- **Defender for Servers Plan 2 including baselines assessment.** The plan table says Plan 2 includes "Defender for Vulnerability Management premium features" (Defender portal only). The baselines page itself names only the add-on or Standalone. Windows Server says "add-on, or Defender for Servers Plan 2" on that basis.
- **Tenant Configuration Management naming and portal.** Microsoft now calls it "Tenant Configuration Management". "Unified Tenant Configuration Management" survives in the service principal name. The Graph APIs are GA. Tenant Governance pages don't mark configuration monitors as preview, but templates, deployments, cross-tenant monitors and remediation are preview. The portal path was written only as "Microsoft Entra admin center > Tenant governance"; the sub-menu wasn't confirmed.
- **TCM and Intune security baselines.** The Intune resource list has no security-baseline resource type, so baselines were not claimed as monitored.
- **TCM alerting.** No built-in alerting was found; drifts are reviewed in the portal or pulled through Graph. No alerting claim was made.
- **Intune STIG audit baseline.** Left out. The overview page says "GCC High only", but the STIG page says commercial and GCC High.
- **Intune Advanced Analytics licensing.** Bundle membership (e.g. Microsoft 365 E3/E5 from 2026) wasn't verified, so only "Intune Advanced Analytics" is named.
- **Exchange Health Checker scheduled-task page.** Dated January 2023, but it is still the current CSS-Exchange page. Health Checker has no Microsoft Learn page.
- **SharePoint Health Analyzer results path.** "Review problems and solutions" wasn't verified on a live Learn page, so only "Review rule definitions" is given. The Subscription Edition SSL-certificate rules appear only in a TechNet copy and were left out.
- **ScubaGear `exo` product name.** v2.0.0 moved some Defender/EXO policies to "Security Suite". `-ProductNames exo` still appears in the parameters doc, so the existing lines are unchanged.
- **Cadence.** No vendor or ASD cadence was found for posture re-validation, so every Validate line says "set and record a target".
