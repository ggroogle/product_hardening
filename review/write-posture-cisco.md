# Long-term posture review: Cisco product pages (2026-12-15)

Scope: `## Harden` (the `### Drift` sub-group only), `## Validate` and `::: sources` in all 17 `guide/content/products/cisco-*.md`. build.py was not run.

Applied to every file:
- `### Drift` is renamed `### Drift and posture`. The existing drift lines keep their wording and order; nothing was moved between sub-groups, and every page already had other `###` sub-groups.
- The first line is a platform control: "Watch for drift from a central platform: …", ending with the harden-baselines link.
- Up to three long-term controls follow: re-baselining after releases, exceptions with an owner and expiry date, and, where verified, Cisco IQ, Local Gateway Config Validation or Cloud-Connected UC certificates. "Alert on config changes" lines weren't added because every Validate group already has one.
- One "Re-validate the security posture on a schedule (…)" line was added to Validate, or an equivalent line was rewritten into that form. Cadence is the tool's run interval where a source gives one; otherwise "set and record a target".

Shared evidence (referred to below as "shared"):
- Catalyst Center compliance chapter: https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/m-compliance-audit-for-network-devices.html
- Switching licensing matrix: https://www.cisco.com/c/m/en_us/products/software/switching-licensing-feature-matrix.html
- Cisco IQ: https://www.cisco.com/c/en/us/support/docs/cx/cisco-iq/onboarding-guide/cx225783-cisco-iq-what-s-new.html; tiers video https://www.cisco.com/c/en/us/customer-success/video/demo/cisco-iq-fundamentals-how-cisco-support-tiers-unlock-cisco-iq-capabilities.html; April and July 2026 release notes PDFs (cx225767, cx226191)
- Meraki change log: https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Change_Log; alerts: https://documentation.meraki.com/General_Administration/Cross-Platform_Content/Alerts_and_Notifications
- Nexus Dashboard: https://cisco.com/c/en/us/products/collateral/software/guide-c07-743994.html, https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/identifying-advisories.html, https://www.cisco.com/c/en/us/products/collateral/data-center-analytics/nexus-dashboard/datasheet-c78-744371.html
- SCC out-of-band changes: https://docs.manage.security.cisco.com/c-out-of-band-changes-on-devices.html
- Control Hub admin activities: https://help.webex.com/en-us/article/2tc9yx/Review-Your-Administrator-Activity-Logs-in-Control-Hub
- Local Gateway Config Validation: https://help.webex.com/en-us/article/2zx7fg/Validate-Cisco-Local-Gateway-configuration-through-Control-Hub

Cross-cutting findings:
- **CX Cloud is being replaced by Cisco IQ.** The CX Cloud release notes page says "CX Cloud will no longer update customer account data after August 14, 2026" and directs customers to Cisco IQ, so no page recommends CX Cloud. Source: https://www.cisco.com/c/en/us/support/cx/cx-cloud.html (now redirects to iq.cisco.com) and the CX Cloud release notes list.
- **What Cisco IQ does.** Its Assessments cover Security Hardening against the Cisco OS hardening guides, plus Configuration, Security Advisories and Field Notices, under Assessments > Overview. Entitlement is per device: Basic gives advisories and field notices only; Standard adds security hardening and configuration insights; Signature adds generated recommendations. Cisco IQ's iq.cisco.com docs (Getting Started, FAQ) return 403 to automated fetches, so the supported-product list for Security Hardening couldn't be read. IOS and IOS XE are confirmed; on NX-OS, ASA and threat defense pages the line is hedged.
- **Catalyst Center licence tiers.** Basic compliance (EoL, PSIRT) is in Essentials and Advanced compliance in Advantage, per the switching matrix.
- Omitted because they couldn't be verified: Meraki Security Center or Insight as a configuration tool, Control Hub admin-change alert rules, the Pro Pack as a posture feature, and Cisco IQ coverage for Meraki, UCS or collaboration.

