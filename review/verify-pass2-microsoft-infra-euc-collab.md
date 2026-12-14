# Verification, pass 2 (patch platform and posture): Microsoft infrastructure, EUC and collaboration

Date: 2026-12-15. Independent fact-check of the patch-platform and posture passes on 12 pages in `guide/content/products/`: windows-server, hyper-v, sql-server, azure, windows-11, intune, virtual-desktops, exchange-server, exchange-online, sharepoint-server, sharepoint-online and teams.

Inputs: the unified diffs in the session scratchpad (`pass2-diffs/`), plus the writers' logs `write-patch-platform-microsoft-infra-euc-collab.md` and `write-posture-microsoft-infra-euc-collab.md`. The logs were treated as claims to test, not as evidence. Every page cited below was fetched live on 2026-12-15. `build.py` was not run.

**Result:**
- 74 added or changed checklist items were checked, plus the 8 items moved into `### Drift and posture`.
- 20 lines were corrected across 10 files.
- The ISM sentence was then standardised in all 12 rapid-response items, at the coordinator's request.
- 3 source links were added.
- Group order is unchanged, and the sources block is still last on every page.

## Specific questions resolved

| Question | Finding | Evidence |
|---|---|---|
| Is WSUS really "no longer developed and removed from Windows Server 2028"? | **Yes, with a caveat.** The Windows Server 2025 tab says "WSUS is no longer actively developed". The **Windows Server 2028 (Preview)** "Features removed" tab says "Windows Server 2028 removes the WSUS server role" and that WSUS "remains available and supported in earlier Windows Server releases". Microsoft also warns that removal plans "can change before release". The wording now says this. | https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server (20 Nov 2026) |
| Azure Update Manager pricing and the Arc exceptions | Azure Update Manager is free for Azure VMs and for Arc-enabled Azure Local VMs. Other Arc servers are charged per server per month, prorated daily. An Arc server is **not charged** when any of these apply: (1) it receives ESUs enabled by Arc; (2) Defender for Servers Plan 2 is on for its subscription, though not through a security connector; (3) its licences have Software Assurance, are **Windows Server subscription** licences, or are **Windows Server pay-as-you-go** through Arc. The pages listed only "ESUs, Defender for Servers Plan 2 or Software Assurance", which implied a complete list. Fixed in 5 files. | https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq (29 Nov 2026) |
| Is Hotpatch for Windows Server 2025 through Arc free? | **Yes.** "Azure Arc-enabled Hotpatch for Windows Server 2025 is now available at no extra cost" (Standard and Datacenter). The Arc management page agrees: Hotpatch "is available to all customers running Windows Server 2025 when they Arc-enable their servers". The earlier paid subscription no longer applies. | https://learn.microsoft.com/en-us/windows-server/get-started/hotpatch (8 Sep 2026); https://learn.microsoft.com/en-us/azure/azure-arc/servers/windows-server-management-overview (11 Nov 2026) |
| Hotpatch licensing on Windows 11 | Eligible licences: Windows 11 Enterprise E3/E5, Microsoft 365 F3, Windows 11 Education A3/A5, Microsoft 365 Business Premium and Windows 365 Enterprise. It also needs Windows 11 24H2 or later and VBS running. Baselines restart in January, April, July and October. The Intune overview says "Windows Autopatch enables hotpatch security updates by default", with an opt-out. All of this is correct on the pages. One fix: Windows 11 said hotpatch installs "monthly" security updates; it installs them only in non-baseline months. | https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-hotpatch-updates (2 Jun 2026); https://learn.microsoft.com/en-us/intune/device-updates/windows/ (9 Apr 2026) |
| Intune and Autopatch expedite | Correct. Expedite policies "Push critical security updates immediately by overriding deferral settings". They need Intune Plan 1 and a Windows licence with the Autopatch entitlement. | https://learn.microsoft.com/en-us/intune/device-updates/windows/ ; https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-quality-updates (9 Apr 2026) |
| Exchange Emergency Mitigation Service | Correct on every point the pages make: it checks every hour; it applies URL Rewrite, service and app pool mitigations; it needs `officeclient.microsoft.com` excluded from SSL inspection; `Set-OrganizationConfig -MitigationsEnabled`; `Test-MitigationServiceConnectivity.ps1`; "isn't a replacement for Exchange SUs". It applies to 2016, 2019 and SE. | https://learn.microsoft.com/en-us/exchange/plan-and-deploy/post-installation-tasks/security-best-practices/exchange-emergency-mitigation-service (9 Dec 2026) |
| Tenant Configuration Management monitors | **Name:** "Tenant Configuration Management". **Status:** the Graph APIs are generally available; templates, remediation, `applyOnce` and cross-tenant monitors are preview. **Workloads:** Defender, Entra, Exchange Online, Intune, Purview and Teams; Agent and Copilot are preview; **no SharePoint**. **Schedule:** monitors run every six hours by default. **Snapshots:** kept for 7 days. **Licence:** Entra P1 or P2, with up to 30 monitors and 800 resources per tenant per day; the free tier has none. Every resource type named on the Intune, Exchange and Teams pages appears in the live resource lists. All correct. | https://learn.microsoft.com/en-us/graph/unified-tenant-configuration-management-concept-overview (17 Nov 2026); https://learn.microsoft.com/en-us/graph/api/resources/configurationmonitor?view=graph-rest-1.0 ; https://learn.microsoft.com/en-us/entra/id-governance/tenant-governance/licensing (8 Dec 2026); https://learn.microsoft.com/en-us/entra/id-governance/tenant-governance/configuration-management (13 Nov 2026); https://learn.microsoft.com/en-us/graph/utcm-intune-resources , …/utcm-exchange-resources , …/utcm-teams-resources |
| Defender for Cloud OS baseline: Plan 2, free, or an add-on? | **Defender for Servers Plan 2.** The writer flagged a doubt; it is resolved. The operating-system-misconfiguration page says: "These OS baseline recommendations aren't part of the free security posture features… The recommendations are available when Defender for Servers Plan 2 is enabled." The apply-security-baseline prerequisites also list Plan 2. Footnote 2 of the Defender for Servers plan table, "included in the free foundational posture management", contradicts both and is outnumbered. Pages left as "Defender for Servers Plan 2". Source added to Windows Server. | https://learn.microsoft.com/en-us/azure/defender-for-cloud/operating-system-misconfiguration (22 Sep 2026); https://learn.microsoft.com/en-us/azure/defender-for-cloud/apply-security-baseline (8 Aug 2026); https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-servers-overview (5 Dec 2026) |
| SharePoint Advanced Management change history | Correct. The path is **Reports > Change history > Create report**, with site or organisation settings. Reports cover up to 180 days and download as CSV. Audit logging must be on. Microsoft's best practice is to compare the reports with the desired state. It needs a Microsoft Copilot licence, the SAM Plan 1 add-on, or M365 E7. | https://learn.microsoft.com/en-us/sharepoint/change-history-report (1 Jul 2026); https://learn.microsoft.com/en-us/sharepoint/sharepoint-advanced-management-prerequisites (18 Aug 2026) |
| SharePoint Health Analyzer | Correct. Rules can run hourly, daily, weekly, monthly or on demand only, against all servers or any server. The path is **Monitoring > Health Analyzer > Review rule definitions**. Applies to 2016, 2019 and SE. | https://learn.microsoft.com/en-us/sharepoint/administration/configure-sharepoint-health-analyzer-rules (31 Mar 2025) |
| Intune CIS audit baseline | Correct. It is in public preview and audit-only. It needs Intune Advanced Analytics. It uses CIS Microsoft Intune for Windows 11 Benchmark (Audit Only) v5.0.0 with 404 settings (Level 1, Level 2 and BitLocker). Results show Pass or Fail in the **Audit report**, and the first results take 24 hours or more. | https://learn.microsoft.com/en-us/intune/device-security/security-baselines/cis-audit-baseline (3 Dec 2026); https://learn.microsoft.com/en-us/intune/device-security/security-baselines/overview (17 Nov 2026) |
| ISM-2183 to ISM-2190 | Quoted accurately: ISM-2183 is 1 h / 24 h when exploitation against the organisation is detected or suspected. Related controls: ISM-2185 (working exploit, internet-facing) is 4 h / 24 h; ISM-2186 is 24 h / 48 h; ISM-2187 is 4 h / 48 h; ISM-2188 is 7 days; ISM-2189 is 7 days; ISM-2190 is two weeks. The coordinator's standard ending is accurate for ISM-2183. On the three internet-facing server products, ISM-2185 now follows it, using the same clause already used on the network-device pages. | https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management (fetched with curl) |

