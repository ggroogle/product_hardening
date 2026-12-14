# Long-term posture and drift: topic pages (2026-12-15)

Scope: guide/content/topics/harden-baselines.md, validate-exposure-tenable.md, patch-automation.md (drift lines only), guide/content/framework.md (Harden row only). No product pages edited. build.py not run.

## harden-baselines.md

| Group | Before | After | Evidence |
|---|---|---|---|
| Own it (new, first) | none | **Deploy a drift and posture platform for every platform family.** Microsoft: Intune baselines and compliance, Azure Machine Configuration via Azure Policy (`Audit` / `ApplyandAutoCorrect`), Secure Score, ScubaGear, Defender for Identity posture assessments, Defender for Cloud secure score and regulatory compliance. Cisco: Catalyst Center compliance, Meraki templates and change log, Nexus Dashboard Configuration Compliance (NX-OS fabrics), Intersight server profile drift, Policy Analyzer and Optimizer (Security Cloud Control, for FMC). Palo Alto: Strata Cloud Manager Best Practices and Compliance Center, Panorama Config Audit; AIOps for NGFW now ships as Strata Cloud Manager. ISM-1526. | See the tool table below; ISM-1526: https://www.cyber.gov.au/ism/2026-12/guidelines-for-cyber-security-roles |
| Cadence | "Measure drift continuously..." (DVM, Catalyst Center 2 min, SCM daily) | Merged into "Check drift continuously": adds Intersight 30 min, Defender for Cloud 8 h, Nexus Dashboard CC and Policy Analyzer and Optimizer 24 h default, Compliance Center on each Panorama commit | Pages below |
| Cadence | "Move to each new baseline version after testing" | Merged into "Re-baseline after each major platform version and each new vendor or ASD baseline, after testing" (ISM-1409, ISM-1246; Intune read-only note kept; Defender for Cloud `New` tag for 30 days) | ISM-1409/1246 (Dec 2026 system hardening); Intune baselines overview; Defender for Cloud secure score page |
| Cadence (new) | none | "Have baselines and drift reports assessed independently; set and record the interval." ISM-1636 (own or IRAP assessors), independence from ISM security assessments context, ISM-1587 (annual security status report to authorising officer) | No ISM/E8 control sets an external-review frequency, so "set and record". ISM roles (Dec 2026); ISM security assurance (Dec 2026) |
| Do it | Strata Cloud Manager licence list led with "AIOps for NGFW Premium" | Licence list now notes AIOps for NGFW Premium end of sale 8 May 2025, moved to Strata Cloud Manager Pro | https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/about |
| Prove it | "Report compliance per baseline, per platform" | "Report the share of assets compliant with each baseline, per platform" (target 100% or recorded exception; adds Nexus Dashboard In-Sync, Compliance Center) | As below |
| Prove it (new) | none | "Close every drift event inside a target you set and record" (Catalyst Center non-compliant, Nexus Out-of-Sync, Intersight `Inconsistent`, Machine Configuration non-compliant, Meraki change outside approved change) | As below; no source sets a closure time |
| Prove it (new) | none | "Show score trends, and explain every regression" (Secure Score Metrics & trends Regression trend; Defender for Cloud Secure Score Over Time workbook; SCM Compliance Trend; ScubaGear `Invoke-SCuBADiff`) | As below |

Sources added to `::: sources`: ISM roles (Dec 2026), Intune compliance, Machine Configuration overview and assignments, Secure Score history, Defender for Cloud secure score, MDI posture assessments, ScubaGear GitHub, Meraki change log, Meraki templates, Nexus Dashboard 4.3.1 Configuration Compliance, Intersight server profiles, Policy Analyzer and Optimizer, SCM Compliance Center, AIOps about, Panorama Config Audit.

### Tool verification (name today, drift/compliance function, status)

