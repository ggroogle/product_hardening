# Patch platform and rapid-response review: Microsoft infrastructure, EUC and collaboration

Date: 2026-12-15. Scope: `## Patch` and `::: sources` in 12 files under `guide/content/products/`. No other groups were touched. `build.py` was not run.

Every Patch group now starts with two items:
1. **Platform control**: "Patch from a central platform: deploy <Platform> (<licence>)."
2. **Rapid-response control**: "Patch exploited flaws in hours, not weeks." Added at the coordinator's request. It ends with "ISM: mitigate within 1 hour, remediate within 24 hours when exploited."

All other items are process controls, mostly unchanged.

## Evidence used (live pages, fetched 2026-12-15)

| Topic | Page (updated) | Key fact relied on |
|---|---|---|
| ISM timeframes | https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management | ISM-2183: exploited → mitigate 1 h, remediate 24 h. ISM-2185: working exploit, internet-facing → 4 h / 24 h. ISM-2186: other assets → 24 h / 48 h. (Fetched with curl; WebFetch got a 403.) |
| Azure Update Manager | https://learn.microsoft.com/en-us/azure/update-manager/overview (29 Nov 2026) | Azure, on-premises and other clouds via Arc; 24-hour assessment; schedules; WSUS-published updates; SQL on VMs and Arc; Azure Policy |
| AUM pricing | https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq (29 Nov 2026) | Free for Azure VMs. Arc servers are charged per server unless covered by Arc ESUs, Defender for Servers Plan 2, or Software Assurance / Windows Server subscription / PAYG. Arc is mandatory off-Azure. Microsoft recommends Intune for Windows 10/11. WSUS works as the update source. |
| AUM one-time update | https://learn.microsoft.com/en-us/azure/update-manager/deploy-updates (29 Nov 2026) | **Update Manager > Overview/Machines > One-time update > Install now**; maximum duration 235 minutes; up to 20 machines per run from the portal |
| WSUS status | https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server (20 Nov 2026) | WSUS is no longer actively developed (2025 tab). The role is removed in Windows Server 2028 (preview). It is still supported on earlier releases. |
| Configuration Manager | https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction (21 Jul 2026) | Software update point on WSUS, synchronises from Microsoft Update; ADRs for monthly patching |
| Windows Server Hotpatch | https://learn.microsoft.com/en-us/windows-server/get-started/hotpatch (8 Sep 2026) | Arc-enabled Hotpatch for WS2025 Standard/Datacenter at no extra cost; Azure Edition images; quarterly baselines |
| SQL on Azure VMs | https://learn.microsoft.com/en-us/azure/azure-sql/virtual-machines/windows/automated-patching (19 Oct 2026) | Automated Patching retires 17 Sep 2027; Important/Critical only; AUM installs CUs; use only one patching tool |
| Arc-enabled SQL | https://learn.microsoft.com/en-us/sql/sql-server/azure-arc/update (19 Oct 2026) | Automatic updates install Important/Critical only; SA or PAYG |
| Windows Autopatch | https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/overview/windows-autopatch-overview (29 Sep 2026) | Windows, Microsoft 365 Apps, Edge, Teams; drivers/firmware; hotpatch |
| Autopatch licences | https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/prepare/windows-autopatch-prerequisites (14 May 2026) | Business Premium, A3/A5, E3/E5 (incl. M365 F3), E3/E5 VDA; Entra ID P1 + Intune; co-management workloads; ConfigMgr-only devices not supported |
| Autopatch on W365/AVD | https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/deploy/windows-autopatch-register-devices (1 Dec 2026) | W365 provisioning policy **Microsoft managed services > Windows Autopatch**. AVD: personal persistent VMs only; multi-session and pooled VMs are not supported. |
| Intune update management | https://learn.microsoft.com/en-us/intune/device-updates/windows/ (9 Apr 2026) | Intune policies run on Autopatch. "Windows Autopatch enables hotpatch security updates by default". |
| Intune quality / expedite | https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-quality-updates (9 Apr 2026) | Expedite policies "push critical security updates immediately by overriding deferral settings"; Intune Plan 1 + Autopatch entitlement |
| Hotpatch (client) | https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-hotpatch-updates (2 Jun 2026) | Licences: Win 11 Ent E3/E5, M365 F3, Edu A3/A5, Business Premium, Windows 365 Enterprise; 24H2+; VBS; Jan/Apr/Jul/Oct baselines |
| Cloud update | https://learn.microsoft.com/en-us/microsoft-365-apps/admin-center/cloud-update (15 Jun 2026) | "the recommended solution for managing updates for Microsoft 365 Apps"; takes priority over other tools; pause/rollback |
| Cloud update licences | https://learn.microsoft.com/en-us/microsoft-365-apps/admin-center/cloud-update-requirements (15 Jun 2026) | M365 A3/A5, Business Standard/Premium, O365/M365 E3/E5; Office Apps Administrator |
| Cloud update deadline | https://learn.microsoft.com/en-us/microsoft-365-apps/admin-center/cloud-update-waves-deadline (15 Jun 2026) | Deadline 0–14 days (0 = prompt as soon as the update is available); three 2-hour postponements then 30-minute countdown |
| M365 Apps channels | https://learn.microsoft.com/en-us/microsoft-365-apps/updates/overview-update-channels (23 Jun 2026) | From July 2026, SAEC gets monthly feature and security updates like MEC; MEC versions are supported for three months |
| AVD session host update | https://learn.microsoft.com/en-us/azure/virtual-desktop/session-host-update (2 Jul 2026) | Recommended to manage updates in the source image; Azure Compute Gallery; drain mode; batches |
| AVD golden image | https://learn.microsoft.com/en-us/azure/virtual-desktop/set-up-golden-image (21 Jun 2025) | Azure Image Builder; Azure Compute Gallery recommended for production |
| Exchange updates | https://learn.microsoft.com/en-us/exchange/plan-and-deploy/post-installation-tasks/security-best-practices/exchange-server-update-faq (1 Sep 2026) | Exchange Update Assistant and Health Checker; front-end servers first; DAG maintenance mode; keep management-only servers current; patch Windows too |
| Exchange CUs | https://learn.microsoft.com/en-us/exchange/plan-and-deploy/install-cumulative-updates (26 Aug 2026) | Full builds; `Setup.exe ... /Mode:Upgrade` from an elevated prompt |
| Exchange EM service | https://learn.microsoft.com/en-us/exchange/plan-and-deploy/post-installation-tasks/security-best-practices/exchange-emergency-mitigation-service (9 Dec 2026) | Hourly check; URL Rewrite, service and app pool mitigations; `officeclient.microsoft.com`; not a replacement for SUs |
| SharePoint updates | https://learn.microsoft.com/en-us/sharepoint/upgrade-and-update/software-updates-overview (31 Mar 2025) | "full support for automatic updates that use WSUS, Windows Update, and Microsoft Update". They only copy binaries; you must still run the Configuration Wizard or psconfig. **Upgrade and Migration** / **Patch Deployment State**. |
| SharePoint AMSI | https://learn.microsoft.com/en-us/sharepoint/security-for-sharepoint-server/configure-amsi-integration (9 Sep 2025) | Blocks exploit requests before the fix; mandatory from Sep 2025 PU; 25H1 body scan Off/Balanced (default)/Full |
| Cluster-Aware Updating | https://learn.microsoft.com/en-us/windows-server/failover-clustering/cluster-aware-updating (22 Sep 2025) | Node-by-node; WUA/WSUS plug-in; self-updating (`Add-CauClusterRole`) and remote modes; on-demand runs |
| Defender isolation | https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts (14 Dec 2026) | **Isolate device** (in Plan 1 too); WS2012 R2+; isolating a Hyper-V server blocks traffic to all child VMs |
| Teams Rooms | https://learn.microsoft.com/en-us/microsoftteams/rooms/update-management (29 Oct 2026) | "Microsoft strongly recommends using the Pro Management Portal". Rings; **Force updates**; Basic/legacy licences use the nightly window; disable WUfB/WSUS on rooms; Windows quality updates install outside the rings. |
| Teams client | https://learn.microsoft.com/en-us/microsoftteams/teams-client-update (9 Dec 2026) | Twice a month; "When there's a critical update, Teams bypasses the regular schedule and releases the update immediately"; Delivery Optimization; no SSL inspection |
| OneDrive sync | https://learn.microsoft.com/en-us/sharepoint/sync-client-update-process (27 Jul 2026) | Rings; Microsoft can bypass the Deferred 60-day grace period for critical updates; `OneDriveSetup.exe /update /restart` via Configuration Manager; GPO **Set the sync app update ring** |

