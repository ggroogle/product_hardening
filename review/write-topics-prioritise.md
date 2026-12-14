# Write log: Prioritise capability pages (2026-12-15)

Files: `guide/content/topics/prioritise-rapid-exposure.md`, `prioritise-vuln-scanning.md`, `prioritise-e8-gap.md`, `prioritise-copilot-access.md`. build.py not run, as instructed.

Primary sources fetched live on 2026-12-15: ASD Essential Eight maturity model (November 2023 release; the page redirects to /publication/essential-eight-maturity-model), the Essential Eight assessment process guide (last reviewed 2 October 2024), ISM September 2026 (system management, security assurance, cyber security documentation, cyber security roles), ASD edge-device practitioner guidance (4 February 2025), ASD critical alert "Vulnerabilities are moving quickly, so patch, protect, prevent" (17 November 2026), CISA KEV, SSVC and BOD 23-02, FIRST EPSS, Using EPSS and the CVSS v4.0 spec, and the Microsoft Learn pages cited on each page.

## Issues for the editor (outside my files)

- **The pen test cadence in framework.md is out of date.** ISM-2118 (revised Sep-26) now says vulnerability assessments and penetration tests happen "prior to their deployment, including prior to the deployment of significant changes, and at least every six months thereafter". framework.md's rhythm table, and probably the validate pages, still say "at least annually". My page uses six months.
- **The scan frequency for workstation OS in framework.md is wrong.** The E8 table says "Weekly" for operating systems of workstations, other servers and network devices. The E8 maturity model and ISM-1702 say **fortnightly** at ML1, ML2 and ML3. "Other applications" is fortnightly from ML2 only (ISM-1700).
- **Product pages have no `#prioritise` anchors yet.** Their only groups are Patch, Harden and Validate. Rapid exposure links to `cisco-firewall.html#prioritise`, `paloalto-globalprotect.html#prioritise` and `microsoft-exchange-server.html#prioritise`, so these will give missing-anchor warnings until those sections exist. All other links use the existing `#harden`, `#validate` or `#patch` anchors. Capability links: `prioritise-*` and `discover-m365-review.html` (title "Exchange, SharePoint and M365 review", which exists).
- **Microsoft has renamed the licence.** Learn now says "Microsoft Copilot" (licence page "What you need to use Microsoft Copilot"; the SAM prerequisites say "Microsoft Copilot license"), while the DLP and DSPM pages still say "Microsoft 365 Copilot". I kept "Microsoft 365 Copilot" in the scope line, as briefed, and "Microsoft Copilot licence" where licensing is meant.

## prioritise-rapid-exposure.md: 20 controls (Own 3, Cadence 4, Do 9, Prove 4)

Unsure or inferred:
- **"Triage the day it is published."** No source sets a same-day triage time. It's the site's own framework step, justified by the E8 48-hour clock, which starts at patch release. The ASD alert also notes exploitation "within 48 hours of patches". The wording states the 48-hour fact, not a sourced same-day rule.
- **Owner and deputy, and the affected/not affected/unknown marking.** These are process advice with no source number.
- **"Rank by exploitation, exposure and business impact."** This is mapped to SSVC decision points. I deliberately didn't write "exploitability × exposure × impact" as a product, because FIRST says "Do not multiply an EPSS score by an ordinal (such as CVSS)".
- **Management interfaces.** The device list comes from CISA BOD 23-02, a US federal directive used here as guidance. ASD edge guidance supports "not directly internet accessible".
- **"ASD CHIPs reports if you are enrolled."** The edge guidance names ASD's Cyber Hygiene Improvement Program (CHIPs) for enrolled entities. I didn't check who can enrol.
- **Phishing-resistant MFA.** For edge devices the source is the ASD edge guidance. The E8 requirement for phishing-resistant MFA on online services starts at ML2 (checked).

## prioritise-vuln-scanning.md: 20 controls (Own 3, Cadence 6, Do 7, Prove 4)

Unsure or inferred:
- **Six-monthly pen test** (ISM-2118, Sep-26): verified, but it conflicts with framework.md (see above).
- **"Include internet-facing services, cloud tenants and identity systems" in pen test scope.** This is a scoping recommendation from the brief. ISM-2118 applies to "systems" without listing cloud or identity. The ISM defines a pen test as goal-based ("compromising critical systems or data").
- **Defender for Endpoint authenticated network scans.** The Learn page doesn't state a licence tier, so I gave none. The four-hour default and the deprecation of Windows authenticated scan from 18 December 2025 are both on the page.
- **Microsoft Security Testing Rules of Engagement.** This was fetched as a summary. The page doesn't say whether customers must notify Microsoft first, so I left notification out.
- **"Scanner database updated within 24 hours"** comes from the ASD assessment guide ("Ideally ... within 24 hours of the vulnerability scan taking place").
- **EPSS** daily updates and the 30-day probability are from first.org/epss. "A recent KEV entry is high priority whatever its EPSS" is from Using EPSS.

## prioritise-e8-gap.md: 19 controls (Own 3, Cadence 4, Do 8, Prove 4)

Unsure or inferred:
- **Re-assessment cadence.** ASD sets none for the Essential Eight. I used ISM-1587 (report security status to the authorising officer at least annually) plus "set and record a re-assessment date after each major change".
- **Exceptions "at least once a year".** The guide says exceptions "should not be approved beyond one year". I put the same rule on re-approval.
- **Gap due dates** are "set and record a target", as no source sets them.
- **Example test plan dates** (ML1 August 2024; ML2 and ML3 November 2023; report template November 2023) are from the assessment guide's download list.
- **"Executive who accepts residual risk".** The guide says "appropriate authority". "Executive" is my wording.

## prioritise-copilot-access.md: 19 controls (Own 3, Cadence 4, Do 8, Prove 4)

All feature names were checked on Learn on 2026-12-15:
- Data access governance reports (snapshot: Site permissions across your organization; activity: Sharing links, Shared with 'Everyone except external users'; plus the "sites and files shared via special SharePoint groups" report).
- Site access reviews: 100 from the web view, 1,000 a month from the site permissions report, "My review requests".
- Restricted Content Discovery: `RestrictContentOrgWideSearch`, temporary, not OneDrive, more than a week for sites over 500,000 items.
- Restricted access control: up to 10 groups.
- Restricted SharePoint Search is retiring; new enablement blocked from 31 July 2026.
- DSPM: the current version is "DSPM", and "DSPM for AI (classic)" has been replaced. Data risk assessments run weekly on the top 100 sites, with a 4-day first delay.
- The Copilot DLP location is "Microsoft Copilot, Copilot Chat, and Copilot Cowork". The labels condition needs E5, there's a custom template only, and changes take up to four hours.

Unsure or inferred:
- **Microsoft's report cadence.** "Snapshot reports quarterly, activity reports monthly" is Microsoft's recommendation on the DAG reports page, not a requirement.
- **"Review before each new group of users"** is process advice. Microsoft's support is that RCD lists "phased Microsoft Copilot rollouts" as a use case.
- **The DSPM licence** isn't stated on the pages fetched, so I gave none.
- **The SharePoint Online product page** already has DAG reports, site access reviews, RCD and RAC as one-line controls. This page goes further on process, cadence and specifics, and links to it rather than repeating its sharing defaults.
