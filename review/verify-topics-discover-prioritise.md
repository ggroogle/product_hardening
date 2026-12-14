# Verification log: Discover and Prioritise capability pages, framework.md (2026-12-15)

Scope: `guide/content/topics/discover-attack-surface.md`, `discover-end-of-life.md`, `discover-azure-posture.md`, `discover-m365-review.md`, `prioritise-rapid-exposure.md`, `prioritise-vuln-scanning.md`, `prioritise-e8-gap.md`, `prioritise-copilot-access.md`, and `guide/content/framework.md`. build.py was not run.

All sources below were fetched live on 2026-12-15. cyber.gov.au and learn.microsoft.com pages were fetched with curl and grepped. CISA, Cisco and Palo Alto pages were read with WebFetch.

## Headline finding: the ISM changed on 3 December 2026

The current ISM is **December 2026** (https://www.cyber.gov.au/ism shows "Information security manual (December 2026)"). The change log is the "ISM December 2026 changes" PDF: https://www.cyber.gov.au/sites/default/files/2026-11/ISM%20December%202026%20changes%20%28December%202026%29.pdf

- **Rescinded:** the Essential Eight patching controls ISM-1690 to 1697, 1751, **1876, 1877**, 1878, 1879, 1901 to 1904, and the scanning controls **ISM-1698 to 1703**, 1752, **1900**, 1921. The writers cited these as current.
- **ISM-1807** was changed from "at least fortnightly" to "**at least daily**". New controls: ISM-2170 (discover from internal and external perspectives) and ISM-2171 (reconcile discovery results with the registers).
- **New scanning controls:** ISM-2201 (scan from inside and outside), ISM-2202 (scan daily: online services, internet-facing servers and network devices, and high-risk applications), ISM-2203 (scan everything else weekly) and ISM-2204 (targeted scans on new threat information).
- **ISM-2118 was split:** ISM-2118 now covers vulnerability assessments and ISM-2209 covers penetration tests. Both are still due before deployment, before significant changes and at least every six months.
- **New vulnerability response timeframes, ISM-2183 to ISM-2190. They are real and current**, at https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management:
  - Exploited against you: mitigate within 1 hour, remediate within 24 hours (ISM-2183). Investigate for IOCs (ISM-2184).
  - Working exploit:
    - Online services, internet-facing assets and high-risk apps: 4 hours / 24 hours (ISM-2185).
    - Other assets: 24 hours / 48 hours (ISM-2186).
  - Critical, no exploit:
    - Internet-facing: 4 hours / 48 hours (ISM-2187).
    - Other assets: 7 days (ISM-2188).
  - Non-critical, no exploit:
    - Internet-facing: 7 days (ISM-2189).
    - Other assets: 2 weeks (ISM-2190).
  - Related controls: attack paths are mitigated within 4 or 24 hours (ISM-2191, ISM-2192). Prioritisation factors are ISM-2173. Severity scores must not be the only basis (ISM-2174). Clocks start when you become, or could reasonably have become, aware (ISM-2178, ISM-2179).
- The validate writer's summary (1 hour/24 hours; 4 h/24 h and 24 h/48 h; 4 h/48 h, 7 days, 7 days, 2 weeks) matches the ISM exactly.
- **The Essential Eight maturity model has not changed.** The page still says "Essential Eight maturity model (November 2023)", and its requirements (fortnightly discovery; daily, weekly and fortnightly scans; 48 hours, 2 weeks and 1 month) are as before. The December ISM pages no longer show "Essential 8: ML…" tags on any control.
- The old generic ISM URLs (`/business-government/.../ism/cyber-security-guidelines/...`) still redirect to the **2026-09** release. I re-pointed the ISM source links on every page I edited to `/ism/2026-12/...`.

I confirmed every remaining ISM number cited on the 8 pages in the December 2026 guidelines, with matching wording: ISM-0336, 0304, 0912, 1071, 1163, 1493, 1501, 1563, 1564, 1587, 1637, 1643, 1704, 1736, 1753, 1808, 1809, 1905, 1966, 1981 and 1982. A grep of all of `guide/content` finds no other citations of the rescinded numbers.

## framework.md

| Before | After | Evidence |
|---|---|---|
| E8 row "Other applications and drivers \| Fortnightly \| 1 month \| 1 month" | Split into "Other applications \| Fortnightly \| 1 month \| 1 month" and "Drivers and firmware (ML3 only) \| Fortnightly \| 48 hours \| 1 month". Drivers and firmware appear only at ML3, where critical or exploited means 48 hours. | https://www.cyber.gov.au/publication/essential-eight-maturity-model (ML3 patch applications and patch operating systems) |
| Rhythm, Discover: "Continuously (automated inventory); external attack-surface scan at least weekly" | "Automated discovery at least daily, from inside and outside the network (ISM); at least fortnightly for the Essential Eight". "Weekly" had no source. | ISM-1807, ISM-2170: https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management |
| Rhythm, Prioritise: "…at the Essential Eight frequencies below" | Adds "(daily or weekly under the ISM)" | ISM-2202, ISM-2203: https://www.cyber.gov.au/ism/2026-12/guidelines-for-security-assurance |
| Rhythm, Validate: "before deployment, after significant change and at least every six months (ISM)" | "…before significant changes…". The ISM says "prior to the deployment of significant changes". | ISM-2118, ISM-2209 (same page) |
| Rhythm, Harden: "drift review at least quarterly" (no source) | "drift measured continuously", in line with harden-baselines.md ("Measure drift continuously") | STYLE.md timeframe rule |
| No mention of the new ISM timeframes | Added a sentence after the E8 table: the ISM (December 2026) sets much shorter timeframes, with examples (1 h/24 h exploited against you; 4 h/24 h for a working exploit on internet-facing assets), linked to ISM-2183 to ISM-2190; the E8 maturity model (November 2023) hasn't changed | System management page above |
| Source "ASD: Information Security Manual" (generic URL) | "ASD: Information security manual (December 2026)" plus the "ISM December 2026 changes" PDF | URLs above |

Checked and correct: every ML2 figure in the E8 table (online services daily, 48 hours, 2 weeks; office suites etc. weekly, 2 weeks, 48 hours at ML3; internet-facing OS daily, 48 hours, 2 weeks; workstation and internal OS fortnightly, 1 month, 48 hours at ML3; other applications fortnightly from ML2, 1 month).

## discover-attack-surface.md

| Before | After | Evidence |
|---|---|---|
| "**Run automated asset discovery at least fortnightly.**" | "**Run automated asset discovery at least daily.** ISM-1807 (December 2026); the Essential Eight minimum is fortnightly…" | ISM changes PDF; system management (2026-12) |
| "**Scan the external attack surface at least weekly.** CISA BOD 23-01…" ("weekly" is a US federal figure only) | "**Include the external attack surface in every discovery run.** Discover from inside and outside the network (ISM-2170). CISA BOD 23-01 sets every 7 days for US federal agencies." | ISM-2170; BOD 23-01 "every 7 days": https://www.cisa.gov/news-events/directives/bod-23-01-improving-asset-visibility-and-vulnerability-detection-federal-networks |
| Prove: "Reconcile … with the register **every week**" (invented cadence) | "Reconcile discovery results with the register … ISM-2171." The EASM 7- and 30-day dashboard filters are kept. | ISM-2171; https://learn.microsoft.com/en-us/azure/external-attack-surface-management/understanding-dashboards |
| "**Scan the whole internet for your exposed services (Cortex Xpanse).** … Palo Alto indexes all IPv4…" | "**Watch your internet-facing services from outside (Cortex Xpanse).** … Palo Alto says it indexes all IPv4 addresses multiple times a day." (Attributed as a vendor claim. The reader doesn't scan the internet.) | https://www.paloaltonetworks.com/cortex/cortex-xpanse ("indexing all IPv4 addresses multiple times a day"). Xpanse is still a standalone product next to Cortex Exposure Management, with no end-of-sale notice. |
| Links: MDE "Onboard every workstation and server"; Catalyst Center "Match Cisco advisories to your device inventory"; Cisco firewall "No management on outside interfaces"; NGFW "Management interface off the internet"; Cortex Cloud "Onboard cloud accounts at organisation scope"; "Vulnerability scanning" | "Unmanaged devices, internet-facing tag, network device scans"; "Scheduled device discovery and inventory export"; "Firewall inventory and interfaces that accept management"; "Firewall inventory and exposed management interfaces"; "Onboarded cloud accounts and asset owners"; "Vulnerability scanning and pen testing" (page title) | Each target's `## Discover` group |
| ISM sources (generic URLs → 2026-09) | `/ism/2026-12/…` | — |

Checked and correct:
- **Defender EASM:** not retired or merged. The Learn overview (updated 24 April 2026) has no retirement notice, and Security Exposure Management's What's new describes an EASM integration, not a replacement. Seeds (domains, IP blocks, hosts, email contacts, ASNs, Whois orgs) are right. Approved Inventory is scanned daily. Candidate and Requires Investigation states, `Kind` = SSL Cert, and the domains-expiring-in-30-days example are all right.
- **MDE device discovery:** `System > Settings > Device discovery`, Standard discovery, authenticated SNMP scans, and `…> Enterprise IoT` are right. IoT vulnerability assessment needs the Enterprise IoT Security licence (Microsoft 365 E5 or standalone).
- **Internet-facing tag:** Windows only; dropped after 48 hours without events; `DeviceInfo | where IsInternetFacing`.
- **Defender for Cloud Apps:** 31,000+ apps, 90+ risk factors, analysis four times a day, Cisco and Palo Alto log formats.
- **Security Exposure Management:** connectors for ServiceNow CMDB, Tenable, Qualys and Rapid7; Public Cloud only.
- **CISA BOD 23-02:** device list and 14 days.
- **CISA/ASD OT inventory guidance:** ASD's ACSC is a co-author; the attributes, zones and conduits, and emergency-change updates are right.
- **E8 assessment guide:** "align with daily or weekly", "immediately investigated and treated as suspicious", and the date/time stamp evidence are right.

## discover-end-of-life.md

| Before | After | Evidence |
|---|---|---|
| Windows Server "Supported versions and ESU enrolment" (the group has no ESU content) | "Server OS inventory and end-of-support tags" | microsoft-windows-server.md `## Discover` |
| Windows 11 "Supported versions and feature updates" | "Windows version inventory and end-of-support tags" | microsoft-windows-11.md |
| SQL Server "Supported versions" | "Instance inventory with version and update level" | microsoft-sql-server.md |
| Exchange Server "Move to Exchange Server SE or Exchange Online" (not in the group) | "Exact build of every Exchange server" | microsoft-exchange-server.md |
| Catalyst switches "Recommended IOS XE release" (not in the group) | "Switch release inventory and EoX support dates" | cisco-catalyst-standalone.md |
| Catalyst Center "Upgrade legacy devices" | "EoX end-of-life tracking per device" | cisco-catalyst-center.md |
| NGFW "PAN-OS end-of-life planning" (the group has no EoL content) | "Model and PAN-OS version inventory" | paloalto-ngfw.md |
| Cortex XDR "Supported agent versions" | "Agent versions grouped by release" | paloalto-cortex-xdr.md |
| ISM sources (generic) | `/ism/2026-12/…` | — |

Checked and correct:
- ISM-1905, 1704, 0304, 1501, 1753, 1981, 1982 and 1809, and the E8 removal and replacement levels.
- DVM path (`Endpoints > Vulnerability management > Inventories`, or under `Exposure management`), the end-of-support tag and the 3–4 hour refresh.
- `winver` and `cat /etc/os-release` (assessment guide).
- Catalyst Center 2.3.7: `Provision > Inventory`, EoX Status, Consent to Connect, APs not supported.
- Cisco "typically six (6) months" notice.
- Microsoft Lifecycle "Export Product Lifecycle Information".
- ESU via Arc: the portal shows coverage and gaps.
- ASD legacy IT ("realistic and regular cadence", aggregate risk, procurement lifecycle, phased replacement, MFA at the jump server, power on only when in use).
- ASD edge guidance (plan to replace before EOL; IOCs for EOL devices).

## discover-azure-posture.md

| Before | After | Evidence |
|---|---|---|
| Azure "Defender for Cloud, Azure Policy and landing zone" | "Subscriptions, public IP addresses and attack paths" | microsoft-azure.md `## Discover` |
| Windows Server "Server patching and hybrid management" | "Arc server inventory and servers not onboarded" | microsoft-windows-server.md |
| Entra ID "PIM and Conditional Access" | "Privileged role holders and Conditional Access gaps" | microsoft-entra-id.md |
| Sentinel "Alerts on posture and role changes" (the group is connector health) | "Data connector health and servers not logging" | microsoft-sentinel.md |
| Cortex Cloud "Onboard AWS and Azure at organisation scope" | "Onboarded cloud accounts and asset owners" | paloalto-cortex-cloud.md |
| "Rapid exposure response" | "Rapid Exposure Assessment" (page title) | — |
| ISM sources (generic) | `/ism/2026-12/…` | — |

Checked and correct:
- Secure score is recalculated every 8 hours. Over 200 AWS and GCP recommendations count from 30 June 2026.
- Control weights: MFA 10, management ports 8, system updates 6, vulnerabilities 6.
- `SecurityResources | where type == 'microsoft.security/securescores'`.
- The Cloud secure score uses internet exposure and criticality, path `Exposure Management > Secure score > Cloud initiative`.
- Defender CSPM includes EASM with no separate licence.
- Azure Policy runs a 24-hour cycle; a subscription is evaluated in about 30 minutes; the trigger-scan commands are right.
- Resource Graph is free and keeps 14 days of change history.
- Arc states: Disconnected after 15–30 minutes; Expired after 45 days.
- PIM alert names and High severity.
- Foundational CSPM covers Arc resources.
- Cortex Cloud Posture Management lists CSPM, CIEM, DSPM and Cloud ASM.
- E8 12 months and 45 days.

## discover-m365-review.md

| Before | After | Evidence |
|---|---|---|
| "Site permissions across your organisation" (Microsoft's report name) | "…organization" (UI label kept verbatim, as STYLE.md requires) | https://learn.microsoft.com/en-us/sharepoint/data-access-governance-reports |
| Exchange Online "SMTP AUTH, POP, IMAP and external forwarding" (no forwarding in the group) | "Domains, connectors, and SMTP AUTH, POP and IMAP use" | microsoft-exchange-online.md `## Discover` |
| SharePoint Online "External sharing and link defaults" (those are in Harden) | "Site inventory with owners, sharing settings and labels" | microsoft-sharepoint-online.md |
| Teams "External access and guest reviews" | "Devices, apps in use and federation settings" | microsoft-teams.md |
| Entra ID "Block legacy authentication" (in Harden, not Discover) | "App permissions, privileged roles and Conditional Access gaps" | microsoft-entra-id.md |
| Defender for Office "Configuration analyzer and ScubaGear reruns" | "Accepted domains, connectors and mail flow routes" | microsoft-defender-office.md |
| Exchange Server "Health Checker after every update" | "Server builds and internet-facing endpoints" | microsoft-exchange-server.md |
| SharePoint Server "Supported versions and updates" | "Farm patch levels and published web applications" | microsoft-sharepoint-server.md |
| "Copilot access review" | "Copilot data access review" (page title) | — |
| ISM source (generic) | `/ism/2026-12/…` | — |

Checked and correct:
- ScubaGear commands, `Invoke-SCuBADiff` and the product list (README; a "Super Intelligence" baseline is in development and isn't mentioned).
- BOD 25-01: tenant inventory annually; reporting continuous or quarterly.
- Secure Score: syncs daily; Entra weekly and Teams monthly; roles; Exposure Management (read).
- Auto forwarded messages report: 90 days, three forwarding types, CSV.
- Mail flow insights: "New domains being forwarded email" and "New users forwarding email".
- DAG: E5 gets activity reports only, up to 10,000 sites.
- Sign-in logs `Client App` path.
- Enterprise apps permissions path.
- Health Checker `-Server` list and `-VulnerabilityReport` (JSON).

## prioritise-rapid-exposure.md

| Before | After | Evidence |
|---|---|---|
| "Scan … daily. ISM-1698, ISM-1701." (rescinded) | "The ISM adds high-risk applications (ISM-2202)." The E8 tag is kept. | ISM changes PDF; security assurance (2026-12) |
| "Patch internet-facing systems within 48 hours … ISM-1876, ISM-1877." (rescinded) | E8 citation kept, plus "The ISM sets shorter timeframes: [Essential Eight timeframes](framework.html#e8)." | Same |
| Triage: "The 48-hour patch clock … starts at patch release." | Adds: ISM clocks start when you become aware, or could reasonably have become aware (ISM-2178, ISM-2179); the E8 48-hour clock starts at patch release | System management (2026-12) |
| Rank: no ISM basis | Adds "ISM-2173; never on severity scores alone (ISM-2174)" | Same |
| IOC check: no ISM basis | Adds "the ISM expects it whenever exploitation against you is detected or suspected (ISM-2184)" | Same |
| "Vendor mitigations count toward the timeframe." | "…toward the Essential Eight timeframe." (The ISM separates temporary mitigation from permanent remediation.) | E8 wording "patches, updates or other vendor mitigations" |
| RA VPN link `#harden` "MFA on every VPN connection" | `#prioritise` "Match exploited VPN flaws to headend releases". This is a better fit for the page, and STYLE.md says to link at the pillar anchor. | cisco-remote-access-vpn.md `## Prioritise` |
| Exchange Server "triage exploited flaws in internet-facing Exchange" | "Same-day triage of Exchange updates and KEV entries" | microsoft-exchange-server.md `## Prioritise` |
| Link descriptions lowercase | Capitalised, matching every other capability page | — |
| ISM sources (2026-09) | 2026-12 | — |

Checked and correct:
- KEV: email subscription, CSV and JSON, ransomware field.
- SSVC: five decision points; Act "as soon as possible", Attend "sooner than standard update timelines", Track "within standard update timelines" (https://www.cisa.gov/stakeholder-specific-vulnerability-categorization-ssvc).
- FIRST: "Do not multiply an EPSS score by an ordinal (such as CVSS)"; a recent KEV entry is high priority regardless of EPSS (https://www.first.org/epss/using-epss).
- BOD 23-02 device list and "policy enforcement point separate from the interface itself".
- ASD edge guidance: management not directly internet accessible; phishing-resistant MFA; CHIPs for enrolled entities.
- ASD alert (exploited within 48 hours of patches).
- ISM-0912, ISM-1493, ISM-1643, ISM-1753.
- E8 phishing-resistant MFA for online services at ML2.

## prioritise-vuln-scanning.md

| Before | After | Evidence |
|---|---|---|
| "Run automated asset discovery at least fortnightly. … ISM-1807." (ISM-1807 now says daily) | "…at least fortnightly; daily to meet the ISM. … (ISM-1807)" | ISM changes PDF |
| Daily scan "ISM-1698, ISM-1701" | "The ISM adds high-risk applications (ISM-2202)." | Security assurance (2026-12) |
| Weekly scan "ISM-1699" | E8 citation only | Same |
| Fortnightly scan "(ISM-1700) … (ISM-1702) … (ISM-1703, ISM-1900)" | E8 levels kept (OS from ML1; other apps from ML2; drivers and firmware ML3) + "The ISM sets weekly for all these assets (ISM-2203)." | Same, and the E8 maturity model |
| "Ideally updated within 24 hours of each scan (ISM-1808)" (the 24 hours isn't in ISM-1808) | "ISM-1808; ASD's assessment guide: ideally updated within 24 hours of each scan." | https://www.cyber.gov.au/publication/essential-eight-assessment-process-guide |
| Pen test "ISM-2118 (September 2026)" | "ISM-2118, ISM-2209 (December 2026)" | Security assurance (2026-12) |
| "Scan from inside and outside the network." | Adds ISM-2201 | Same |
| Continuous monitoring plan (ISM-1163) | Adds vulnerability management procedures (ISM-2172) | System management (2026-12) |
| MDE path "**Settings** > **Device discovery** > …" | "**System** > **Settings** > **Device discovery** > **Authenticated scans**" | https://learn.microsoft.com/en-us/defender-endpoint/device-discovery |
| Prove: E8 timeframes only | Adds "shorter under the ISM ([timeframes](framework.html#e8))" | — |
| MDE link `#patch` "vulnerability management on workstations and servers" (the Patch group is mostly onboarding and AV) | `#prioritise` "Exploited weaknesses first, then internet-facing devices" | microsoft-defender-endpoint.md `## Prioritise` |
| Azure link `#validate` "Defender for Cloud findings to scope pen tests" (the Validate group is logging, alerts and patch compliance) | `#prioritise` "Defender for Cloud recommendations by risk level" | microsoft-azure.md `## Prioritise` |
| Entra link `#validate` "SCuBA baseline gaps to include in testing" ("include in testing" isn't there) | `#prioritise` "Entra recommendations and identity attack paths" | microsoft-entra-id.md `## Prioritise` |
| Sources | ISM links → 2026-12; system management added (for ISM-1807, ISM-2172) | — |

Checked and correct:
- MDE authenticated scans: every four hours by default; Windows authenticated scan deprecated from 18 December 2025.
- EPSS gives the probability of exploitation in the next 30 days and is published daily.
- CVSS-BTE.
- Microsoft Rules of Engagement: own tenant only, no DoS, report to MSRC, no pre-notification requirement.
- ISM-1163, ISM-1564, ISM-1563.
- Independent testers (ISM security assessments context).

## prioritise-e8-gap.md

| Before | After | Evidence |
|---|---|---|
| Independent assessor, no source | Adds "(ISM)". The December 2026 security assurance context says assessors "should be independent of the systems being assessed". | https://www.cyber.gov.au/ism/2026-12/guidelines-for-security-assurance |
| Intune "deploy Essential Eight settings to managed devices" (vague) | "Admin roles, privilege management, compliance and security baselines" | microsoft-intune.md `## Harden` |
| Lowercase descriptions | Capitalised | — |
| ISM sources (2026-09) | 2026-12 | — |

Checked and correct against the assessment process guide:
- Four stages.
- Scope and exclusions justified.
- Not starting ML2 before ML1 is shown.
- Test plan and template dates (ML1 August 2024; ML2 and ML3 November 2023; template November 2023).
- E8MVT; scripts and tools are better than interviews.
- The seven outcomes; one Ineffective control means the level isn't met.
- Risk acceptance can't replace a whole strategy.
- Exception documentation, and exceptions not approved beyond one year.
- The four evidence-quality levels.
- Target level based on desirability and confidentiality, integrity and availability (E8 maturity model).
- ISM-1564, ISM-1587, ISM-1563.

## prioritise-copilot-access.md

| Before | After | Evidence |
|---|---|---|
| Lowercase descriptions | Capitalised | — |
| Teams "guest and external access to team content" | "Guest and external access settings" | microsoft-teams.md `## Harden` |
| M365 review "tenant-wide sharing and collaboration settings" (that page reviews; it doesn't set) | "Tenant-wide oversharing, forwarding and legacy sign-ins" | discover-m365-review.md |

Checked and correct:
- **Licence naming:** Learn now uses "Microsoft Copilot". "What you need to use Microsoft Copilot" says "Microsoft Copilot is available with Microsoft 365 E7 or as an add-on", and "Microsoft 365 Copilot" is still used for the standalone purchase. The SAM prerequisites say one assigned "Microsoft Copilot license" unlocks SAM's Copilot features, and restricted site creation needs the SAM Plan 1 add-on. The page's wording matches.
- **Restricted SharePoint Search:** "is retiring. Starting July 31, 2026, new enablement is blocked" (https://learn.microsoft.com/en-us/sharepoint/restricted-sharepoint-search). Correct.
- **SAM and DSPM naming:** "SharePoint Advanced Management", the "SharePoint Advanced Management Administrator" role (metadata across content, removing permissions at scale), "DSPM" with "DSPM for AI (classic)" and "DSPM (classic)" as older versions. The path `DSPM > Discover > Data risk assessments` is right. Default assessment runs weekly on the top 100 sites; 4-day first run.
- **DAG reports:**
  - Snapshot reports quarterly and activity reports monthly (Microsoft's recommendation); 28 days.
  - Without SAM: enable data collection, which pauses after 3 months with no report.
  - "Display concealed user, group, and site names in all reports" workaround.
- **Site access reviews:** 100 from the web view, more with PowerShell, 1,000 a month from the site permissions report; "My review requests".
- **EEEU/Everyone item report:** fix by script.
- **RCD:** `RestrictContentOrgWideSearch`; temporary; not OneDrive; can take over a week for sites over 500,000 items; "Phased Microsoft Copilot rollouts" use case; `Start-SPORestrictedContentDiscoverabilityReport`; audit events.
- **RAC:** `EnableRestrictedAccessControl`; up to 10 groups; Copilot and search honour it.
- **Copilot DLP:** location "Microsoft Copilot, Copilot Chat, and Copilot Cowork"; labels condition needs E5; custom policy; simulation; up to four hours.
- **Labels:** Copilot honours the usage rights of label encryption.

## For a human to check

1. **How to present the two regimes.** The ISM (December 2026) and the E8 maturity model (November 2023) now disagree on discovery (daily or fortnightly), scanning (weekly or fortnightly) and remediation timeframes. I kept the E8 as the primary clock (the site's framing), with ISM pointers. Decide whether the patch-pillar pages and any product pages that say "patch within 48 hours / 2 weeks / 1 month" also need an ISM note. I didn't edit those files.
2. **Will ASD update the Essential Eight to match the ISM?** Nothing on cyber.gov.au says so today. Re-check before the next release.
3. **"High-risk applications"** is a new ISM term. Read the December 2026 terminology page before the site explains it to customers.
4. **framework.md source link** for the E8 maturity model still uses the generic `/business-government/...` URL, which redirects correctly. The ISM link now points to `/ism/2026-12`.
5. **The Purview product page (not edited)** still says `Solutions > DSPM for AI (classic)` for data risk assessments. Learn now puts them under `DSPM > Discover > Data risk assessments`. Its "Australia - ASD Essential 8 Maturity Level 2" Compliance Manager template claim was not verified here.
6. **BOD 23-01, 23-02 and 25-01** show no "Revoked" label, but CISA's pages don't state their current status. BOD 26-04 is listed as related. They're cited only as US federal reference points.
7. **The "Sign-ins using legacy authentication" workbook** (discover-m365-review) isn't named on the block-legacy-authentication page that was fetched. It's a long-standing Entra workbook, but confirm the name in the portal.
8. **The CISA SSVC page** names the first decision point "Exploitation status" in some places. The page uses "Exploitation", the SSVC term.
9. **The other pillars' pages** weren't in scope. A grep of all of `guide/content` found no remaining citations of rescinded ISM-1690 to 1703, 1876, 1877 or 1900, but those pages may still state the old fortnightly ISM discovery figure in words.