## Other claims confirmed (no change)

- **Azure Update Manager:**
  - The one-time update paths exist from both **Overview** and **Machines**.
  - Maximum duration is 235 minutes, with up to 20 machines per portal run.
  - Arc is mandatory outside Azure, and WSUS works as the update source.
  - Microsoft recommends Intune for Windows 10 and 11.
  - Sources: deploy-updates (29 Nov 2026) and the FAQ.
- **SQL Automated Patching:** retires 17 Sep 2027; installs Important and Critical updates only; "Choose only one option… overlapping tools can lead to failed updates". https://learn.microsoft.com/en-us/azure/azure-sql/virtual-machines/windows/automated-patching (19 Oct 2026)
- **Autopatch licences:** Business Premium, A3/A5, E3/E5 (including F3) and E3/E5 VDA. It also needs Entra ID P1 and Intune, and co-management workloads on Intune or Pilot Intune. ConfigMgr-only devices are not supported. Autopatch keeps Teams on the standard automatic channel.
- **Autopatch on AVD:** personal persistent VMs only. Multi-session hosts, pooled non-persistent VMs and remote app streaming are not supported. The Windows 365 path is **Microsoft managed services > Windows Autopatch**.
- **Session host update:** works on any "host pool with a session host configuration" (not only pooled host pools). It follows the recommendation to update in the source image.
- **Cloud update:**
  - Microsoft calls it "the recommended solution for managing updates for Microsoft 365 Apps", and it "takes priority over other management tools".
  - Licences: M365 A3/A5, Business Standard/Premium, and O365/M365 E3/E5.
  - Deadline is 0–14 days; users get three 2-hour postponements, then a 30-minute countdown.
