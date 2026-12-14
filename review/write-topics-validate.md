# Write log: Validate capability pages (2026-12-15)

Files: `guide/content/topics/validate-backup-dr.md`, `validate-exposure-tenable.md`, `validate-vmaas.md`, `validate-mdr.md`. build.py not run.

Sources fetched live: the E8 Maturity Model (cyber.gov.au, last reviewed 27 Nov 2023), ISM December 2026 (system management, security assurance, cyber security incidents, networking, procurement and outsourcing, cyber security roles), ASD IR planning practitioner guidance (reviewed 12 Dec 2024), ASD event logging best practices, ASD priority logs for SIEM ingestion, the cyber.gov.au report and ransomware-payment pages, CISA #StopRansomware Guide, Microsoft 365 Backup overview and setup (updated 10 Dec 2026), Tenable docs, securityhq.com and backupassure.io.
Note: WebFetch gets a 403 from cyber.gov.au. curl with a browser user agent works.

## validate-backup-dr.md: 20 controls
- No source sets a backup frequency, restore-test frequency or DR-test frequency (E8 and ISM both silent), so these say "set and record a target".
- ISM-2151 (immutability) and ISM-2152 (segregated backup infrastructure, separate authentication) are new in Sep-26. They are ISM controls, not E8 requirements. The page labels them by ISM ID.
- Backup Assure: the only claims used are from backupassure.io (the Cisco platforms list, validation and alerts). No IOS XE, encryption or Microsoft 365 claims. The homepage also lists Aruba, Fortinet and Juniper (Pro edition); left out to keep to the STYLE rule.
- Microsoft Entra Backup and Recovery Standard: "included with Entra ID P1 or P2, retains up to seven days". This comes from a note on the Microsoft 365 Backup overview, not from the Entra docs page itself.
- Network device config backup cadence: I found no source for "after every change", so the page uses ISM-2161 (verify against a known-good baseline at least monthly, after patching, on anomaly) instead.

## validate-exposure-tenable.md: 19 controls
- Tenable product names follow current docs: "Tenable One Vulnerability Management", "Tenable One Attack Surface Management", "Tenable Exposure Management" (Exposure View), "Tenable Agent". The E8 cyber exposure study still says "Tenable Vulnerability Management", so naming is in flux.
- Exposure View licensing ("Ratio-Based Tenable One or Tenable One Advanced") comes from a summarised fetch; check it.
- The ASM discovery basis ("DNS records, IP addresses, and ASN") is from the Get Started page. The cloud-account sources appeared only in search snippets, so I left them out.
- "Remediation scan checks only the plugins tied to the vulnerability" is from the Exposure Management remediation lifecycle page.
- ISM December 2026 is stricter than the E8. It requires weekly scanning of all other assets (ISM-2203), daily attack-path analysis (ISM-2205), and pen tests and vulnerability assessments at least every six months (ISM-2118, ISM-2209). **framework.md says "penetration test at least annually"**, so the two disagree; consider updating.
- **framework.md E8 table discrepancy:** it says workstation, other server and network device OS are scanned "Weekly" at ML2. The E8 page says **fortnightly** at ML2 and ML3. I used fortnightly and did not edit framework.md.
- Capability links not yet on disk when written: `discover-attack-surface`, `prioritise-rapid-exposure`, `prioritise-vuln-scanning`, `harden-baselines`. I guessed the link text ("Vulnerability scanning", "Rapid exposure checks", etc.); align it with the real titles.

## validate-vmaas.md: 20 controls
- SLAs follow the E8 ML2 timeframes (with ML3 notes). It adds the ISM December 2026 vulnerability response timeframes (ISM-2183 to ISM-2190): 1 hour/24 hours when exploited against you; 4 h/24 h and 24 h/48 h for a working exploit; 4 h/48 h, 7 days, 7 days and 2 weeks with no exploit. These are much shorter than the E8 and are new this month. Verify that the E8 maturity model hasn't been updated to match before publishing.
- Exception expiry: the ASD E8 text asks to document, approve and regularly review exceptions, but sets no maximum term. The page says "set and record a maximum term".
- Board reporting cadence: no source sets one, so the page says "set and record a cadence".
- "Review the programme after each missed SLA on an exploited flaw" is a trigger I designed. The cited source (ISM-1617) only says "regularly".
- Capability links not yet on disk: `prioritise-rapid-exposure`, `prioritise-e8-gap`, `patch-automation`, `discover-end-of-life`. The link text is my guess.

## validate-mdr.md: 20 controls
- The E8 sets no log retention period. ISM-1988 (Dec-24) sets 12 months searchable. I found no 7-year retention control in the December 2026 pages I fetched.
- SecurityHQ claims are only from securityhq.com: "24/7/365", "6 global SOCs" (MDR and Microsoft pages), containment via Logic Apps (Microsoft page), tuning of detections, configurations and playbooks (MDR page), tabletop exercises (DFIR page), and purple team assessment (services list). The site gives no SLA or response-time figures, and the homepage statistics render as "0", so none are used. "500+ analysts" is on the Microsoft page but I didn't use it.
- Ransomware payment reporting (72 hours; turnover of $3 million or more, or a critical infrastructure responsible entity) is from the cyber.gov.au form page. Neither the Act text nor the Home Affairs factsheet was fetched.
- The E8 tags for IR-plan and reporting controls use a loose form ("E8: incident response", "E8: incident reporting, ML2"), because the E8 repeats these controls under several strategies from ML2.
- Pre-approved containment: ASD guidance covers decision authorities and containment types but lists no specific pre-approved actions, so the page names none.
