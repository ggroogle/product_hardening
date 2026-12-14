# Verify pass 2: patch-platform, "patch in hours" and posture items (topic pages and framework)

Date: 2026-12-15. Independent fact-check of the pass-2 changes in `guide/content/topics/` (patch-server-iis-net, patch-endpoints, patch-network-firmware, patch-automation, harden-baselines, validate-exposure-tenable) and `guide/content/framework.md` (Loop item 3; Patch and Harden rows of the Operating rhythm table). Writers' logs tested: `review/write-patch-platform-topics.md` and `review/write-posture-topics.md`. build.py not run; product pages not touched.

## Summary

- About 52 added or changed lines checked. 18 lines corrected in 5 files (framework.md and the four patch pages). harden-baselines.md and validate-exposure-tenable.md needed no changes.
- No invented numbers found: every hours, days and cadence figure traces to the ISM (December 2026), the Essential Eight, or a vendor doc. Where no source exists, the pages say "set and record a target".
- No pre-existing fact was lost in the merges. There are no CVE numbers, no US spellings outside product names (Policy Analyzer and Optimizer, Catalyst Center, Compliance Center), and no duplicate items.

## ISM-2176 to ISM-2198 as published (December 2026)

Source: https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management (fetched today).

| Control | Condition | Mitigate | Remediate |
|---|---|---|---|
| ISM-2183 | Exploitation **against the organisation detected or reasonably suspected** | 1 hour | 24 hours |
| ISM-2185 | Working exploit known to exist: online services, internet-facing servers, internet-facing network devices, high-risk applications | 4 hours | 24 hours |
| ISM-2186 | Working exploit known to exist: all other assets | 24 hours | 48 hours |
| ISM-2187 | Critical, no known working exploit: online services, internet-facing servers and network devices, high-risk applications | 4 hours | 48 hours |
| ISM-2188 | Critical, no known working exploit: other assets | n/a | 7 days |
| ISM-2189 | Non-critical, no known working exploit: online and internet-facing assets, high-risk applications | n/a | 7 days |
| ISM-2190 | Non-critical, no known working exploit: other assets | n/a | 2 weeks |

Clock rules:

- ISM-2178: an event counts from when the organisation becomes aware, or could reasonably be expected to.
- ISM-2179: **temporary mitigation** timeframes start at the event.
- ISM-2180: **permanent remediation** timeframes start when a suitable fix becomes available.
- ISM-2182: in an accelerated response, remediation runs from the event or from fix availability, **whichever is later**.

Other controls:

- ISM-2184: investigate for indicators of compromise.
- ISM-2197 and ISM-2198: verify mitigations and remediations work, inside their timeframes.

**Answer to the brief's question.** "Mitigate within 1 hour" applies only to exploitation detected or reasonably suspected **against your organisation** (ISM-2183). It doesn't cover exploitation in the wild or a known working exploit; those fall under 4 h / 24 h (ISM-2185) or 24 h / 48 h (ISM-2186). The pages' cadence items already drew this line correctly. Four "how" lines and framework Loop item 3 overgeneralised it, and those are fixed below.

## Corrections (before → after)

### 1. Clock start (all four patch pages, Cadence item 1)

- Before: "Clocks start when you knew, or should have known."
- After: "Mitigation clocks start when you knew, or should have known; remediation clocks at the later of that and fix availability (ISM-2178 to ISM-2182)."
- Why: the remediation clock starts when a fix is available (ISM-2180), not at awareness. In an accelerated response it starts at the later of the two (ISM-2182).
- Evidence: ISM system management page, controls ISM-2178 to ISM-2182.

### 2. Condition wording (all four patch pages, Cadence item 1, bold text)

- Before: "**Exploited against you: mitigate within 1 hour …**"
- After: "**Exploited against you (detected or suspected): mitigate within 1 hour …**"
- Why: ISM-2183 is triggered when exploitation is "detected or reasonably suspected".

### 3. Compressed rings (server, endpoints, network: bold text; automation: "Script the emergency path")

- Before: "… then every affected server / every device / the rest / everything within the ISM 24 hours."
- After: "… inside the ISM remediation timeframe (24 hours if exploited against you)."
- Why: the 24 hours applies to ISM-2183 and ISM-2185 only. A working exploit on other assets allows 48 hours (ISM-2186), and critical with no known exploit allows 48 hours (ISM-2187). "Exploited flaw" in the bold text is broader than ISM-2183.

### 4. Interim mitigation (all four patch pages)

- Before, bold text: "**Mitigate within the hour while the fix rolls out.**" (server, endpoints, network) and "**Script the interim mitigations too, so they land within the hour.**" (automation).
- After, bold text: "**Mitigate while the fix rolls out: within the hour if exploited against you.**" and "**… so they land within the hour when a flaw is exploited against you.**"
- Before, closing sentence: "Then check for compromise (ISM-2184)."
- After, closing sentence: "Verify it works inside the same timeframe (ISM-2197), then check for compromise (ISM-2184)."
- Why: the 1 hour is specific to ISM-2183. ISM-2197 requires mitigations to be verified inside the mitigation timeframe, which the lines left out.