## cisco-calling-edge.md
- **Platform:** Catalyst Center compliance for CUBE and Local Gateway routers, plus Control Hub Local Gateway Config Validation.
- **Evidence:**
  - Catalyst Center compliance chapter (shared)
  - https://www.cisco.com/c/m/en_us/products/software/wan-routing-licensing-feature-matrix.html (on-prem Catalyst Center management is an "Add-on to Routing Advantage")
  - https://help.webex.com/en-us/article/2zx7fg/Validate-Cisco-Local-Gateway-configuration-through-Control-Hub (Services > PSTN & Routing > Gateway configurations > Manage Gateways; Config Validation > Validate; sections checked; registration-based, enrolled gateways only; results kept two years; on demand only)
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: deploy Catalyst Center compliance for CUBE and Local Gateway routers (on-premises Catalyst Center management add-on to Routing Advantage).** Startup versus Running (within 2 minutes of an out-of-band change), Critical Security (PSIRT) and EoX, run automatically each day; Policy > Compliance Overview. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Validate Local Gateway configuration in Control Hub after every change.** Services > PSTN & Routing > Gateway configurations > Manage Gateways > gateway > Config Validation > Validate: voice class tenant, voice service voip, sip-ua, trustpoints and Webex Calling dial peers against Cisco's recommended configuration. Enrolled, registration-based gateways only.
  - **Re-baseline after each Expressway or IOS XE release.** Check the release notes for new or changed defaults; update the baseline.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes every extra SIP peer on a trusted list and every call policy exception.
  - **Re-validate the security posture on a schedule (Catalyst Center, Control Hub).** Re-run compliance and Local Gateway Config Validation (results kept two years); set and record a target; track the trend.
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** The routing matrix has no compliance rows, so the add-on is the only licence named. No central drift tool for Expressway was found; Expressway relies on the existing alerts and reviews. Config Validation runs only on demand, so the line says "after every change".

## cisco-catalyst-center.md
- **Platform:** Catalyst Center compliance (shared evidence).
- **Evidence:**
  - Compliance chapter and switching matrix (shared); "Post UI upgrade, compliance for network settings will get triggered after 6 hours" and the one-time post-upgrade scheduler (data about a day after upgrade) support the re-baseline line; Policy > Compliance Settings enables checks and sets severity.
  - Cisco IQ (shared).
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: deploy Catalyst Center compliance (Switching Essentials; advanced compliance needs Switching Advantage).** Every managed device checked each day (at least weekly), out-of-band changes within 2 minutes; Critical Security (PSIRT), Software Image and EoX alongside the configuration checks; turn checks on and set severity in Policy > Compliance Settings. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Check managed devices against Cisco's hardening guides (Cisco IQ, Standard or Signature support tier).** Assessments > Overview: Security Hardening and Configuration findings by severity; rules update when Cisco updates its OS hardening guides; Signature adds generated fix configuration. Signature: IOS and IOS XE findings include Catalyst Center-specific guidance.
  - **Re-baseline after each Catalyst Center upgrade.** Re-check Compliance Settings, templates and network profiles against the baseline; post-upgrade compliance data takes about a day.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Acknowledge only recorded violations (device Compliance > Summary).
  - **Re-validate the security posture on a schedule (Catalyst Center, Cisco IQ).** Report compliance and image check failures from Policy > Compliance Overview, plus Cisco IQ Security Hardening findings; compliance runs daily, set and record a review target; track the trend.
- **Validate line rewritten (old text):**
  - **Report compliance and image check failures.**
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** The existing Drift line "Keep compliance running and fix every failure" stays; the platform line covers the automatic schedule, PSIRT/EoX and Compliance Settings so it isn't a duplicate. Validate "Report compliance and image check failures." was rewritten into the Re-validate form.