## Per file

### microsoft-windows-server.md
- **Platform (new item 1):** Azure Update Manager through Azure Arc. The licence bracket gives Azure VM and Arc pricing and waivers. Alternative: Configuration Manager; WSUS deprecation noted. Evidence: AUM overview, AUM FAQ, removed-deprecated, ConfigMgr intro.
- **Rapid (new item 2):** pre-approved emergency change, AUM one-time update (235 min), Hotpatch, documented workaround, Defender isolation.
- **Merged:**
  - "Schedule and report patching for every server (Azure Update Manager through Azure Arc)…" → merged into the platform item. Pricing now follows the FAQ: "attested Software Assurance" became "Software Assurance".
  - "Pre-approve an emergency change for critical or exploited fixes… One-time update > Install now (up to 235 minutes)…" → folded into the rapid item. The E8 ML2 48-hour wording was dropped there; it is still in "Patch within Essential Eight timeframes".
- Other items unchanged.
- **Sources added:** AUM overview, AUM FAQ, ConfigMgr intro, Defender response actions, ISM.

### microsoft-hyper-v.md
- **Platform:** Azure Update Manager through Arc for hosts and guests, with Cluster-Aware Updating for clusters. Alternative: Configuration Manager. Evidence: AUM overview/FAQ, CAU overview.
- **Rapid:** on-demand CAU run (`Invoke-CauRun`) or AUM one-time update; live migration; workaround or isolation. Includes the warning that isolating a host cuts every VM.
- **Folded:** "Run Cluster-Aware Updating out of cycle for critical or exploited host flaws. Non-internet-facing servers: one month; 48 hours at ML3 (E8)." The E8 timeframe stays in the Windows Server page linked from "Patch host OS…".
- Other items unchanged.
- **Sources added:** AUM overview, FAQ, deploy-updates, ConfigMgr intro, Defender response actions, ISM.