### 5. Hours metrics (all four patch pages, Prove it)

- Server, before: "From when you knew (ISM-2178)."
- Server, after: "Mitigation from when you knew; remediation from when the fix was available, or when you knew if later (ISM-2178 to ISM-2182)."
- Network: the same change, worded for "fix".
- Endpoints, before: "Exploited: time to mitigate and to remediate from when you knew (ISM-2178) …"
- Endpoints, after: "Exploited against you: time to mitigate from when you knew, and to remediate from when the fix was available or when you knew if later (ISM-2178 to ISM-2182) …"
- Automation, before: "Exploited: awareness to mitigation and to remediation (ISM-2178) …"
- Automation, after: "Exploited against you: awareness to mitigation, and fix availability (or awareness, if later) to remediation (ISM-2178 to ISM-2182) …"
- Why: the same clock rule as correction 1. Measuring remediation from awareness would mis-score cases where the fix ships after you learn of the flaw.

### 6. framework.md, Loop item 3

- Before: "… exploited flaws in hours (ISM: mitigate within 1 hour, remediate within 24 hours), everything else inside the Essential Eight timeframes."
- After: "… flaws exploited against you in hours (ISM: mitigate within 1 hour, remediate within 24 hours), everything else inside the ISM and Essential Eight timeframes."
- Why: 1 h / 24 h is ISM-2183 only. "Everything else" is also governed by the ISM (4 h / 24 h for working exploits on internet-facing assets, and 7 days and 2 weeks under ISM-2188 to ISM-2190), not only by the Essential Eight.

### 7. framework.md, Patch row, "Evidence it works" column

- Before: "… hours from advisory to mitigation and to remediation for exploited flaws"
- After: "… for exploited flaws, hours to mitigate (from awareness) and to remediate (from fix availability)"
- Why: the ISM clock is awareness (ISM-2178) or fix availability (ISM-2180), not the advisory date.

## Confirmed correct (no change)

### ISM controls (December 2026)

- ISM-0298: the centralised and managed approach to patching.
- ISM-1807 Rev 1: discovery at least daily.
- ISM-2171: discovery results reconciled with asset registers.
- ISM-2187: 4 h / 48 h, critical with no known exploit, internet-facing.
- ISM-2202: scanning at least daily for online and internet-facing assets and high-risk applications.
- ISM-2203: scanning at least weekly for other assets.
- ISM-2201, ISM-2204, ISM-2205, ISM-2206, ISM-2118 and ISM-2209 (pre-existing).
- ISM-1526, ISM-1636 and ISM-1587 (cyber security roles).
- ISM-1037: gateways tested after configuration changes and at least every six months.
- ISM-1409, ISM-1246, ISM-1914 and ISM-1916.

Evidence:

- https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management
- https://www.cyber.gov.au/ism/2026-12/guidelines-for-security-assurance
- https://www.cyber.gov.au/ism/2026-12/guidelines-for-cyber-security-roles
- https://www.cyber.gov.au/ism/2026-12/guidelines-for-gateways

The harden-baselines line "assessed independently" is supported by the security assurance chapter's guidance: assessors "should be independent of the systems being assessed". That is guidance text, not a control, and ISM-1636 is cited for the assessment itself.

### Microsoft

**Azure Update Manager pricing** (https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq):

- No extra charge for Azure VMs.
- Arc-enabled servers are charged per server per month.
- The exemptions match the page: Arc-enabled ESUs, Defender for Servers Plan 2, Software Assurance or Windows Server subscription, and Windows Server pay-as-you-go through Arc.
- The FAQ also says: "We recommend … Intune … for Windows 10 and Windows 11", and "All Update Manager data is stored in Azure Resource Graph".

