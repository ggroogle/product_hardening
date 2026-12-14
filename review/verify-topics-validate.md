# Verify log: Validate capability pages (2026-12-15)

Files: `guide/content/topics/validate-backup-dr.md`, `validate-exposure-tenable.md`, `validate-vmaas.md`, `validate-mdr.md`. build.py not run.

Sources were fetched live on 2026-12-15. cyber.gov.au and learn.microsoft.com were fetched with curl and a browser user agent; CISA returns 403 to curl, so it was fetched with WebFetch.
- ISM December 2026: https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management, guidelines-for-security-assurance, guidelines-for-cyber-security-roles, guidelines-for-cyber-security-incidents, guidelines-for-procurement-and-outsourcing, guidelines-for-networking. Every control cited on the 4 pages was checked against these pages for its number and wording.
- E8 Maturity Model (last reviewed 27 Nov 2023, unchanged): https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model

**Confirmed (no change needed):**
- ISM-2183 to ISM-2190: wording and timeframes are as the pages state. All are Revision 0, Updated Dec-26.
- ISM-2118 (Rev 2, Dec-26) and ISM-2209: vulnerability assessments and penetration tests before deployment, before significant changes, and at least every six months.
- ISM-2151 and ISM-2152: Sep-26. ISM-2161: Sep-26, monthly, after patching and on anomaly. ISM-2203: weekly scanning of all other assets. ISM-2205: daily automated attack-path analysis. ISM-1988: Dec-24, 12 months searchable.
- Also confirmed: ISM-1633, 0734, 1966, 1574, 1547, 1548, 1808, 2171, 2172 to 2180, 2193, 2195, 2196, 2198, 2200, 2201, 2202, 2204, 2206, 1071, 1526, 2000, 0724, 0718, 1617, 1618, 0576, 1573, 0141, 2125, 1784, 2006, 1213, 1731, 0125, 1803, 2153, 1983, 1984, 0988, 1985.
- The E8 Maturity Model has **not** been updated to match the ISM December 2026 timeframes. It still uses 48 hours, two weeks and one month, counted "of release".