| Tool | Verified | Status | URL |
|---|---|---|---|
| Intune security baselines | Per-setting status, conflicts; new version makes older profiles read-only; CIS audit baseline is preview (Advanced Analytics) | GA (CIS audit preview) | https://learn.microsoft.com/en-us/intune/device-security/security-baselines/overview |
| Intune compliance policies | Evaluate device config, noncompliance actions, Conditional Access; client-driven evaluation is preview | GA | https://learn.microsoft.com/en-us/intune/device-security/compliance/overview |
| Azure Machine Configuration | Audit / Apply and Monitor / Apply and Autocorrect; Azure and Arc machines; orchestrated by Azure Policy. Mode token `ApplyandAutoCorrect` from assignments page | GA | https://learn.microsoft.com/en-us/azure/governance/machine-configuration/overview , .../concepts/assignments |
| Defender for Cloud secure score | Controls recalculated every 8 h; Secure Score Over Time workbook; `New` tag 30 days; risk-based Cloud Secure Score in Defender portal (no preview label) | GA | https://learn.microsoft.com/en-us/azure/defender-for-cloud/secure-score-security-controls |
| Microsoft Secure Score | History tab; Metrics & trends incl. Regression trend | GA | https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score-history-metrics-trends |
| Defender for Identity posture assessments | In Secure Score; near real time, scores every 24 h; MDI licence | GA | https://learn.microsoft.com/en-us/defender-for-identity/security-assessment |
| ScubaGear | M365 baselines; HTML/JSON/CSV; `Invoke-SCuBADiff` compares two runs; non-interactive auth documented; latest v2.0.0 (22 Oct 2026); CISA: no cost | Released | https://github.com/cisagov/ScubaGear ; https://www.cisa.gov/resources-tools/services/secure-cloud-business-applications-scuba-project |
| Catalyst Center compliance | Startup vs running within 2 min; daily schedule; Fix All; Fabric and SD-Access Unsupported Configuration are beta (not named) | GA (two beta types) | Catalyst Center 3.2.x compliance audit (already cited) |
| Meraki change log / templates | Organization > Monitor > Change Log: admin, old/new values; 12 months EU, 2 years elsewhere. Templates push to bound networks; local overrides possible | GA | Meraki URLs above |
| Nexus Dashboard Configuration Compliance | In-Sync/Out-of-Sync; every 24 h default (30-3600 min); no auto-deploy; NX-OS LAN/VXLAN and external fabrics | GA | https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/configuration-compliance.html |
| Intersight server profile drift | Endpoint checked every 30 min; profile shows Inconsistent; View Changes; exceptions for IMM (Storage, Boot Order, BIOS, vMedia) | No preview label; licence tier not stated | https://www.cisco.com/c/en/us/td/docs/unified_computing/Intersight/b_Intersight_Managed_Mode_Configuration_Guide/m_server_profiles.html |
| Policy Analyzer and Optimizer (Security Cloud Control) | Duplicate, shadowed, redundant, expired, mergeable, overlapping rules; auto-analysis every 24 h; PDF reports; cdFMC and SCC-managed on-prem FMC | GA/preview not stated: not labelled either way | https://docs.manage.security.cisco.com/c-about-policy-analyzer-and-optimizer.html |
| Strata Cloud Manager Best Practices | Inline checks, daily reports mapped to CIS CSC, schedulable PDF | GA | https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/overview/built-in-best-practices |
| Strata Cloud Manager Compliance Center | Essential Eight, CIS CSC v8.1, NIST CSF 2.0, PCI DSS; Compliance Trend graph; NGFW telemetry daily, Panorama on each commit (CloudConnector 3.0.0+); SCM Pro | GA/preview not stated | https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/compliance-center |
| AIOps for NGFW | Now Strata Cloud Manager Essentials (Free) / Pro (Premium); Premium end of sale 8 May 2025 | Renamed | https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/about |
| Panorama Config Audit | Compare two config versions; PAN-OS 11.1+ commits; active HA peer only | GA | https://docs.paloaltonetworks.com/panorama/administration/administer-panorama/manage-panorama-and-firewall-configuration-backups/perform-a-config-audit |

Not named (could not verify):
- Nexus Dashboard compliance rules for ACI fabrics in 4.x: only a Cisco Live lab (ND 3.1) found; no 4.3 doc. The Nexus Dashboard item is scoped to NX-OS fabrics. The product page keeps ACI snapshot compare.
- "Nexus Dashboard Insights" as a name: folded into Nexus Dashboard 4.x; not used.

## validate-exposure-tenable.md

| Group | Before | After | Evidence |
|---|---|---|---|
| Cadence (new) | none | "Re-run configuration audits on a schedule, not once" (Tenable `Enable Schedule`, Once/Daily/Weekly/Monthly/Yearly; gateways ISM-1037; others set and record) | https://docs.tenable.com/vulnerability-management/Content/Scans/BasicSettings.htm ; https://www.cyber.gov.au/ism/2026-12/guidelines-for-gateways |
| Do it | Compliance audits item | Adds results location `Explore > Host Audits`, result values, 15-month retention | https://docs.tenable.com/vulnerability-management/Content/Explore/host-audits-intro.htm |
| Do it (new) | none | "Compare each audit run with the last; ticket any check that passed and now fails" | Host Audits page (Benchmark, Result filters) |
| Prove it | "Treat Resurfaced findings as failed fixes" | Merged into "Prove fixes and hardening stay in place: count regressions each period" (Resurfaced plus re-failed audit checks) | Vulnerability States page (already cited) |
| Prove it (new) | none | "Trend baseline compliance per benchmark (Host Audit Summary by Benchmark report)": percentage passed, schedulable | https://docs.tenable.com/vulnerability-management/Content/Explore/generate-host-audit-reports.htm |

All Tenable claims come from docs.tenable.com. Each control is worded so any scanner with configuration audits can do it.

## patch-automation.md (drift lines only)

| Before | After |
|---|---|
| "Detect and correct server drift" (OSConfig, Machine Configuration) | "Detect and correct server and endpoint drift": adds Intune security baselines and a pointer to harden-baselines.html for platforms, cadence and metrics |
| "Detect network config drift" (Catalyst Center, Panorama Config Audit) | Adds Nexus Dashboard Configuration Compliance, Meraki change log, Strata Cloud Manager Compliance Center, and a pointer to harden-baselines.html |

Sources added: Intune security baselines, Nexus Dashboard Configuration Compliance, Meraki change log, SCM Compliance Center. Patching lines untouched.

## framework.md (Operating rhythm, Harden row only)

- Before: `Baseline at build; drift measured continuously` | `Configuration compliance against the baseline; exceptions with owners and expiry dates`
- After: `Baseline at build; drift watched continuously from a central drift and posture platform per platform family` | `Baseline compliance % per platform and the posture score trend; exceptions with owners and expiry dates`

## Link check

All new URLs returned 200 by curl except cisco.com and cisa.gov (they return 403 to curl as bot blocking). Those pages were read successfully with WebFetch on 2026-12-15.

## For the verifier

- Policy Analyzer and Optimizer and Compliance Center: GA/preview status isn't stated on the pages. Neither is labelled preview in the text.
- Defender for Cloud "Cloud Secure Score (risk-based)" isn't named in the page; only the secure score and its workbook are.