## cisco-catalyst-meraki.md
- **Platform:** Meraki Dashboard change log and "Configuration settings are changed" alert.
- **Evidence:**
  - https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Change_Log (Organization > Monitor > Change Log; Time, Admin, Page, Label, Old/New Value; "last 12 months in the EU, or in the last two years in the rest of the world")
  - https://documentation.meraki.com/General_Administration/Cross-Platform_Content/Alerts_and_Notifications ("Configuration settings are changed", Network-wide > Configure > Alerts, all platforms)
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: use the Meraki Dashboard change log and change alerts.** Organization > Monitor > Change log: time, admin, page, old and new value, kept two years (12 months in the EU); Network-wide > Configure > Alerts: "Configuration settings are changed" for any Dashboard change. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Re-baseline after each major switch firmware release.** Check the firmware changelog for new or changed defaults; update the baseline used for the change-log comparison.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes ports or networks left off the standard settings.
  - **Re-validate the security posture on a schedule (Meraki Dashboard).** Re-run the comparison with the baseline (`configurationChanges` API) and review the change log; set and record a target; track the number of unapproved changes.
- **Validate line rewritten (old text):**
  - **Review the Dashboard change log.**
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** No native Meraki feature that detects drift from a baseline was found; Security Center and Meraki Insight are not configuration tools, so they're not used. Configuration templates weren't confirmed for cloud-managed Catalyst switches, so they aren't recommended on this page. Alert delivery by webhook/SNMP comes from a table the fetch tool said was misaligned, so the line doesn't name delivery channels. Validate "Review the Dashboard change log." was rewritten into the Re-validate form. Cisco IQ shows Meraki devices in inventory but hardening coverage for Meraki isn't confirmed, so it is omitted.

## cisco-catalyst-standalone.md
- **Platform:** Catalyst Center compliance.
- **Evidence:**
  - https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/m-compliance-audit-for-network-devices.html (compliance types; "Run automatically each day … all devices are checked at least once every seven days"; Startup vs Running triggered within 2 minutes; Policy > Compliance Overview; acknowledge violations in device Compliance > Summary)
  - https://www.cisco.com/c/m/en_us/products/software/switching-licensing-feature-matrix.html ("Compliance – Regulatory/Basic HIPAA, EOL, PSIRT" Essentials and Advantage; "Compliance – Advanced" Advantage only)
  - Cisco IQ: https://www.cisco.com/c/en/us/support/docs/cx/cisco-iq/onboarding-guide/cx225783-cisco-iq-what-s-new.html and the April/July 2026 release notes PDFs (Security Hardening "continuously evaluating your assets against Cisco OS Hardening Guides"; Assessments > Overview; IOS/IOS XE Signature findings get Catalyst Center guidance); tiers: https://www.cisco.com/c/en/us/customer-success/video/demo/cisco-iq-fundamentals-how-cisco-support-tiers-unlock-cisco-iq-capabilities.html (Standard: security hardening and configuration insights; Signature: generated recommendations; per device)
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: deploy Catalyst Center compliance (Switching Essentials; advanced compliance needs Switching Advantage).** Startup versus Running (within 2 minutes of an out-of-band change), Software Image, Critical Security (PSIRT) and EoX, run automatically each day with every device checked at least weekly; Policy > Compliance Overview and a consolidated compliance report. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Check switches against Cisco's hardening guides (Cisco IQ, Standard or Signature support tier).** Assessments > Overview: Security Hardening and Configuration findings by severity; rules update when Cisco updates its OS hardening guides; Signature adds generated fix configuration.
  - **Re-baseline after each IOS XE release you adopt.** Check its release notes and the IOS XE hardening guide for new or changed defaults; update the baseline file and Catalyst Center compliance rules.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Catalyst Center: acknowledge only recorded exceptions (device Compliance > Summary).
  - **Re-validate the security posture on a schedule (Catalyst Center, Cisco IQ).** Re-run compliance (Provision > Inventory: Actions > Compliance > Run Compliance) and review Cisco IQ Security Hardening findings; compliance runs daily, set and record a review target; track open violations over time.
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** Licence names: the matrix says "Cisco Switching Essentials/Advantage"; I wrote "Switching Essentials/Advantage". Which compliance types count as "Advanced" isn't listed. EoX compliance needs the CX Cloud Consent to Connect agreement (not mentioned in the line). The Catalyst Center chapter doesn't describe a user-set compliance schedule or alerting, so no alert path is given.