## validate-backup-dr.md
| Before | After | Evidence |
|---|---|---|
| Segregated backup infrastructure (ISM-2152) "… ML2: only backup admins among privileged accounts can reach backups. (E8: regular backups)" | Removed the ML2 sentence and the E8 tag. ISM-2152 is an ISM control, not an E8 requirement, and the ML2 wording overstated it (ML2 covers other accounts' backups only). The correct ML2 text is already in "Stop every other account…" | E8 Appendix B; ISM system management |
| "Stop every other account…" covered ML1 and ML2 only | Added "ML3: no account other than backup admins can access even its own backups." | E8 Appendix C (unprivileged and privileged accounts can't access their own backups) |
| Microsoft 365 Backup: "append-only storage" | "append-only storage, but not fully immutable: offboarding deletes backups". Without this, a reader could take Microsoft 365 Backup as meeting ISM-2151 on its own. | https://learn.microsoft.com/en-us/microsoft-365/backup/backup-overview ("follows that definition except for disallowing deletion") |
| "**Back up Entra ID objects (Microsoft Entra Backup and Recovery).** … Tenant admins can't modify or delete the backups." | "**Check Entra ID objects are backed up …** automatic daily backups, kept up to seven days; no admin can turn off, modify or delete them." The Standard plan is automatic, so there is nothing to switch on. Added the Entra overview to the sources. | https://learn.microsoft.com/en-us/entra/backup/overview |

Verified with no change: Microsoft 365 Backup recovery windows (3 months to 10 years; Exchange 3 months, 6 months, 1 year or 2 years), data stays in the Microsoft 365 boundary, pay-as-you-go billing to an Azure subscription, the Backup Notification List (up to 20 individual recipients, plus groups) and its harmful-event triggers, the 90-day offboarding grace period, and the Microsoft 365 Backup Administrator role (covers OneDrive, SharePoint and Exchange; Microsoft recommends least-privilege roles) (backup-setup, updated 2026-11-19). CISA: "Maintain offline, encrypted backups of critical data" and "golden images" of critical systems. Backup Assure is marked third-party, and its Cisco list (Catalyst Center, ISE, ACI (APIC), CUCM, Unity, UCCX, FMC, Nexus Dashboard), validation and email alerts all appear on https://backupassure.io/. All 9 product links exist, and each description matches its #harden or #patch content.

## validate-exposure-tenable.md
| Before | After | Evidence |
|---|---|---|
| Daily scanning "ML2 and up" | "ML1 and up" | E8 Appendix A: daily scanning of online services, and of the OS of internet-facing servers and network devices |
| Weekly scanning "ML2 and up" | "ML1 and up" | E8 Appendix A |
| Fortnightly scanning "ML2 and up" | "Operating systems ML1 and up, other applications ML2 and up" | E8 Appendix A (OS fortnightly at ML1) and Appendix B (other applications) |
| "`Inventory > Findings`, Group by Solution, …" | "`Inventory > Findings`, filter by VPR, pick a solution that fixes many findings, `Take Action` > …". The Group By menu offers asset or weakness, not "Solution". | https://docs.tenable.com/exposure-management/Content/getting-started/manage-remediation-lifecycle.htm |
| "SLA efficiency = findings fixed inside SLA ÷ all findings" | "findings inside SLA ÷ findings inside and outside SLA, counting active findings and those fixed in time" | https://docs.tenable.com/exposure-management/Content/exposure-view/exposure-view.htm ("Findings inside / Findings (Inside + Outside)") |
| Link texts "Attack surface discovery", "Rapid exposure checks", "Hardening baselines", "Vulnerability scanning — Ranking scan findings by risk" | Changed to the real page titles; description now "Scan frequencies, risk ranking and penetration tests" | topics/*.md titles and contents |

Verified with no change:
- Product names match current Tenable docs: "Tenable One Vulnerability Management", "Tenable Exposure Management", "Tenable One Attack Surface Management" (formerly Tenable.asm; finds assets from DNS records, IP addresses and ASN), "Tenable Agent". The agents page still says "Tenable Vulnerability Management" once.
- Exposure View licensing: "Ratio-Based Tenable One or Tenable One Advanced" is confirmed on the page.
- CES trend periods: 1m, 3m, 6m, 1y.
- Remediation scan: run from the asset's Findings tab; "only checks the specific plugins"; Fixed and Active states; ticket reopen example.
- Mitigation: local checks close only after another authenticated scan.
- Resurfaced state.
- Compliance checks need credentials; custom audits can be uploaded; CIS and DISA audit files.
- Agents: laptops report over the internet without VPN.

## validate-vmaas.md
| Before | After | Evidence |
|---|---|---|
| Internet-facing SLA "48 hours if critical or exploited … ML2 and up" | "48 hours if critical or a working exploit exists … ML1 and up" | E8 Appendix A ("assessed as critical by vendors or when working exploits exist") |
| Office suites etc. SLA (no ML) / "ML3: 48 hours if critical or exploited" | "ML1 and up; ML3: 48 hours if critical or a working exploit exists" | E8 Appendices A and C |
| Workstations and internal assets one month (no ML) | "Operating systems ML1 and up, other applications ML2 and up. ML3: 48 hours … for these operating systems, drivers and firmware" | E8 Appendices A to C |
| ISM working-exploit and no-exploit lines said only "internet-facing" | Now "internet-facing or high-risk apps", defined as online services and internet-facing servers and network devices; "critical elsewhere, fix in 7 days" (ISM-2188 is permanent remediation only) | ISM-2185, ISM-2187, ISM-2188 |
| "Share verified fixed inside SLA, e.g. SLA efficiency" | "Share of findings inside SLA, e.g. SLA efficiency" (matches Tenable's formula) | Tenable Exposure View page |
| "audit and risk committee (ISM-1918)" | "audit, risk and compliance committee (ISM-1918)" | ISM cyber security roles |
| Link texts "Essential Eight gap assessment — Maturity baseline for patch timeframes", "End-of-life discovery", "Rapid exposure checks", "MDR and Managed SOC" | Real titles; the E8 description is now "Maturity assessment and an owned, dated gap register", since that page covers all eight strategies, not just patching | topics/*.md |

Verified with no change: ISM-2176, 2178, 2180 (clock start), 2193, 2196 and 2200 (ongoing mitigation), and the guidance text on change freezes, rollback and bundled patches. E8 exceptions guidance (minimise, document, approve, review regularly) sets no maximum term, so "set and record a maximum term" is correct.

## validate-mdr.md
| Before | After | Evidence |
|---|---|---|
| "**Onboard identity, endpoint, firewall, email and cloud logs first.**" | "**Onboard EDR, network device and domain controller logs first.**" The heading now follows ASD's order; added operational technology to the order and "identity servers" in place of "identity providers" | https://www.cyber.gov.au/publication/priority-logs-for-siem-ingestion-practitioner-guidance; https://www.cyber.gov.au/publication/best-practices-for-event-logging-and-threat-detection |
| Log protection cited ISM-1983, 1984, 0988, 1985 only | Added ISM-1815 (protected from modification and deletion), which the line claims | ISM security assurance |
| E8 tags "(E8: event logging)", "(E8: incident response)", "(E8: ML2)", "(E8: incident reporting, ML2)" | "(E8: event logging requirements, ML2)", "(E8: incident response requirements, ML2)", "(E8: incident reporting requirements, ML2)". These are not E8 strategy names: from ML2 the requirements repeat across several strategies | E8 Appendix B |
| SecurityHQ named in loose sentences ("SecurityHQ runs…", "SecurityHQ tunes…", "SecurityHQ extends containment…") | Each control now states the generic action, with SecurityHQ in brackets or as an example: "Monitor 24/7 (in-house SOC, or a managed SOC such as SecurityHQ)"; "Automate the approved actions (SecurityHQ uses logic apps for Microsoft environments)"; "run in-house or by a provider (SecurityHQ offers tabletop exercises)"; "Tune detections and playbooks after each incident (SecurityHQ tunes them continuously)"; "(SecurityHQ offers purple team assessments)" | third-party rule |
| Source "SecurityHQ: Services" https://www.securityhq.com/services/ | "SecurityHQ: Solutions" https://www.securityhq.com/solutions/ (the old URL now redirects here) | curl redirect |

Verified on securityhq.com: "24/7/365" and "6 global SOCs" (Managed Microsoft page; the MDR page says "6 global SecOps centers"); "SHQ modules leverage logic apps to extend containment actions" (Microsoft page); "We continuously tune detections, configurations, and playbooks" (MDR page); "Tabletop Exercises" (DFIR page); "Purple Team Assessment" (Solutions page).

Also verified:
- ASD IR planning guidance: 24/7 primary and secondary contacts; hard copies; playbooks for phishing, data breach, malware, ransomware and DoS; decision authorities and containment types; time-bound review "bi-annually or annually"; action register; out-of-band communications.
- CISA: hard copy of the plan; out-of-band phone calls.
- ASD reporting: 1300 292 371 hotline, 24/7.
- Ransomware payments: report within 72 hours; turnover of $3 million or more, or a Part 2B critical infrastructure responsible entity.
- Event logging: UTC preferred; up to 18 months to discover an incident.
- The E8 ML2 centrally logged events are as listed.
- All 8 product links exist, and each description matches its #validate section.

## For a human to check
1. **framework.md** (not edited): it says "penetration test at least annually", but ISM-2209 now requires every six months. It also lists workstation and internal OS scanning as "Weekly" at ML2, but the E8 says fortnightly (the ISM December 2026 says weekly, ISM-2203).
2. **Other capability pages** still quote only the E8 48-hour timeframe, e.g. prioritise-rapid-exposure "Patch internet-facing systems within 48 hours". The ISM December 2026 timeframes are much shorter (4 h/24 h for a working exploit). Decide whether the site should lead with the E8 or the ISM.
3. **Page titles name vendors** ("…with Tenable", "…with SecurityHQ"). These are service names from the framework, so I left them, but the controls are now vendor-neutral. Confirm the titles meet the third-party policy.
4. **Backup Assure:** the site says "Unity", while STYLE.md says "Unity Connection". The homepage also claims "Essential 8 Ready" and "Immutable audit logs"; neither is used, and they should stay off the page unless a human checks them.
5. **Microsoft 365 Backup and ISM-2151:** the page now says it isn't fully immutable. Whether an organisation needs a second, immutable copy for Microsoft 365 is a policy call.
6. **Product pages** link to validate-mdr.html with the text "Managed detection and response", which doesn't match the page title. They are outside the scope of this check.
7. The CISA #StopRansomware Guide returns 403 to curl. It was checked through WebFetch only.