**Hotpatch** (https://learn.microsoft.com/en-us/windows-server/get-started/hotpatch):

- "Azure Arc-enabled Hotpatch for Windows Server 2025 is now available at no extra cost."
- Rollback means uninstalling the update, then installing the last functional baseline.

**Azure Update Manager scheduling:**

- One-time update, on demand: https://learn.microsoft.com/en-us/azure/update-manager/updates-maintenance-schedules
- Pre and post events apply to scheduled maintenance configurations: https://learn.microsoft.com/en-us/azure/update-manager/pre-post-scripts-overview

**Azure Arc agent status** (https://learn.microsoft.com/en-us/azure/azure-arc/servers/overview): `Disconnected`, then `Expired` after 45 days.

**Configuration Manager** (https://learn.microsoft.com/en-us/intune/configmgr/sum/deploy-use/manually-deploy-software-updates): `Required` deployment with installation deadline `As soon as possible`.

**Intune quality update policies** (https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-quality-updates):

- Licences: Intune Plan 1 and a Windows licence with the Autopatch entitlement.
- Editions: Pro, Pro Education, Enterprise and Education; LTSC isn't supported.

**Defender for Endpoint `Isolate device`** (https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts):

- Included in Plan 1 and Plan 2.
- Full isolation runs on Windows Server 2012 R2 and later.

**Defender for Cloud secure score** (https://learn.microsoft.com/en-us/azure/defender-for-cloud/secure-score-security-controls):

- Each control is calculated every eight hours.
- Recommendations added in the last 30 days carry a `New` tag.
- The `Secure Score Over Time` workbook exists.

**Microsoft Secure Score** (https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score-history-metrics-trends): `Metrics & trends` includes a "Regression trend".

**ScubaGear** (https://github.com/cisagov/ScubaGear): `Invoke-SCuBADiff` compares two runs.

### Palo Alto Networks

**AIOps for NGFW Premium end of sale** (https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/about):

- "Palo Alto Networks has announced May 8, 2025, as the end-of-sale date for the AIOps for NGFW Premium licenses."
- "AIOps for NGFW Premium customers → Migrated to Strata Cloud Manager Pro."
- Strata Cloud Manager Essentials replaces AIOps for NGFW Free.

**Compliance Center** (https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/compliance-center):

- Needs Strata Cloud Manager Pro.
- With CloudConnector 3.0.0 or later, Panorama sends its config "during each local commit".
- Device telemetry is sent daily.
- The dashboard has a Compliance Trend graph.

**Best Practices** (https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/overview/built-in-best-practices): daily reports. The licence list covers Prisma Access, AIOps for NGFW Premium, Prisma SD-WAN, and Strata Cloud Manager Essentials and Pro.

**Strata Cloud Manager firewall updates** (https://docs.paloaltonetworks.com/ngfw/administration/update-firewalls):

- Applies to Strata Cloud Manager Essentials and Pro.
- A software update schedule is a one-time event.
- The schedule has a `Download software in advance` option.

### Cisco

**Nexus Dashboard Configuration Compliance** (https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/configuration-compliance.html): runs every 24 hours by default (configurable from 30 to 3,600 minutes) and marks devices In-Sync or Out-of-Sync.

**Intersight server profile drift** (https://www.cisco.com/c/en/us/td/docs/unified_computing/Intersight/b_Intersight_Managed_Mode_Configuration_Guide/m_server_profiles.html): endpoints are checked every 30 minutes, and a drifted profile is shown as `Inconsistent`.

**Policy Analyzer and Optimizer** (https://docs.manage.security.cisco.com/c-about-policy-analyzer-and-optimizer.html): runs scheduled analysis every 24 hours and supports cloud-delivered and supported on-premises Management Center.

**Management Center** `Prepare for upgrade` and `Enable revert after successful upgrade`: these match the cisco-firewall product page (FMC 10.0 upgrade guide).

### Tenable (docs.tenable.com only)

**Host audits** (https://docs.tenable.com/vulnerability-management/Content/Explore/host-audits-intro.htm):

- Seven results: Passed, Failed, Warning, Info, Skipped, Error and Unknown.
- Data is retained for 15 months.

**Host audit filters** (https://docs.tenable.com/vulnerability-management/Content/Explore/host-audit-filters.htm): `Benchmark` and `Result` filters exist.

**Host audit reports** (https://docs.tenable.com/vulnerability-management/Content/Explore/generate-host-audit-reports.htm):

- The "Host Audit Summary by Benchmark" template shows the percentage passed and per-asset status.
- Reports can be scheduled.

**Scan scheduling** (https://docs.tenable.com/vulnerability-management/Content/Scans/BasicSettings.htm): `Enable Schedule` offers Once, Daily, Weekly, Monthly and Yearly.

**Third-party rule:** each Tenable control is worded as a generic action (scheduled audit, run-to-run comparison, regression count, benchmark trend) that any scanner with configuration audits can perform.

## Not changed; for the coordinator

1. **ISM-2188 to ISM-2190 aren't stated on the patch pages.** The cadence items still give only Essential Eight days and weeks for non-exploited flaws. The ISM sets these timeframes:
   - Critical with no known exploit, other assets: 7 days.
   - Non-critical, internet-facing: 7 days.
   - Non-critical, other assets: 2 weeks.

   These are stricter than the Essential Eight's two weeks and one month. framework.md covers them by reference ("ISM-2183 to ISM-2190"). Consider one line per page in a later content pass.
2. **"The Essential Eight 48 hours is the minimum baseline / floor"** is editorial framing, not ASD wording. It is accurate in effect, because the ISM is stricter.
3. **Writer-flagged items not re-fetched** (consistent with the product pages and plausible, but unverified this pass):
   - APIC as the ACI upgrade platform.
   - Snort rules as an interim mitigation.
   - The Panorama hotfix push path.
   - The Catalyst Center ITSM bundle's support in 3.x.
4. **Cisco Live Protect is Beta on Meraki** (per the cisco-catalyst-meraki product page). The topic lines say "where supported; check with Cisco", which is acceptable.
