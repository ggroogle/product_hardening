# Write log: Harden capability pages (4 Harden)

Date: 2026-12-15. Files written in `guide/content/topics/`. build.py not run (as instructed).
Every internal link was checked against the product and topic files: product titles match their front matter exactly, and `#harden` exists on every product page. Every external URL was checked: all return 200, except cisco.com and cisa.gov, which return 403 to curl. Those pages were read with WebFetch instead.

## harden-legacy-server.md: Isolate or retire Server 2012

Controls: 20 (Own 2, Cadence 4, Do 11, Prove 3).

Claims I'm unsure of, or that need a reviewer's eye:
- **ESU end date.** The lifecycle pages list ESU Year 3 as ending "10/14/2026 6:59:59 AM" PT. The ESU FAQ table says "October 13, 2026". The page says 13 Oct 2026 (US Pacific), which matches `current-threats-microsoft.md`.
- **Free ESUs in Azure.** The page says "Moving to Azure no longer buys time". The FAQ says free ESUs in Azure ran "for three years after the End of Support dates" (Oct 2023 + 3 years). It doesn't explicitly say there is no fourth year for 2012 in Azure. The footnote offering one more year applies only to 2008/2008 R2.
- **Defender for Endpoint after end of support.** Defender for Endpoint lists "Windows Server 2012 R2 and later"; 2012 is not listed. The page also says "product updates continue after OS support ends", which is a general statement on the requirements page. Microsoft doesn't say how long 2012 R2 stays supported.
- **"Block outbound except a proxy to the Defender for Endpoint service".** This is my design inference. Defender for Endpoint needs internet access, either direct or through a proxy (minimum requirements page). ISM-2068 limits internet access to what's needed.
- **Response times for a new exploited flaw.** ISM-2191/2192 (4 h from the internet, 24 h otherwise) are about "credible attack paths" to critical or high-value servers. Applying them to "a new exploited Windows flaw on an unpatchable server" is my interpretation.
- **Fortnightly rescan.** This comes from the E8 ML1 rule on automated asset discovery. Side finding, outside my scope: the live E8 page lists vulnerability scanning of workstation and non-internet-facing server operating systems as "at least fortnightly", but `framework.md` (E8 table) says "Weekly". Worth checking.
- **AppLocker.** Supported and enforceable on 2012 R2, not listed for 2012 (Requirements to use AppLocker).
- **CIS baseline assessment.** It needs Defender Vulnerability Management Standalone or the add-on, and fails on 2012 R2 when DFSS is enabled (DVM page).

## harden-segmentation.md: Network segmentation and firewall rules

Controls: 20 (Own 2, Cadence 4, Do 11, Prove 3).

Claims I'm unsure of:
- **Quarterly recertification has no external source.** ASD prefers continuous validation over periodic manual review, and it triggers reviews on change events. ISM-1037 requires six-monthly gateway testing. I wrote "set and record a target" and linked the framework's own quarterly Harden drift review (`framework.html#rhythm`). That framework figure is itself unsourced.
- **ISM-1784.** It requires the incident response plan to be exercised annually. I used it for the "exercise a containment playbook" cadence, and the ASD anti-patterns annex maps it to the same anti-pattern.
- **Cisco hit counts.** The source is the cloud-delivered FMC doc (`Analyze > Manage Rule Hit Counts`, "Never Hit Rules", `show rule hits`, persists through reboots and upgrades). On-prem FMC 10.0 may label the menu differently: older docs say "Analyze Hit Counts". I couldn't find an on-prem 10.0 page.
- **PAN-OS Policy Optimizer.** The menu path rendered badly in TechDocs, so I left it generic. Hit counts persist through reboots and upgrades and are not synchronised across HA peers (PAN-OS 11.1 "View Policy Rule Usage").
- **TrustSec menu path and default-deny steps.** These come from a Cisco SDA/DNA Center support article (`Work Centres > TrustSec > TrustSec Policy > Matrix > Default`). I couldn't reach the ISE 3.4 admin guide chapter (404).
- **Left out because unverified:** SGT conditions in Secure Firewall access rules, and the Cisco Secure Firewall default-action wording.

## harden-baselines.md: Microsoft, Cisco and Palo Alto hardening baselines

Controls: 20 (Own 2, Cadence 5, Do 10, Prove 3). Product checklists: all 47 product pages, with `#harden`, grouped Cisco (17), Microsoft (23), Palo Alto Networks (7) under `###` subheadings and ordered by each page's `order`.

Claims I'm unsure of:
- **Palo Alto Best Practice Assessment.** The official doc ("How best practices are built in to Strata Cloud Manager") describes inline BPA, Best Practice Scores and a Best Practices dashboard (daily, mapped to CIS CSC). Community posts (not official) say the legacy on-demand BPA dashboard was deprecated on 30 Apr 2026 in favour of the Posture API and Zero Trust Posture Center. I didn't mention on-demand BPA. The licences listed are the ones on the page ("e.g.").
- **Defender for Cloud.** The "Australian Government ISM Protected" standard is listed for Azure. I didn't verify which plan is needed to add it, so the page doesn't say.
- **Intune.** "Latest 26H2" is per the overview updated 17 Nov 2026. The CIS audit baseline is in preview and needs Intune Advanced Analytics.
- **CIS Benchmarks.** I couldn't confirm the free-download terms or Level 1/Level 2 on the page I read, so both were left out. Coverage of Windows Server 2003 to 2025, M365, Azure, Intune, IOS XE, ASA, FTD and PAN-OS is confirmed.
- **Catalyst Center.** The startup vs running check triggers "within 2 minutes" of an out-of-band change; scheduled checks run daily (3.2.x user guide).
- **Product checklist descriptions** are summaries of each product page's Harden controls, not new claims.

## harden-identity.md: Identity: MFA and admin access review

Controls: 19 (Own 2, Cadence 5, Do 8, Prove 4).

Claims I'm unsure of:
- **Quarterly access reviews have no external source.** E8 ML2 sets 12-month revalidation and a 45-day inactivity limit. Microsoft offers quarterly as a recurrence option. I wrote "set and record a target". Sourced cadences used instead: break-glass tests every 90 days (Microsoft), DCSync review every six months (ISM-1934), and a re-test of emergency access when infrastructure changes (ISM-1610, cited through the ASD anti-patterns annex).
- **Duo with ISE is not phishing-resistant.** ISE native Duo MFA supports only Duo Push and phone call (Cisco and Duo docs). ASD calls SMS and voice-call MFA "weaker" but doesn't explicitly class push. E8 ML2 requires phishing-resistant MFA for users of systems, so network device admin through ISE and Duo may not meet ML2. The page states the facts and leaves the conclusion to the reader. Worth an explicit line once a source confirms it.
- **ISE native Duo licences.** "ISE Advantage or Premier; Duo Essentials, Advantage or Premier" comes from duo.com/docs/ciscoise-api. The Cisco config doc doesn't mention licensing.
- **"Moves and departures leave old access behind".** Paraphrased from the access reviews overview.
- **Overlap with the Entra ID product page** (phishing-resistant admin MFA, PIM, emergency access). Kept to one cross-platform line each, linking to `microsoft-entra-id.html#harden`.

## General

- **ISM links.** They use `https://www.cyber.gov.au/ism/latest/guidelines-for-…` (resolves; ISM September 2026). Sibling capability pages use the `/business-government/asds-cyber-security-frameworks/ism/…` form. Worth standardising.
- **Essential Eight page.** It still shows "Essential Eight maturity model (November 2023)".