- **Teams:**
  - Rooms: Microsoft "strongly recommends" the Pro Management Portal. It offers **Force updates**. WUfB and WSUS must be disabled on rooms. Basic and legacy licences update in the nightly window. Windows quality updates install outside the rings.
  - Client: critical updates bypass the schedule. Avoid SSL inspection.
- **OneDrive:** "Microsoft reserves the right to bypass the 60-day grace period for critical updates". Use `OneDriveSetup.exe /update /restart` through ConfigMgr.
- **Exchange updates:**
  - Update front-end servers first. Use the Update Assistant and Health Checker. Use DAG maintenance mode. Keep management-only servers current. Patch Windows too.
  - CUs are full builds; run `Setup.exe … /Mode:Upgrade` from an elevated prompt.
- **SharePoint updates:**
  - WSUS, WU and MU are fully supported, but they only copy binaries; then run the Configuration Wizard or `psconfig`.
  - **Upgrade and Migration** / **Patch Deployment State**.
  - AMSI is mandatory from the September 2025 PU.
- **Cluster-Aware Updating:** node by node; uses the WUA/WSUS plug-in; `Add-CauClusterRole` sets up self-updating mode.
- **Defender for Endpoint isolation:** **Isolate device** is included in Plan 1. Isolating a Hyper-V server "blocks network traffic to all child virtual machines".
- **Windows Server Management enabled by Arc:** Change Tracking and Inventory, Machine Configuration and Best Practices Assessment come at no extra cost with Software Assurance attestation or pay-as-you-go. Change Tracking needs a Log Analytics workspace.
- **Defender for SQL Servers on Machines:** vulnerability assessment every 12 hours, read-only; baseline; continuous export; exemptions.
- **SQL best practices assessment (Arc):** SA or pay-as-you-go only; Windows only; default schedule Sunday 12:00 AM; **New** and **Resolved** tabs and a **Trends** pane; up to 10% CPU. The Azure Policy name matches the live page.
- **Defender for Cloud:**
  - Secure score: each control is recalculated every eight hours; the **Secure Score Over Time** workbook exists.
  - Governance rules: need Defender CSPM. Path **Environment settings > Governance rules**. Due dates of 7, 14, 30 or 90 days. Weekly emails, with overdue items to managers. **Governance report**.
  - Regulatory compliance: any plan except Servers P1 or APIs P1; **Manage compliance policies > Security policies**.
