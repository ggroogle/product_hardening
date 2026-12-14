# Write log: patching platform and "patch in hours" (4 Patch capability pages)

Date: 2026-12-15. Files edited in `guide/content/topics/`: `patch-server-iis-net.md`, `patch-endpoints.md`, `patch-network-firmware.md`, `patch-automation.md`. build.py was not run, as instructed. No product pages were edited. Every new external URL returned 200 to curl, or was read with WebFetch (cisco.com).

## What changed on all four pages

1. **First item under `## Own it` is now a platform control:** "Deploy a central patching platform for …". It names the vendor platform and any licence gate, requires 100% enrolment with coverage measured, and cites ISM-0298.
2. **New first item under `## Prove it`: track platform coverage.** This is the share of assets enrolled and reporting, reconciled against daily discovery (ISM-1807, ISM-2171), with a target of 100%.
3. **Patching in hours (coordinator's added requirement):**
   - **First item under `## Cadence and triggers`:** the ISM response timeframes. Exploited against you: mitigate within 1 h and remediate within 24 h. Working exploit: 4 h and 24 h for internet-facing assets, 24 h and 48 h for the rest. The E8 48 hours is the minimum baseline.
   - **`## Do it`:** an emergency path in the platform, a pre-approved emergency change, compressed rings, mitigation within the hour, and rollback ready in advance.
   - **`## Prove it`:** time to mitigate and time to remediate, measured in hours.
4. **Merges (no duplicates):**
   - The "pre-approve an emergency change" line moved from Own it to Do it on the server and network pages.
   - The network page's "No fix yet: apply workaround / restrict access" folded into the new mitigation line.
   - The rollback lines were reworded as "ready before you need it".
   - The old "measure release-to-install" lines were merged into the hours metric.
   - The endpoints third-party line lost its duplicated EAM licence text, which now sits in the platform line.

## Evidence used throughout

- **ISM December 2026, Guidelines for system management:** https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management (read in full; Dec-26 controls).
  - ISM-0298: "A centralised and managed approach that maintains the integrity of patches or updates, and confirms that they have been applied successfully, is used to patch or update applications, operating systems, drivers and firmware."
  - ISM-1807 (Rev 1, Dec-26): "Automated methods are used at least daily to identify assets…". ISM-2171: discovery results reconciled with asset registers.
  - ISM-2178: events count from when the organisation "becomes aware, or could reasonably be expected to become aware".
  - ISM-2183: exploited against you, mitigate within 1 h and remediate within 24 h. ISM-2184: investigate for indicators of compromise.
  - ISM-2185: working exploit in online services, internet-facing servers and network devices, and high-risk applications: 4 h and 24 h. ISM-2186: working exploit elsewhere: 24 h and 48 h. ISM-2187: critical internet-facing with no known exploit: 4 h and 48 h.
- **ISM December 2026, Guidelines for security assurance:** https://www.cyber.gov.au/ism/2026-12/guidelines-for-security-assurance. ISM-2202: scanner daily for internet-facing assets and high-risk applications. ISM-2203: weekly for the rest.
- **E8 maturity model:** https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model. Still the November 2023 version; all E8 timeframes on the four pages were re-checked and are correct.
- **ASD Patching applications and operating systems (Nov 2023):** https://www.cyber.gov.au/publication/patching-applications-and-operating-systems. Used for the change-freeze emergency changes, prioritising high-risk users' workstations, and rollback mechanisms.

## patch-server-iis-net.md

- **Own it: new first item.**
  - Before: nothing. The inventory line said "Azure Update Manager covers Azure VMs and non-Azure servers through Azure Arc."
  - After: "**Deploy a central patching platform for every server (Azure Update Manager through Azure Arc, or Configuration Manager).**" It states:
    - Azure VMs have no extra charge.
    - Arc-enabled servers are charged per server per month, unless covered by Defender for Servers Plan 2, Software Assurance, Windows Server pay-as-you-go through Arc, or Arc-enabled ESUs.
    - Hotpatch for Windows Server 2025 through Arc is at no extra cost.
    - Use ConfigMgr where servers can't reach Azure, and WSUS only as an update source.
    - It requires 100% enrolment and cites ISM-0298.

  Evidence:
  - https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq (Pricing section, updated 29 Nov 2026)
  - https://learn.microsoft.com/en-us/azure/update-manager/overview
  - https://learn.microsoft.com/en-us/windows-server/get-started/hotpatch ("Azure Arc-enabled Hotpatch for Windows Server 2025 is now available at no extra cost")
- **Inventory line.**
  - Before: "Azure Update Manager covers… Arc."
  - After: "ISM: automated asset discovery at least daily (ISM-1807)." The Arc text moved into the platform line.
- **Own it: emergency change line.** Moved to Do it (see below).
- **Cadence: new first item.** ISM 1 h / 24 h, then 4 h / 24 h and 24 h / 48 h, with E8 as the baseline.
- **Cadence: internet-facing line.** Added "ISM: critical with no known exploit, mitigate within 4 hours and fix within 48 (ISM-2187)".
- **Do it: new "Run the emergency path on demand".**
  - Azure Update Manager `One-time update`, pilot ring first, then all affected servers.
  - ConfigMgr: a `Required` deployment with installation deadline `As soon as possible`.
  - Hotpatch servers take security fixes without a restart in hotpatch months.

  Evidence:
  - https://learn.microsoft.com/en-us/azure/update-manager/updates-maintenance-schedules
  - https://learn.microsoft.com/en-us/intune/configmgr/sum/deploy-use/manually-deploy-software-updates (deadline "As soon as possible"; "use this manual method to deploy out-of-band software updates")
- **Do it: pre-approved emergency change** (moved from Own it). Before: in Own it. After: in Do it, adding "No wait for the change board".
- **Do it: new "Compress the rings…"** Pilot, check, then all affected servers within the ISM 24 hours.
- **Do it: new "Mitigate within the hour".**
  - Vendor mitigation (Exchange Emergency Mitigation service), firewall, NSG or WAF block, or Defender for Endpoint `Isolate device` (full isolation supports Windows Server 2012 R2 and later). Then ISM-2184.
  - Evidence: https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts
- **Do it: rollback.**
  - Before: "Snapshot, drain and cancel on failure with pre and post events."
  - After: "Have rollback ready before you need it." It keeps the pre/post event text, and adds that one-time runs have no pre-events (snapshot first) and that Hotpatch rollback means uninstalling, then reinstalling the last baseline.
  - Evidence: https://learn.microsoft.com/en-us/azure/update-manager/pre-post-scripts-overview (events run "before and after a scheduled maintenance configuration") and the Hotpatch page ("uninstall the latest update and install the last functional baseline").
- **Prove it: new coverage item.**
  - Reconcile Azure Update Manager (Azure Resource Graph) and ConfigMgr against discovery. Chase servers not assessed in 24 h and Arc agents `Disconnected` or `Expired`.
  - Evidence: https://learn.microsoft.com/en-us/azure/azure-arc/servers/overview (agent status) and the FAQ ("All Update Manager data is stored in Azure Resource Graph").
- **Prove it: metric (correctness fix).**
  - Before: "Measure release-to-install time… Internet-facing: 48 hours… Beyond Essential Eight: set and record a target."
  - After: "Measure, in hours, time to mitigate and time to remediate…", from awareness (ISM-2178), with the ISM figures and E8 48 h as the floor.
  - Why: "set and record a target" is out of date now that ISM December 2026 sets timeframes.
- **Sources added:** the ISM system management page, Azure Update Manager FAQ, Update options, Arc overview, ConfigMgr manual deploy, Defender for Endpoint response actions, and Exchange EM Service.

## patch-endpoints.md

- **Own it: new first item.** "**Deploy a central patching platform for every Windows endpoint (Windows Autopatch, or Intune Windows update policies), plus one for third-party apps.**" It states:
  - Autopatch licences: Business Premium, A3+, E3+ or F3.
  - Third-party apps: EAM (add-on or Intune Suite, or Microsoft 365 E5 as it rolls out) or ConfigMgr third-party update catalogs.
  - Microsoft recommends Intune for Windows 10 and 11, and Azure Update Manager doesn't patch them.
  - It requires 100% enrolment and cites ISM-0298.

  Evidence:
  - The AUM FAQ: "We recommend that you use Microsoft Intune as the solution for keeping Windows 10 and Windows 11 devices up to date."
  - https://learn.microsoft.com/en-us/intune/app-management/deployment/enterprise-app-management (updated 12 Nov 2026): "requires a subscription in addition to Microsoft Intune Plan 1 or Plan 2"; "standalone SKU or as part of the Microsoft Intune Suite". The M365 E5 wording is carried over from today's earlier verification of Intune What's new.
  - The Autopatch licences were confirmed earlier today (verify-topics-patch-harden.md).
- **Cadence: new first item.** ISM hours: 4 h / 24 h for high-risk applications, 24 h / 48 h for other endpoint software. Workstation OSs fall under "assets other than…" (ISM-2186).
- **Do it: new "Run the emergency path: expedite the fix (Intune expedited quality update policy)".**
  - Licence: Intune Plan 1 and a Windows licence with the Autopatch entitlement. Editions: Pro, Pro Education, Enterprise and Education, not LTSC.
  - Hotpatch-eligible Windows 11 Enterprise 24H2+ devices install security fixes without a restart.
  - EAM auto-update reaches all targeted devices at once.

  Evidence:
  - https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-quality-updates
  - The Hotpatch note in the Windows Server Hotpatch page (client hotpatch: Windows 11 Enterprise 24H2 or later, through Autopatch)
  - The EAM page ("No rollout rings or phased deployment")
- **Do it: new pre-approved emergency change, compressed rings and mitigation lines.**
  - Isolation is in Defender for Endpoint Plan 1 and Plan 2: the response-actions page lists "Isolate device" in Plan 1's actions.
  - High-risk users first: from the ASD patching publication, "Patching in resource constrained environments".
- **Do it: rollback.** Before: "Roll back a bad release, then resume." After: "Have rollback ready before you need it, then resume." The detail is unchanged.
- **Do it: third-party apps line.** Before: it included the EAM licence parenthetical. After: the parenthetical was removed (it duplicated the new platform line).
- **Prove it: new coverage item.** Reconcile Intune and Autopatch device lists against Defender for Endpoint device discovery and Entra ID (ISM-1807, ISM-2171).
- **Prove it: metric.**
  - Before: "Measure release-to-install time per stream against the Essential Eight timeframes."
  - After: "Measure time to patch per stream: hours for exploited flaws, days for the rest." Exploited flaws are measured against ISM 1 h / 24 h from awareness, and the rest against E8.
- **Sources added:** the ISM system management page, Manage Windows quality updates, the Azure Update Manager FAQ, and Defender for Endpoint response actions.

## patch-network-firmware.md

- **Own it: new first item.** "**Deploy a central patching platform for every network and security device.**" It names:
  - Catalyst Center SWIM.
  - Meraki Dashboard.
  - Nexus Dashboard (NX-OS fabrics) or APIC (ACI).
  - Intersight, where every server in the UCS domain must be at the Essentials tier or above.
  - FMC, or cloud-delivered FMC in Security Cloud Control.
  - Panorama, or Strata Cloud Manager (NGFW updates need SCM Essentials or Pro; Prisma SD-WAN IONs).

  It requires 100% enrolment, with any exceptions listed with an owner and a manual procedure, and cites ISM-0298.

  Evidence:
  - https://www.cisco.com/c/en/us/td/docs/unified_computing/Intersight/b_Intersight_Managed_Mode_Configuration_Guide/m_review_map_firmware_management.html ("All servers in the Cisco UCS Domain must be at license tier Essentials or higher")
  - https://docs.paloaltonetworks.com/ngfw/administration/update-firewalls ("Applies to: Strata Cloud Manager Essentials and Strata Cloud Manager Pro")
  - https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/upgrade/cdfmc/upgrade-ftd-with-cdfmc.html (the cdFMC upgrade guide)
- **Release register line.**
  - Before: "Catalyst Center, Meraki Dashboard, Nexus Dashboard and Panorama inventories. E8: automated asset discovery at least fortnightly."
  - After: "Export it from the platforms above. E8: … at least fortnightly; ISM: at least daily (ISM-1807)."
- **Own it: emergency change line.**
  - Before: "Pre-approve an emergency change… No fix yet: apply the vendor workaround or restrict access…"
  - After: moved to Do it. The workaround text merged into the new mitigation line.
- **Cadence: new first item.** ISM 1 h / 24 h, then 4 h / 24 h and 24 h / 48 h, plus ISM-2187 (4 h / 48 h for critical internet-facing with no known exploit). E8 is the baseline.
- **Do it: new "Run the emergency path from the platform".**
  - SWIM: distribute, then activate `Now`.
  - FMC: `Prepare for upgrade`, then upgrade.
  - Panorama: push the hotfix from `Device Deployment > Software`.
  - SCM: one-time schedule with `Download software in advance`.
  - Intersight: `Upgrade Firmware`.

  Evidence:
  - The SCM update-firewalls page ("A software update schedule is a one time event…"; "Download software in advance")
  - The existing Catalyst Center and FMC sources and the cisco-firewall product page (FMC 10.0 upgrade guide)
- **Do it: new compressed rings line, and a mitigation line.** The mitigation line covers:
  - The advisory workaround, or restricting access to the vulnerable service.
  - Palo Alto Networks Threat IDs, and Snort rules on Cisco Secure Firewall.
  - Cisco Live Protect where supported, with "check with Cisco" per STYLE.md.
  - Then ISM-2184.
- **Do it: rollback.**
  - Before: "Keep a rollback path for every upgrade."
  - After: "Have a rollback path ready before every upgrade, emergencies included." It adds FMC `Enable revert after successful upgrade`, already stated on the cisco-firewall product page from the FMC 10.0 upgrade guide.
- **Prove it: new coverage item.** Catalyst Center reachability, Meraki device status, Panorama `Managed Devices > Summary` Device State, the FMC device list, and Intersight claimed targets, reconciled against daily discovery.
- **Prove it: metric.**
  - Before: "Rescan after every rollout and measure advisory-to-fixed time. Internet-facing: 48 hours for critical or exploited."
  - After: "Rescan after every rollout and measure, in hours, time to mitigate and time to fix", with the ISM figures and E8 48 h as the floor.
- **Sources added:** the ISM system management page, the Intersight firmware page, the FMC 10.0 Upgrade Threat Defense page, the cdFMC upgrade guide, and Update NGFWs managed by Strata Cloud Manager.

## patch-automation.md

- **Own it: new first item.** "**Deploy one central patching platform per asset class, and drive them through APIs and your change system.**" It covers:
  - Servers: Azure Update Manager (REST API, CLI, PowerShell, Azure Policy).
  - Endpoints: Autopatch or Intune (Microsoft Graph).
  - Network: each vendor's controller.
  - Change: Azure Update Manager pre and post events through Event Grid (webhooks, Azure Functions), and the Catalyst Center ITSM integration raising ServiceNow change requests for SWIM events.

  Evidence:
  - The AUM FAQ ("supports the REST API, the Azure CLI, and Azure PowerShell")
  - https://learn.microsoft.com/en-us/azure/update-manager/pre-post-scripts-overview ("uses Event Grid… Azure Webhooks, Azure Functions")
  - https://www.cisco.com/c/en/us/support/docs/cloud-systems-management/catalyst-center/222374-scope-underlying-concepts-of-catalyst-ce.html ("System > Settings > Destinations > ITSM"; SWIM events trigger change request workflows)
  - The EAM page (Graph API)
- **Cadence: new first item.** ISM hours across every asset class.
- **Cadence: discovery line (currency fix).**
  - Before: "Discover assets automatically at least fortnightly."
  - After: "at least daily (ISM) and reconcile with your asset registers. ISM-1807, ISM-2171. E8 minimum: fortnightly."
- **Cadence: scanning line (currency fix).**
  - Before: "Scan for missing patches on the Essential Eight clock."
  - After: "…on the Essential Eight clock, or faster", adding ISM daily scanning for internet-facing assets and high-risk applications and weekly for the rest (ISM-2202, ISM-2203).
- **Do it: three new lines.**
  - Script the emergency path for each asset class, with rollback ready, and rehearse it (rehearsal interval: set and record a target).
  - Pre-approve the emergency change type.
  - Script the interim mitigations.
- **Prove it: new cross-class coverage item.**
- **Prove it: metric.**
  - Before: "Measure time to patch: release date to installed date, per asset class."
  - After: hours for exploited flaws (ISM, from awareness), and days against E8 for the rest.
- **Sources added:** the ISM system management and security assurance pages, the AUM FAQ, AUM pre and post events, Manage Windows quality updates, Catalyst Center ITSM integration, and Defender for Endpoint response actions.

## Errors and currency issues found in existing controls

- **"Beyond Essential Eight: set and record a target"** (server, Prove it) is out of date: the ISM (December 2026) now sets hour-level timeframes. Fixed.
- **"Discover assets automatically at least fortnightly"** (automation) and **"E8: automated asset discovery at least fortnightly"** (network) are correct for E8 but miss ISM-1807 Rev 1 (Dec-26), which requires daily. Fixed by stating both.
- **Scanning cadence** (automation) missed ISM-2202 and ISM-2203. Added.
- **Unchanged.** No other errors were found. The following were re-checked or rest on today's earlier verification (`review/verify-topics-patch-harden.md`):
  - E8 timeframes and Hotpatch licensing
  - Azure Update Manager window and offset limits
  - Autopatch licences
  - Update ring values
  - PAN-OS HA upgrade order
  - Cisco and Palo Alto Networks advisory schedules

## Judgement calls and things a reviewer should check

- **The "first hour" pilot.** The coordinator asked for "a pilot group in the first hour". No ISM or E8 source sets a pilot timing, and the rules say timeframes come only from the E8 or the ISM. So the pages say "pilot, check, then everything within the ISM 24 hours".
- **The ISM 1 h / 24 h applies only when exploitation against your organisation is detected or suspected (ISM-2183).** A working exploit that exists in the wild falls under 4 h / 24 h (internet-facing) or 24 h / 48 h. The pages state the distinction rather than "exploited flaws: 1 hour" in general.
- **"High-risk applications" is not defined** on the ISM system management page I read. The pages use the term without defining it.
- **Snort rules on Cisco Secure Firewall as an interim mitigation** were not fetched this session. This is general Cisco and Talos practice; the Palo Alto Threat ID wording matches the paloalto-ngfw product page.
- **APIC as the ACI upgrade platform** was not fetched this session. It's consistent with the cisco-nexus-dashboard product page ("Dashboard, APIC and fabric releases").
- **The Catalyst Center ITSM (ServiceNow) document** was prepared for Catalyst Center 2.3.5.6, dated 11 Sep 2024. Check that the bundle is still in 3.x.
- **Licences not stated:** Catalyst Center and Meraki. I didn't verify which tier gates SWIM, and Meraki firmware management comes with the Dashboard licence.
- **Panorama hotfix push:** the menu path is from the existing page. That hotfix releases appear in `Device Deployment > Software` is my inference from standard PAN-OS behaviour, not a quoted source.
- **Side finding (not edited):** `framework.md` already cites the ISM December 2026 timeframes, but its E8 table doesn't mention ISM daily discovery (ISM-1807) or daily/weekly scanning (ISM-2202, ISM-2203).