## cisco-contact-center.md
- **Platform:** Control Hub admin activities (Webex Contact Center).
- **Evidence:**
  - https://help.webex.com/en-us/article/hi3lqs (Management > Security > Audit, Admin activities; site configuration and recording management changes; Control Hub managed or linked sites; retention; CSV and API export)
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: use Control Hub admin activities.** Management > Security > Audit, Admin activities: site configuration and recording management changes (Control Hub managed or linked sites); kept one year; CSV export or the admin audit event APIs for your SIEM. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Re-baseline after each release that adds security settings.** Check What's New in Webex Contact Center; update the baseline.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes every outdial or transfer target outside the approved list.
  - **Re-validate the security posture on a schedule (Control Hub).** Export each Live flow and compare it with the approved version, and review admin activities; set and record a target; track the trend.
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** No Contact Center-specific posture or drift tool was found. Flow drift relies on the existing version-label line.

## cisco-dedicated-instance.md
- **Platform:** Control Hub admin activities.
- **Evidence:**
  - https://help.webex.com/en-us/article/2tc9yx/Review-Your-Administrator-Activity-Logs-in-Control-Hub (Management > Security > Audit, Admin activities; one-year retention, three years in India; CSV export of up to 20,000 events; admin audit event APIs)
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: use Control Hub admin activities.** Management > Security > Audit, Admin activities: each change with the admin, IP address and resource; kept one year; CSV export or the admin audit event APIs for your SIEM. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Re-baseline after each Cisco upgrade.** Re-check calling search spaces, route patterns and Unity Connection restriction tables against the baseline.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes every user or device allowed international or premium calls.
  - **Re-validate the security posture on a schedule (Control Hub, Unified CM Administration).** Re-run the calling search space and route pattern comparison and review admin activities; set and record a target; track the trend.
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** I couldn't confirm whether changes made inside the Dedicated Instance Unified CM appear in Control Hub admin activities, or whether customers can turn on Unified CM Detailed Audit Logging there. The existing Unified CM comparison line still covers the dial plan. The Partner operations guide says Cisco renews Dedicated Instance certificates, so no certificate line was added.

## cisco-email-gateway.md
- **Platform:** Secure Email Gateway Centralized Management (clusters).
- **Evidence:**
  - https://www.cisco.com/c/en/us/td/docs/security/esa/esa16-5_MD/user_guide/b_ESA_Admin_Guide_16-5_MD/b_ESA_Admin_Guide_12_1_chapter_0101000.html (cluster, group and machine levels; lower levels override; `clustercheck` reports "Inconsistency found!" or "No inconsistencies found"; "Settings for this feature are currently defined at")
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: run on-premises gateways as one cluster (Centralized Management).** Set policy at cluster level so every machine inherits it; `clustercheck` reports configuration inconsistencies between members; each page shows where its settings are defined or overridden. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Re-baseline after each AsyncOS upgrade.** Check the release notes and Cisco's hardening release for new or changed defaults; update the baseline.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes machine-level overrides and mail policy exceptions.
  - **Re-validate the security posture on a schedule (Centralized Management).** Run `clustercheck`, review machine-level overrides and diff `showconfig` against the baseline; set and record a target; track the trend.
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** Cisco has no central configuration-posture product for the email gateway: the SMA 16.5 introduction says the manager "is not involved in centralized email management". The cluster is the nearest equivalent. The 16.5 guide doesn't say whether clustering needs a feature key, so no licence is given. The Cloud Gateway isn't covered by the platform line. Configuration history logs (one log per commit) were verified but not added, because Validate already sends audit logs to the SIEM and alerts on config changes.