- **Azure Policy exemptions:** `Waiver` or `Mitigated`; at `expiresOn` the record is kept but no longer honoured; `metadata` holds requestedBy and approvedBy; "Regularly revisit your exemptions".
- **Defender Vulnerability Management baselines:** CIS for Windows Server 2008 R2+; STIG for Windows 10 and Server 2019; GPO only; Constrained Language Mode must be off.
- **Alert policies:** **Elevation of Exchange admin privilege** needs E1/F1/G1, E3/F3/G3 or E5/G5. **Unusual volume of external file sharing** needs E5/G5 or Defender for Office 365 P2. Path **Email & collaboration > Policies & rules > Alert policy**.
- **Secure Score:** the **Regression trend** chart exists.
- **ScubaGear:** `OmitPolicy` with `Rationale` and `Expiration` (yyyy-mm-dd); omitted policies show grey. `Invoke-SCuBADiff -BeforePath -AfterPath` exists.
- **Exchange Health Checker:** can run as a scheduled task (daily, weekly or monthly): `-ScriptUpdateOnly`, then the run, then `-BuildHtmlServersReport`. Use View-Only Organization Management plus local Administrators.
- **AVD multi-session in Intune:** baselines are set through the settings catalog. Only certificate and device-tunnel VPN templates are supported.
- **Merges:** no pre-existing fact was lost.
  - The E8 48-hour timeframes are still in "Patch within Essential Eight timeframes" (Windows Server), "Install every CU and SU promptly" (Exchange) and "Install each monthly PU" (SharePoint).
  - Hyper-V links to Windows Server for E8.
  - The EM service settings were all kept.
  - Dropping Pause/Resume/Cancel/Retry on AVD loses only UI detail.
- **Vendor recommendation:**
  - Each named platform is Microsoft's documented first choice for its job: Azure Update Manager for servers (Intune for clients); Autopatch and Intune for Windows; cloud update for M365 Apps; PMP for Rooms; session host update for AVD images; Health Checker and the EM service for Exchange.
  - Tenant Configuration Management and the Defender for Cloud baseline are Microsoft's own drift tools.

## Fixes (before → after)

**microsoft-windows-server.md**
1. **WSUS removal (platform item).**
   - Before: "WSUS on its own is no longer developed and is removed from Windows Server 2028."
   - After: "WSUS is no longer developed and its role is removed from Windows Server 2028 (in preview; still supported on earlier releases)."
   - Reason: Windows Server 2028 is in preview, and Microsoft says removal plans can change. WSUS stays supported on 2025 and earlier.
2. **Pricing bracket.**
   - Before: "…unless covered by Arc-enabled ESUs, Defender for Servers Plan 2 or Software Assurance".
   - After: "…unless covered by Arc-enabled ESUs, Defender for Servers Plan 2, Software Assurance, a Windows Server subscription or Windows Server pay-as-you-go".
   - Reason: the Azure Update Manager FAQ lists all of these.
3. **Rapid item ISM line.**
   - Appended: "; 4 and 24 hours when a working exploit exists for internet-facing servers."
   - Reason: ISM-2185.
4. **Defender Vulnerability Management baselines.**
   - Before: "…Create profile**: Windows Server 2008 R2+, assessed…"
   - After: "…Create profile**: CIS for Windows Server 2008 R2+, STIG for Windows Server 2019, assessed…"
   - Reason: STIG covers only Windows 10 and Server 2019 (tvm-security-baselines, 5 Dec 2026).
5. **Duplicate drift item.** Moved "Watch for configuration drift and unexpected change" from `## Validate` to `### Drift and posture`, wording unchanged. It duplicated the new section.
6. **Source added:** Operating system misconfigurations (Defender for Cloud). This is the evidence for Plan 2.

**microsoft-hyper-v.md, microsoft-sql-server.md**
7–8. Same pricing-bracket fix as fix 2.