### microsoft-sql-server.md
- **Platform:** Azure Update Manager for SQL on Azure VMs and Arc-enabled SQL. CU enablement steps; Automated Patching retirement. Alternative: Configuration Manager. Evidence: automated-patching page, Arc update page, AUM overview.
- **Rewritten and moved:** "Patch SQL Server on Azure VMs with Azure Update Manager, including CUs…" → became the platform item. The `Automated Patching retires 17 Sep 2027` fact is kept; "only Important and Critical" was added from the live page.
- **Rapid:** AUM one-time update; patch AG secondaries first, then fail over; workaround or isolation.
- Other items unchanged. "Don't rely on Arc automatic updates for CUs" stays because it is a distinct caution.
- **Sources added:** AUM overview, FAQ, deploy-updates, ConfigMgr intro, Defender response actions, ISM.

### microsoft-azure.md
- **Platform:** Azure Update Manager with maintenance configurations, enforced by Azure Policy (free for Azure VMs). Also: automatic VM guest patching, Hotpatch, and "one patching method per VM" (from the SQL Automated Patching page). Evidence: AUM overview/FAQ, Hotpatch page.
- **Rewritten and moved:** "Patch Azure VMs on a schedule (Azure Update Manager). Free for Azure VMs. Maintenance schedules; same Essential Eight timeframes as on premises. Azure Edition images also support Hotpatch." → became the platform item. Wording kept.
- **Rapid:** **Update Manager > Overview > One-time update > Install now**; Azure Edition Hotpatch; workaround, network restriction, isolation.
- Other items unchanged.
- **Sources added:** AUM overview, FAQ, deploy-updates, WS Hotpatch, SQL Automated Patching, Defender response actions, ISM.

### microsoft-windows-11.md
- **Platform:** Windows Autopatch through Intune (Autopatch licences; Intune + Entra ID P1). Co-management note. Cloud update named as Microsoft's recommended Microsoft 365 Apps tool. Evidence: Autopatch overview, prerequisites, cloud update overview.
- **Rapid:** Intune expedite policy, hotpatch, cloud update deadline of 0 days, Defender isolation.
- **Fixed:** "From Version 2606 (Jul 2026), Semi-Annual Enterprise Channel gets the same updates as Monthly Enterprise Channel" → "From July 2026, Semi-Annual Enterprise Channel gets feature and security updates monthly, on the same basis as Monthly Enterprise Channel". The live channels page doesn't name Version 2606.
- Other items unchanged.
- **Sources added:** Autopatch overview, prerequisites, Intune quality updates, hotpatch, cloud update, waves/deadline, channels overview, Defender response actions, ISM.