## cisco-firewall.md
- **Platform:** Security Cloud Control conflict detection and Policy Analyzer and Optimizer.
- **Evidence:**
  - https://docs.manage.security.cisco.com/c-out-of-band-changes-on-devices.html (Conflict Detection for ASA, FDM-managed devices, IOS and on-premises FMC; checks "every 10 minutes"; Conflict Detected)
  - https://docs.manage.security.cisco.com/c-about-policy-analyzer-and-optimizer.html (duplicate, shadowed, redundant, expired, mergeable, overlapping; access control and NAT on cdFMC and supported on-prem FMC; "scheduled analysis that runs every 24 hours")
  - https://www.cisco.com/c/en/us/td/docs/security/cdo/security_cloud_control_firewall_management/g-analyzing-detecting-and-fixing-policy-anomalies-using-policy-analyzer-and-optimizer.html ("requires no additional licensing and is included as part of the base subscription")
  - Cisco IQ (shared)
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: deploy Security Cloud Control (Policy Analyzer and Optimizer is in the base subscription).** Conflict detection polls ASA and on-premises Management Center every 10 minutes and flags out-of-band changes as Conflict Detected; Policy Analyzer and Optimizer flags duplicate, shadowed, redundant, expired and overlapping rules in Management Center access control and NAT policies every 24 hours. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Check ASA and threat defense against Cisco's hardening guides (Cisco IQ, Standard or Signature support tier).** Assessments > Overview: Security Hardening and Configuration findings by severity; rules update when Cisco updates its OS hardening guides; Signature adds generated fix configuration. Check with Cisco which of your devices it assesses.
  - **Re-baseline after each major release.** Check the release notes and the threat defense and Management Center hardening guides for new or changed defaults; update the baseline.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes rules kept against an analyser finding.
  - **Re-validate the security posture on a schedule (Security Cloud Control, Cisco IQ).** Re-run Policy Analyzer and Optimizer, clear every Conflict Detected device and review Cisco IQ findings; analysis runs every 24 hours, set and record a review target; track the anomaly count.
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** Policy Analyzer and Optimizer covers access control and NAT policies on Management Center only, not ASA. The minimum on-premises FMC release isn't stated. The FMC health monitor is left out because it reports health, not configuration posture. The Cisco Defense Orchestrator to Security Cloud Control rename isn't mentioned on the page. Cisco IQ coverage of ASA and threat defense hardening isn't confirmed, so the line is hedged.

## cisco-meraki.md
- **Platform:** Meraki Dashboard change log, change alert and template overrides.
- **Evidence:**
  - Change log and Alerts pages (shared)
  - https://documentation.meraki.com/General_Administration/Templates_and_Config_Sync/Managing_Multiple_Networks_with_Configuration_Templates ("Any local configuration changes made directly on the network will override the template configuration"; overrides cleared by unbinding and rebinding)
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: use the Meraki Dashboard change log, change alerts and template overrides.** Organization > Monitor > Change log: time, admin, page, old and new value, kept two years (12 months in the EU); Network-wide > Configure > Alerts: "Configuration settings are changed"; local changes override a template until the network is unbound and rebound. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Re-baseline after each major firmware release.** Check the firmware changelog for new or changed defaults; update the templates and the baseline.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes networks not bound to a template and local overrides.
  - **Re-validate the security posture on a schedule (Meraki Dashboard).** Re-run the comparison with the baseline (`configurationChanges` API), review the change log and list networks not bound to a template; set and record a target; track the trend.
- **Validate line rewritten (old text):**
  - **Review the Dashboard change log.**
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** The existing "Bind like networks to configuration templates" line is kept, so the platform line doesn't repeat it. Validate "Review the Dashboard change log." was rewritten into the Re-validate form.