**microsoft-exchange-server.md**
9. Same pricing-bracket fix as fix 2.
10. Same ISM-2185 clause as fix 3.
11. Source added: Azure Update Manager FAQ, which backs the pricing claim.

**microsoft-sharepoint-server.md**
12. Same pricing-bracket fix as fix 2.
13. Same ISM-2185 clause as fix 3.
14. **AMSI body scanning.**
    - Before: "request body scanning on Version 25H1+"
    - After: "request body scanning on Subscription Edition Version 25H1+"
    - Reason: body scanning is SE only (configure-amsi-integration, 9 Sep 2025).
15. Source added: Azure Update Manager FAQ.

**microsoft-windows-11.md**
16. **Hotpatch timing.**
    - Before: "hotpatch installs monthly security updates without a restart"
    - After: "hotpatch installs security updates without a restart outside the quarterly baseline months"
    - Reason: the January, April, July and October baselines restart.

**microsoft-azure.md**
17. **Regulatory compliance dashboard.**
    - Before: "**Regulatory compliance** shows pass and fail per control" (in the line that says Foundational CSPM is free).
    - After: "with a qualifying paid Defender plan, **Regulatory compliance** shows pass and fail per control".
    - Reason: compliance standards need any plan except Servers P1 or APIs P1. The CSPM table lists regulatory compliance under Defender CSPM, not Foundational.

**microsoft-virtual-desktops.md**
18. **Unsupported templates on multi-session hosts.**
    - Before: "…report **Not applicable** and leave hosts unmanaged"
    - After: "…aren't delivered and report **Not applicable**"
    - Reason: Microsoft says Intune "doesn't deliver unsupported templates". The hosts are still managed through the settings catalog.

**microsoft-exchange-online.md**
19. **Platform item scoped to classic Outlook.**
    - Before: "…cloud update … for Outlook (…)"
    - After: "…for classic Outlook (…)"
    - Added: "Cloud update deadlines don't apply to new Outlook for Windows, which updates itself."
    - Reason: cloud-update-waves-deadline says "The update deadline doesn't apply to New Outlook or Microsoft Teams."
20. **Rapid item.**
    - Before: "Outlook: a cloud update deadline of 0 days…"
    - After: "Classic Outlook: …"
    - Reason: same as fix 19.
21. **Alert policy label.**
    - Before: "(Microsoft Purview alert policies)"
    - After: "(Defender portal alert policies)"
    - Reason: the cited page is "Alert policies in the Microsoft Defender portal", and the given path is the Defender portal.

**microsoft-sharepoint-online.md**
22. **Alert policy label.**
    - Before: "(Microsoft Purview alert policies, E5…"
    - After: "(Defender portal alert policies, E5…"
    - Reason: same as fix 21.

**All 12 pages: ISM sentence standardised (coordinator request, applied after fixes 3, 10 and 13)**

23. **ISM sentence in every "Patch exploited flaws in hours, not weeks" item.**
    - Before (9 pages): "ISM: mitigate within 1 hour, remediate within 24 hours when exploited."
    - Before (Windows Server, Exchange Server, SharePoint Server, after fixes 3, 10 and 13): "…when exploited; 4 and 24 hours when a working exploit exists for internet-facing servers."
    - After (all 12): "ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8))."
    - Reason: ISM-2183 (1 h / 24 h) applies only when exploitation against the organisation is detected or reasonably suspected. ISM-2185 is 4 h / 24 h for working exploits on online services, internet-facing servers, internet-facing network devices and high-risk applications. ISM-2186 is 24 h / 48 h for other assets.
    - Checked against the live ISM (December 2026). The `{#e8}` anchor exists in `framework.md`.
    - This replaces fixes 3, 10 and 13.

## Left as is (noted)

- **Deliberate repetition:**
  - Exchange Server: the rapid item repeats "DAG members one at a time in maintenance mode".
  - Hyper-V: the rapid item repeats `Invoke-CauRun`.
  - Both are in the context of an emergency, so they were not counted as duplicates.
- The "AMSI protection may not be working" Health Analyzer rule page and the TCM portal sub-menu were not re-fetched. The writer's citation and the "Tenant governance" path match what the configuration-management page shows.
