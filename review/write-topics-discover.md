# Write log: Discover capability pages (2026-12-15)

Four pages in `guide/content/topics/`. build.py was not run (other agents are working in parallel). All sources were fetched live on 2026-12-15. cyber.gov.au pages were fetched with curl. CISA and Cisco pages load in WebFetch but return 403 to plain curl, which is bot blocking, not a dead link.

## Cross-page note: `#discover` anchors

No product page has a `## Discover` group yet (`grep -l "^## Discover" content/products/*.md` returns nothing). Linking to `#discover` now would produce "missing anchor" warnings, and the link text would describe content that doesn't exist. So each Product checklists link points at the existing group that holds the relevant control, usually `#patch` or `#harden`. If Discover groups are added to product pages later, re-point these links:
- attack-surface: defender-endpoint#patch, catalyst-center#patch, cisco-firewall#harden, paloalto-ngfw#harden, cortex-cloud#harden
- azure-posture: microsoft-azure#patch, windows-server#patch, entra-id#harden, sentinel#validate, cortex-cloud#harden
- m365-review: exchange-online#harden, sharepoint-online#harden, teams#harden, entra-id#harden, defender-office#patch, exchange-server#patch, sharepoint-server#patch
- end-of-life: product `#patch` groups, where the lifecycle controls live

The Cisco and Microsoft end-of-life tables are `###` headings with no explicit ids, and the Microsoft page repeats the same heading four times. Links therefore go to the section anchors (`current-threats-cisco.html#networking`, `current-threats-microsoft.html#cybersecurity|#hybrid-cloud|#collaboration|#end-user-computing`). Palo Alto has an explicit `#cybersecurity-eol`. Adding ids such as `{#networking-eol}` to the threats pages would allow precise links.

## discover-attack-surface.md: 20 controls

Own 3 · Cadence 5 · Do 9 · Prove 3.
- Cadences come from the E8 (asset discovery at least fortnightly, ML1–3), the ASD assessment process guide (investigate unknown assets immediately) and CISA BOD 23-01 (7 days, US federal). "At least weekly" for the external scan is the framework page's rhythm, supported here only by BOD 23-01. Register verification ("regularly verified", ISM) has no number, so the page says "set and record a target".
- ISM control numbers (ISM-1071, 1966, 0336, 1493, 1643, 1736, 1637, 1633) are from the September 2026 ISM.
- **Unsure:** Cortex Xpanse "indexes all IPv4 addresses multiple times a day" comes from Palo Alto's marketing page, not TechDocs. Xpanse still appears there as a standalone product; I couldn't confirm whether it is being folded into Cortex Exposure Management.
- **Unsure:** the Defender EASM overview has no retirement notice, and Defender CSPM now includes EASM data. Check whether Microsoft plans to fold standalone Defender EASM into Security Exposure Management.
- The `internet facing` tag works on Windows only. That fact comes from the investigate-machines page (the old internet-facing-devices URL redirects there).

## discover-end-of-life.md: 20 controls

Own 3 · Cadence 5 · Do 9 · Prove 3.
- E8 wording was checked against the maturity model: online services and core apps must be removed from ML1, OSs replaced from ML1, other applications removed at ML3. ISM-1905, 1704, 0304, 1501, 1753, 1981, 1982 and 1809 (compensating controls) were checked.
- No source sets a review cadence. ASD says "realistic and regular cadence", so the page says "set and record a target".
- Cisco's "end of sale typically announced six months ahead" comes from the Cisco EoL policy. Catalyst Center EoX is from the 2.3.7 user guide: `Provision > Inventory`, Consent to Connect, APs not scanned. **Unsure:** the menu path may differ in 3.x releases.
- No dates are repeated. ESU and lifecycle dates are left to the threats pages.
- **Unsure:** the licence for Defender Vulnerability Management end-of-support filtering isn't stated on the software inventory page, so no licence is given.

## discover-azure-posture.md: 18 controls

Own 3 · Cadence 4 · Do 8 · Prove 3.
- Secure score controls are recalculated every 8 hours. Azure Policy runs a 24-hour cycle, and a subscription create or move is evaluated in about 30 minutes. The Arc states are Disconnected after 15–30 minutes and Expired after 45 days. PIM alert names are verbatim. Defender CSPM includes EASM with no separate licence.
- No source sets a posture review interval, so the page says "set and record a target".
- "From 30 June 2026, over 200 more AWS and GCP recommendations count towards secure score" is from the secure score page.
- **Unsure:** the PIM licence (Entra ID P2 or Entra ID Governance) is taken from the existing Azure product page. The alerts page doesn't state it.
- **Unsure:** the Cortex Cloud capability list (CSPM, CIEM, DSPM, Cloud ASM) is from the license-plans page. That page doesn't name the supported clouds, so the control says "every account onboarded to Cortex Cloud".
- I removed a "work the secure score" control that duplicated the Azure product page and replaced it with a Resource Graph reporting query.

## discover-m365-review.md: 18 controls

Own 2 · Cadence 4 · Do 8 · Prove 4.
- ScubaGear commands come from the GitHub README: `Install-Module -Name ScubaGear`, `Install-ScubaDependencies`, `Invoke-SCuBA -ProductNames *` and `Invoke-SCuBADiff`. Products covered: Entra ID, Security Suite, EXO, Power BI, Power Platform, SharePoint, Teams. **Unsure:** `Initialize-SCuBA` isn't on the README, so I didn't use it. No release version is cited.
- BOD 25-01 applies to US federal agencies only. It requires a tenant inventory updated annually, and results reported continuously or quarterly. The page cites it as a reference point and tells readers to set their own target.
- The SharePoint DAG rhythm (snapshot quarterly, activity monthly) is Microsoft's own recommendation on the DAG page. E5 without SharePoint Advanced Management gets activity reports only, up to 10,000 sites.
- Secure Score: syncs daily; Entra recommendations refresh weekly and Teams monthly.
- Exchange Health Checker overlaps with the Exchange Server product page ("Run Health Checker after every update"). This page covers only the estate-wide `-Server` and `-VulnerabilityReport` pass and links to the product page.
- **Left out:** the SMTP AUTH Basic retirement dates. Microsoft points to a Tech Community post for the current milestone, and I couldn't confirm it. The EWS retirement date is also left out (the Learn URL I tried returned 404); the Exchange Online product page already covers EWS.
- **Unsure:** the Auto forwarded messages report menu path in the new EAC isn't stated on the page, so only the report name is given.