## cisco-nexus-dashboard.md
- **Platform:** Nexus Dashboard advisories, anomalies, compliance and delta analysis.
- **Evidence:**
  - https://cisco.com/c/en/us/products/collateral/software/guide-c07-743994.html (Anomalies basic: Essentials; Advanced: Advantage; Advisories PSIRT/EoL: Essentials; Delta Analysis: Premier; communication and configuration compliance rules: Premier, ACI only)
  - https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/identifying-advisories.html (Analyze > Advisories; field notices, EoL/EoS, security advisories, best practices; comprehensive config-based security advisories need Advantage)
  - https://www.cisco.com/c/en/us/products/collateral/data-center-analytics/nexus-dashboard/datasheet-c78-744371.html (anomalies, delta analysis, advisories for ACI and NX-OS VXLAN/Classic LAN)
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: deploy Nexus Dashboard advisories, anomalies and compliance (DCN Essentials; configuration-based security advisories need Advantage; compliance rules and delta analysis need Premier).** Analyze > Advisories: security advisories, field notices, EoL/EoS and best practices; anomaly detection; ACI communication and configuration compliance rules; delta analysis compares a fabric at two points in time. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Re-baseline after each Nexus Dashboard, APIC or NX-OS release.** Check the release notes and the ACI hardening guide for new or changed defaults; update snapshots, compliance rules and the baseline.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes acknowledged anomalies and advisories.
  - **Re-validate the security posture on a schedule (Nexus Dashboard).** Review anomalies, advisories and compliance per fabric, and run delta analysis after each change window; check daily to catch config drift early; track the trend.
- **Validate line rewritten (old text):**
  - **Daily: check fabric anomalies and compliance in Nexus Dashboard.** Catches config drift early.
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** The extraction of the subscription matrix lost column alignment for the Delta Analysis row; it reads as Premier only. Validate "Daily: check fabric anomalies and compliance in Nexus Dashboard. Catches config drift early." was rewritten into the Re-validate form. It keeps the existing daily cadence, which comes from the earlier page, not a new source.

## cisco-nexus-standalone.md
- **Platform:** Nexus Dashboard (Classic LAN fabrics).
- **Evidence:**
  - Nexus Dashboard sources (shared) (anomalies, advisories, conformance listed for Classic LAN)
  - Cisco IQ (shared)
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: deploy Nexus Dashboard (DCN Essentials; configuration-based security advisories need Advantage).** Classic LAN fabrics: anomaly detection, software and hardware conformance, and Analyze > Advisories (security advisories, field notices, EoL/EoS, best practices). See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Check switches against Cisco's hardening guides (Cisco IQ, Standard or Signature support tier).** Assessments > Overview: Security Hardening and Configuration findings by severity; rules update when Cisco updates its OS hardening guides; Signature adds generated fix configuration. Check with Cisco which of your devices it assesses.
  - **Re-baseline after each NX-OS release you adopt.** Check its release notes and the NX-OS hardening guide for new or changed defaults; update the checkpoint and baseline.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes features left on, such as NX-API or Guest Shell.
  - **Re-validate the security posture on a schedule (Nexus Dashboard, Cisco IQ).** Re-run the checkpoint diff and Configuration Compliance (Resync), and review advisories and Cisco IQ findings; set and record a target; track the trend.
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** Cisco IQ's Quantum Safe assessment lists NX-OS, but no source names NX-OS for Security Hardening, so the line says "Check with Cisco which of your devices it assesses." Configuration Compliance is left out of the platform line because the existing "Nexus Dashboard-managed: fix every Out-of-Sync switch" line covers it.

## cisco-remote-access-vpn.md
- **Platform:** Security Cloud Control conflict detection.
- **Evidence:**
  - SCC out-of-band changes (shared)
  - https://docs.manage.security.cisco.com/c-automatically-accept-out-of-band-changes-from-your-device.html (Conflict Detection menu on the Security Devices page; auto-accept "automatically accepts any change made directly to a managed device")
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: deploy Security Cloud Control.** Conflict detection polls ASA headends and on-premises Management Center every 10 minutes and flags out-of-band changes as Conflict Detected; Security Devices > Conflict Detection; leave auto-accept off so each change is reviewed. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Re-baseline after each major headend release.** Check the release notes and Cisco's Secure Client hardening guidance for new or changed defaults; update the baseline.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes connection profiles without MFA or posture.
  - **Re-validate the security posture on a schedule (Security Cloud Control).** Re-run the connection profile and group policy comparison and clear every Conflict Detected headend; set and record a target; track the trend.
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** Leaving auto-accept off is our recommendation, not Cisco's wording. Threat defense headends on on-premises FMC are covered through FMC's own conflict detection; threat defense on cdFMC isn't listed.