### microsoft-intune.md
- **Platform:** Windows Autopatch (licences; Intune Plan 1 + Entra ID P1). Evidence: Autopatch prerequisites, Intune Windows update overview.
- **Rewritten and moved:** "Use Windows Autopatch for Windows, Microsoft 365 Apps, Edge and Teams (Business Premium, E3 or higher, A3 or higher, or F3)…" → became the platform item. The licence list now matches the prerequisites page, including E3/E5 VDA.
- **Rapid:** folds "Expedite quality updates for critical or actively exploited vulnerabilities. ASD's Blueprint uses expedited updates for the 48-hour (ML3) timeframe…" and adds the Intune path, hotpatch and isolation.
- **Fixed:** "Turn on hotpatch for eligible Windows 11 devices (Windows 11 Enterprise E3 or E5 and other eligible licences)… = Allow" → "Keep hotpatch on… On by default through Windows Autopatch; don't opt out…". The licence list is now explicit: Win 11 Ent E3/E5, M365 F3, Edu A3/A5, Business Premium, Windows 365 Enterprise.
- Other items unchanged.
- **Sources added:** Autopatch prerequisites, Intune Windows update overview, Intune quality updates, Defender response actions, ISM.

### microsoft-virtual-desktops.md
- **Platform:** session host update for AVD host pools (Azure Compute Gallery image, Azure Image Builder), and Windows Autopatch for Cloud PCs and personal persistent hosts. Includes Autopatch's AVD limits. Evidence: session-host-update, golden image, Autopatch register-devices.
- **Rapid:** expedite plus Windows 365 Enterprise hotpatch; session host update **Schedule update now** for pooled hosts; drain or isolate.
- **Folded:** "Rebuild out of cycle for critical or exploited flaws (session host update). **Manage session host update > New update** > **Schedule update now**; Pause, Resume, Cancel, Retry. Pooled host pools with a session host configuration only…". The Pause/Resume/Cancel/Retry detail was dropped. "Pooled host pools" became "host pools with a session host configuration": the live page says host pools with a session host configuration and doesn't restrict it to pooled ones.
- **Changed:** "Keep running session hosts and Cloud PCs current between rebuilds. Windows Update or Windows Autopatch…" → "Windows Autopatch for Cloud PCs and personal hosts; Windows Update for multi-session hosts, which Autopatch doesn't support…".
- **Sources added:** Autopatch register-devices, golden image, hotpatch, Intune quality updates, Defender response actions, ISM.

### microsoft-exchange-server.md
- **Platform:** Azure Update Manager through Arc, or Configuration Manager, for Windows. Exchange CUs and SUs run as their own process with Microsoft's Exchange Update Assistant and Health Checker. CU install method: `Setup.exe /Mode:Upgrade`, elevated prompt, front-end servers first. Evidence: Exchange update FAQ, install-cumulative-updates.
- **Rapid:** folds "Keep the Emergency Mitigation (EM) service on…" (all key settings kept) and "Pre-approve an emergency change for out-of-band SUs and mitigations…". Adds the SU order (front-end first, DAG one at a time) and the Health Checker rerun.
- Other items unchanged.
- **Sources added:** Exchange update FAQ, install CUs, AUM overview, ConfigMgr intro, ISM.

### microsoft-exchange-online.md
- **Platform:** cloud update for Outlook (cloud update licences), and AUM or ConfigMgr for hybrid servers. Windows Autopatch is the alternative. Evidence: cloud update overview and requirements.
- **Rapid:** hourly EM service on hybrid servers; cloud update deadline of 0 days for Outlook.
- **Changed:** "Patch hybrid Exchange servers on the Exchange Server schedule." → "…, including servers kept only to manage recipients." Source: Exchange update FAQ ("Even if you're only using Exchange Server on-premises to manage Exchange-related objects, you need to keep the server current").
- **Sources added:** cloud update, requirements, waves/deadline, EM service, Exchange update FAQ, ISM.