## cisco-ucs.md
- **Platform:** Cisco Intersight Server Profile Drift.
- **Evidence:**
  - https://www.cisco.com/c/en/us/td/docs/unified_computing/Intersight/b_Intersight_Managed_Mode_Configuration_Guide/m_server_profiles.html ("supports Server Profile Drift detection for standalone servers and Intersight Managed Mode servers"; check "performed every 30 min"; Inconsistent / Out of Sync; View Changes; redeploy to fix; minimum CIMC firmware)
  - https://www.cisco.com/c/en/us/products/collateral/computing/hybrid-cloud-operations/intersight-licensing-aag.html (policy-driven configuration with server profiles in Essentials)
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: deploy Cisco Intersight (Essentials or higher).** Server Profile Drift checks each endpoint every 30 minutes and marks the profile Inconsistent (Out of Sync); View Changes shows what moved; redeploy the profile to fix. Standalone and Intersight Managed Mode servers, with minimum CIMC firmware. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Re-baseline after each firmware bundle.** Check the release notes and the UCS hardening guides for new or changed defaults; update the policies and the baseline.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes servers outside a profile and settings left on, such as IPMI or virtual media.
  - **Re-validate the security posture on a schedule (Cisco Intersight).** Review Inconsistent server profiles and open advisories, and fix servers that drift from their policies; drift checks run every 30 minutes, set and record a review target; track the trend.
- **Validate line rewritten (old text):**
  - **Track advisories and drift in Intersight.** Fix servers that drift from their policies.
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** The licensing page doesn't list drift detection by tier; "Essentials or higher" follows from server profiles being in Essentials. Validate "Track advisories and drift in Intersight. Fix servers that drift from their policies." was rewritten into the Re-validate form.

## cisco-unified-cm.md
- **Platform:** Unified CM Detailed Audit Logging, plus Webex Cloud-Connected UC Certificate Management.
- **Evidence:**
  - https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/admin/15/adminGd/cucm_b_administration-guide-15/cucm_b_test-adminguide_chapter_010100.html (Cisco Unified Serviceability > Tools > Audit Log Configuration; "Detailed audit logging is an optional feature that logs additional configuration modifications"; off by default)
  - https://help.webex.com/en-us/article/np48a3j/Certificate-Management-in-Webex-Cloud-Connected-UC (Services > Connected UC > Certificate Management; expired and expiring certificates; email notices 30 to 365 days before expiry)
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: turn on Unified CM Detailed Audit Logging.** Cisco Unified Serviceability > Tools > Audit Log Configuration: Detailed Audit Logging (off by default) records added, updated and deleted items with the changed values. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Watch certificate expiry across clusters (Webex Cloud-Connected UC).** Services > Connected UC > Certificate Management: expired and expiring certificates for Unified CM, IM and Presence, Unity Connection and Emergency Responder; email notices 30–365 days before expiry.
  - **Re-baseline after each SU or major release.** Check the release notes and the security guide for new or changed defaults; re-export the dial plan and service parameters as the new baseline.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes every user or device allowed international or premium calls.
  - **Re-validate the security posture on a schedule (Bulk Administration, Cloud-Connected UC).** Re-export the dial plan and service parameters and compare with the baseline; clear Certificate Management alerts; set and record a target; track the trend.
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** No Cisco central configuration-drift platform for Unified CM was found. The Cloud-Connected UC overview lists analytics, troubleshooting and certificates, not configuration compliance, and Cisco IQ's collaboration coverage isn't documented. So the platform line is Unified CM's own cluster-wide audit log. The audit log page says the remote syslog "Server Name" field applies to IM and Presence only, so the line names no forwarding method; Validate already sends audit logs to the SIEM.