### microsoft-sharepoint-server.md
- **Platform:** AUM through Arc, or Configuration Manager, to deliver PUs, then run the Configuration Wizard / `psconfig` on every server. Track status in **Upgrade and Migration** / **Patch Deployment State**. Evidence: software-updates-overview (Microsoft's own statement that WSUS/WU/MU are fully supported but only copy binaries).
- **Rapid:** AMSI (mandatory from Sep 2025 PU; 25H1 body scan modes) as the interim mitigation. Folds "Pre-approve an emergency change for exploited SharePoint flaws. Install the PU, run the Configuration Wizard, rotate machine keys, `iisreset`: internet-facing within 48 hours (E8 ML2)…". The E8 48-hour wording is still in "Install each monthly PU".
- Other items unchanged.
- **Sources added:** software updates overview, AUM overview, ConfigMgr intro, ISM.

### microsoft-sharepoint-online.md
- **Platform:** cloud update for the Office apps (licences), and the OneDrive sync app ring set by Group Policy **Set the sync app update ring**. Hybrid farms point to the SharePoint Server page. Evidence: cloud update, requirements, sync-client-update-process.
- **Rapid:** Microsoft can bypass the Deferred-ring grace period for critical updates; `OneDriveSetup.exe /update /restart` via ConfigMgr; cloud update deadline of 0 days; hybrid emergency path.
- Other items unchanged.
- **Sources added:** cloud update, requirements, waves/deadline, ISM.

### microsoft-teams.md
- **Platform:** Teams Rooms Pro Management portal (Teams Rooms Pro). Microsoft "strongly recommends" it. Includes rings, Android path, no WUfB/WSUS on rooms, Basic/legacy nightly window, desktop clients self-update (Autopatch keeps them on the standard channel). Evidence: update-management, Autopatch overview.
- **Rewritten and moved:** "Update Teams Rooms in rings (Teams Rooms Pro Management portal, Teams Rooms Pro). **Updates** tab: Staging, General, Executive rings; Android devices: **Updates > Update management > Android updates**. Basic and legacy licences update in the nightly maintenance window." → became the platform item.
- **Rapid:** critical Teams client updates ship immediately; Delivery Optimization; no TLS inspection; PMP **Force updates**; Windows quality updates on rooms install outside the rings.
- Other items unchanged.
- **Sources added:** Autopatch overview, ISM.

## Uncertain or not verified

- **Exchange SUs through Microsoft Update/WSUS.** No live Microsoft Learn page I fetched says Exchange SUs are offered through Microsoft Update/WSUS. The platform item therefore treats CUs/SUs as a separate process and doesn't claim SU delivery through AUM/ConfigMgr. The coordinator's "SU deployment through the platform" was not written as fact.
- **No verified "force update now" in cloud update.** The deadline of 0 days is the closest verified lever. Monthly Enterprise devices without waves still receive updates "over four to five days" with the internal throttle, and Current over 1–2 days, so Microsoft 365 Apps can't be guaranteed in hours. The interim answer is isolation or the advisory's workaround. Not written: a switch to an "expedited channel", or Office C2R command-line forcing (not verified).
- **Hotpatch default.** The Intune overview (Apr 2026) says Autopatch enables hotpatch by default with opt-out. The Autopatch hotpatch page (Jun 2026) still describes enrolling by setting the policy to Allow. I wrote both: on by default, don't opt out, the setting = Allow.
- **AUM pricing in licence brackets.** Simplified to "Arc-enabled ESUs, Defender for Servers Plan 2 or Software Assurance". The FAQ also lists Windows Server subscription and pay-as-you-go via Arc. In the SQL file this refers to the host's Windows Server licensing, not SQL Server licensing.
- **Azure Image Builder.** Named as the golden-image page names it. Not checked against the Image Builder product page.
- **Not re-verified this pass (unchanged items):**
  - lifecycle dates (Windows Server, SQL Server, Windows 11);
  - Windows Server 2016 ESU details;
  - "No extra cost … with VBS enabled" (the Server Hotpatch page confirms no extra cost but doesn't mention VBS);
  - Autopatch pause timing and ring limits;
  - Intune baseline versions;
  - SharePoint PU one-year support;
  - 25H1 automatic machine key rotation;
  - SMTP AUTH/EWS dates;
  - connector retirement;
  - ACS/Add-in retirement.

  These were verified in earlier passes; I didn't change them.
- **Azure Patch group.** It still holds landing-zone, Defender CSPM and ISM-alignment items that read as governance rather than patching. They're outside this task, so left in place. Worth a later move to Harden.
- **E8 tags.** The rapid items end with the ISM line, as specified. E8 tags from folded emergency items were not carried onto them.