## cisco-video-devices.md
- **Platform:** Control Hub configuration defaults (organisation and location).
- **Evidence:**
  - https://help.webex.com/en-us/article/n5pqqcm (Devices > Settings > Configuration Defaults; location defaults; new devices inherit them; device overrides location overrides organisation; Control Hub marks values that differ from defaults; templates are one-time; RoomOS 11.1+; a Default value changes when the device default changes in a software update)
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: set Control Hub configuration defaults.** Devices > Settings > Configuration Defaults, and per location; new devices inherit them; device settings override location and organisation, and Control Hub marks values that differ from defaults. Cloud-registered or Edge for Devices with Control Hub-managed configurations. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Re-baseline after each RoomOS release.** Settings left on Default follow the device default, which can change in a software update; check the release notes and update the defaults.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes every device-level override.
  - **Re-validate the security posture on a schedule (Control Hub).** Review devices with values that differ from defaults and re-apply templates; set and record a target; track the trend.
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** Control Hub flags values that differ from the defaults, but nothing confirms it reverts changes made locally on the device. The line says only that it marks them.

## cisco-web-appliance.md
- **Platform:** Secure Email and Web Manager Centralized Configuration Manager.
- **Evidence:**
  - https://www.cisco.com/c/en/us/td/docs/security/security_management/sma/sma16-5/user_guide/b_sma_admin_guide_16_5/b_SMA_Admin_Guide_12_0_chapter_010111.html (Management Appliance > Centralized Services > Web > Centralized Configuration Manager; Web > Utilities > Configuration Masters; publishing "overwrites existing policy information"; Publish History; network, DNS, WCCP, certificates and proxy mode are per appliance; no diff tool)
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: deploy Secure Email and Web Manager Centralized Configuration Manager.** Management Appliance > Centralized Services > Web > Centralized Configuration Manager; keep policy in Configuration Masters (Web > Utilities > Configuration Masters) and republish to overwrite local policy changes; Web > Utilities > Publish History records each publish, result and user. Network, DNS, WCCP, certificates and proxy mode stay per appliance. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Re-baseline after each AsyncOS upgrade.** Check the release notes for new or changed defaults; update the Configuration Master and the baseline.
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes every bypass and decryption pass-through entry.
  - **Re-validate the security posture on a schedule (Secure Email and Web Manager).** Republish the Configuration Masters, check Web Appliance Status and Publish History for mismatches, and diff per-appliance settings against the baseline; set and record a target; track the trend.
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** The existing Drift line says "Primary Configuration", but the 16.5 page uses only "Configuration Master". I left the existing line unchanged under the editing rules, so the user should fix that wording. The manager has no configuration diff, so drift between publishes needs the existing manual diff.

## cisco-webex-calling.md
- **Platform:** Control Hub admin activities.
- **Evidence:**
  - Control Hub admin activities (shared)
  - Local Gateway Config Validation (shared)
- **Lines added (new text):**
  - `### Drift and posture`
  - **Watch for drift from a central platform: use Control Hub admin activities.** Management > Security > Audit, Admin activities: each change with the admin, IP address and resource; kept one year; CSV export or the admin audit event APIs for your SIEM. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
  - **Validate Local Gateway configuration after every change (Control Hub).** Config Validation on each enrolled gateway; see [calling edge](cisco-calling-edge.html).
  - **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes every user or location allowed international or premium calls.
  - **Re-validate the security posture on a schedule (Control Hub).** Re-check organisation and location outgoing call permissions against the baseline and review admin activities; set and record a target; track the trend.
- **Moved:** none. The existing Drift lines stay in place under the renamed heading.
- **Uncertain or omitted:** The Control Hub Pro Pack features page lists no admin-audit or configuration-posture feature. It adds sign-in "Authentication activities", which the existing SIEM line already covers, so the Pro Pack isn't named. The Control Hub Alerts center documents no admin-change rule type, so the page has no alert-rule line.
