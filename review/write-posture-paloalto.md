# Long-term posture and drift controls: Palo Alto pages

Date: 15 December 2026.

Scope: the 7 `guide/content/products/paloalto-*.md` pages. I edited only `## Harden`, `## Validate` and the `::: sources` block. A script made the edits: moved lines were copied exactly, and their baselines links were kept, as on the Microsoft pages. I didn't run build.py. Backups of the pre-edit files are in the session scratchpad.

Every page already had a `### Drift checks` block as the last Harden sub-group. On each page it is renamed `### Drift and posture` and opens with the platform control. Existing drift lines follow it unchanged, then any new controls. Each page has exactly one `Re-validate the security posture on a schedule (<Tool>)` line in `## Validate`.

## Fetch method

- **PAN-OS, Panorama, Strata Cloud Manager (SCM), Prisma Access and Prisma SD-WAN:**
  - Fetched from docs.paloaltonetworks.com with curl, and the text was extracted.
  - URLs were found through the site's `sitemap.xml`.
  - SCM pages were updated 7 to 9 December 2026; Built-In Best Practices was updated 29 October 2026.
- **Cortex XDR and Cortex Cloud:**
  - These docs are no longer on docs.paloaltonetworks.com. They live on cortex-docs.paloaltonetworks.com, which the existing page sources already use.
  - Fetched as Markdown by adding `.md` to each URL; topics were found through the site's `llms.txt` indexes.
  - I used the site's GitBook "ask" endpoint only to find pages. Every claim was then checked on the page itself.

## Shared evidence (Strata Cloud Manager)

| Claim | Evidence |
|---|---|
| Zero Trust Posture Center (ZTPC):<br>- Location: `Insights > Posture > Zero Trust Posture Center`.<br>- Checks: Best Practice Checks, Policy Analyzer, Policy Optimizer and Config Cleanup.<br>- Licence: SCM Essentials gives "best practices with the ability to create exceptions"; Current Impact & Recommendations needs Pro.<br>- Data: telemetry once a day, the CloudConnector plugin on each Panorama commit, SCM config every 3 minutes.<br>- Panorama-managed deployments need CloudConnector 3.0.0.<br>- Failed checks raise incidents with a remediation playbook and evidence, including the UI path.<br>- The score compares against the industry average. | https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/zero-trust-posture-center (updated 9 Dec 2026) |
| The old AIOps "Best Practices for NGFWs" URL now lands on ZTPC, so ZTPC is the current home of the Best Practice Assessment. | https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/best-practices-in-ngfw/best-practices (redirect) |
| Licence table (Essentials / Essentials + SLS / Pro):<br>- Best Practices in ZTPC and predefined check exceptions: Yes / Yes / Yes.<br>- Compliance Center, Policy Optimizer (ML), Config Cleanup, Custom Posture Checks and "Security Posture Custom Configuration Settings": Pro only.<br>- Essentials is "free with the purchase of NGFW and Prisma Access".<br>- AIOps for NGFW Premium went end-of-sale on 8 May 2025 and was migrated to SCM Pro. | https://docs.paloaltonetworks.com/strata-cloud-manager/activation-and-onboarding/strata-cloud-manager-licenses-and-support ; https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/about |
| Built-in best practice checks cover:<br>- rulebase and security rules<br>- security profiles<br>- decryption<br>- DoS<br>- zone and zone protection<br>- Device Setup (management interface, authentication, logging, password complexity)<br>- authentication profile<br>- **GlobalProtect Portal and GlobalProtect Gateway**<br>- log forwarding profile<br>- SSL/TLS service profile<br><br>The Best Practices dashboard gives daily reports, which can be shared as a PDF and scheduled to an inbox. | https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/overview/built-in-best-practices |
| Security checks can be set to Alert (the default) or Block:<br>- Block prevents commit or push in SCM.<br>- Real-time checks prevent even saving.<br>- On Panorama, Block prevents commit but not saving to the candidate config, and needs the CloudConnector plugin.<br>- Block has no effect on PAN-OS web UI, API or CLI management.<br><br>A Security Check Exception takes a name, a reason, conditions and an optional Ticket Number. Settings have moved to `Incidents > Settings`. | https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/configuration-scm/security-posture/security-posture-settings (9 Dec 2026) |
| Compliance Center shows "Exceptions — Both total and expiring exceptions". The Essential Eight is in the Compliance Marketplace. | https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/compliance-center |
| Security posture assessments consider only the default virtual system (vsys1). | https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/security-posture |

## paloalto-ngfw.md

- **Platform:** SCM Zero Trust Posture Center (SCM Essentials or Pro). Evidence: ZTPC page; Built-In Best Practices; AIOps security posture page (vsys1 only).
- **Moved** from `### Drift checks`: *Track the Essential Eight framework in Compliance Center (Strata Cloud Manager Pro).*
- **Added:**
  - **Block non-compliant changes before they land (Strata Cloud Manager Pro security checks).** Source: Security Posture Settings.
  - **Remove local overrides with Panorama templates (Panorama device management licence).** Force Template Values "overrides all local settings with objects defined in the templates… disabled by default… check for overridden values… to ensure your commit does not result in any unexpected network outages". Source: https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-commit-operations
  - **Give every posture exception an owner and an expiry date.**
- **Validate, rewritten:** *Run the Best Practice Assessment regularly (Strata Cloud Manager)* became **Re-validate the security posture on a schedule (Strata Cloud Manager Zero Trust Posture Center)**.
  - Cadence: the report is generated daily (Built-In Best Practices), and the review target is "set and record".
  - The "after each PAN-OS upgrade" trigger was requested by the task. It isn't a cited timeframe.
- **Not duplicated:**
  - Config-change alerting already exists in Validate (*Alert on admin logins, failed logins and config changes … unscheduled commits*).
  - Config Audit already exists too.
- **Sources added:** ZTPC, Built-In Best Practices, Security Posture Settings, Custom Posture Check Management, SCM Licenses, AIOps Optimize Security Posture, Panorama Commit Operations.

## paloalto-panorama.md

- **Platform:** SCM Zero Trust Posture Center (SCM Essentials or Pro; CloudConnector plugin 3.0.0+ on Panorama). Evidence: the ZTPC page, plus Built-In Best Practices ("assess your Panorama, NGFW, and Panorama Managed Prisma Access security configurations").
- **Moved:**
  - *Check every firewall matches Panorama.*
  - *Track the Essential Eight framework in Compliance Center (Strata Cloud Manager Pro).*
- **Added:**
  - **Block non-compliant Panorama commits (Strata Cloud Manager Pro security checks; CloudConnector plugin).**
  - **Give every posture exception an owner and an expiry date.**
- **Validate:** *Review Strata Cloud Manager audit logs and best practice scores* was split in two:
  - **Review Strata Cloud Manager audit logs.** It keeps the original "Audit Logs in System Settings".
  - **Re-validate the security posture on a schedule (Strata Cloud Manager Zero Trust Posture Center).** It takes the best-practice-score half of the old line, and adds Config Cleanup (Pro; supports Panorama-managed deployments with CloudConnector 3.0.0): https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/configuration-scm/security-posture/config-cleanup
- **Not added:** "lock local overrides". The page already has *Override local config when onboarding firewalls* (Force Template Values) and the sync check.
- **Sources added:** ZTPC, Built-In Best Practices, Security Posture Settings, Custom Posture Check Management, SCM Licenses, Config Cleanup.

## paloalto-globalprotect.md

- **Platform:** SCM Zero Trust Posture Center (SCM Essentials or Pro). Evidence: the Built-In Best Practices list names GlobalProtect Portal, GlobalProtect Gateway, Authentication Profile and SSL/TLS Service Profile.
- **Moved:** *Keep portal and gateway settings in Panorama templates and check they stay in sync.*
- **Added:** **Alert on portal and gateway changes outside change windows (Configuration logs to your SIEM).**
  - The NGFW page already states that `Device > Log Settings` forwards Configuration logs.
  - This page's Validate forwarded only GlobalProtect and System logs.
- **HIP:** the task suggested it, but HIP is already on the page (*Check device posture (Host Information Profile, GlobalProtect subscription)… rechecks posture hourly*), so I didn't repeat it.
- **Validate, added** after the quarterly review line: **Re-validate the security posture on a schedule (Strata Cloud Manager Zero Trust Posture Center).**
  - The existing *Quarterly: review VPN users and portal and gateway config* is mostly an access review, so I kept it and didn't rewrite it.
- **Sources added:** ZTPC, Built-In Best Practices, SCM Licenses.

## paloalto-prisma-access.md

- **Platform:** SCM Zero Trust Posture Center (SCM Essentials, included with Prisma Access; Pro adds impact recommendations). Evidence:
  - The ZTPC page has a Prisma Access filter.
  - The licence page says Essentials is free with Prisma Access, and maps "Prisma Access + SLS" to "Strata Cloud Manager Essentials for Prisma Access".
- **Moved:**
  - *Track the Essential Eight framework in Compliance Center (Strata Cloud Manager Pro).*
  - *Email the daily Best Practices report to the SASE team (Strata Cloud Manager).*
- **Added:**
  - **Block non-compliant pushes (Strata Cloud Manager Pro security checks).** It complements the existing *Override Security Check Block Action permission* line.
  - **Give every posture exception an owner and an expiry date.**
- **Validate, added:** **Re-validate the security posture on a schedule (Strata Cloud Manager Zero Trust Posture Center).** It covers pillar pass rates, open posture incidents and Policy Optimizer.
  - Policy Optimizer needs Pro, runs daily and covers Prisma Access managed by SCM or Panorama: https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/configuration-scm/security-posture/policy-optimizer
- **Sources added:** ZTPC, Built-In Best Practices, Security Posture Settings, Custom Posture Check Management, SCM Licenses, Policy Optimizer.

## paloalto-prisma-sdwan.md

- **Platform:** Strata Cloud Manager Incidents (Prisma SD-WAN). Evidence:
  - The Configuration incident codes include `INC_SDWAN_DEVICESW_INTERFACE_CONFIG_OUTOFSYNC`: "An interface configuration was changed locally through the Device Toolkit… no longer matches the configuration stored in the controller". Its release is 6.3.1 and its sub-category is Device Best Practice & Compliance.
  - The same page lists `INC_SDWAN_SECURITY_POLICY_RULE_INCOMPLETE` (Security Best Practice & Compliance) and the network and priority policy rule conflict incidents (Network Best Practice & Compliance).
  - Source: https://docs.paloaltonetworks.com/prisma-sd-wan/incidents-and-alerts/incident-and-alert-event-codes/event-category-configuration
  - SCM notification profiles deliver email, ServiceNow and webhook notifications immediately; PagerDuty isn't supported: https://docs.paloaltonetworks.com/prisma-sd-wan/incidents-and-alerts/incidents-and-alerts/migrate-to-unified-incidents/uif-key-differences/uif-notifications
  - Tenants with no existing incident configuration ask Prisma SD-WAN Support to enable SCM Incidents: https://docs.paloaltonetworks.com/prisma-sd-wan/incidents-and-alerts/incidents-and-alerts/migrate-to-unified-incidents
- **Moved:** *Snapshot each site's config and compare it with your baseline.*
- **Added:** **Build every new site from a validated site template (Prisma SD-WAN).**
  - Path: `Configuration > Prisma SD-WAN > Profiles and Templates > Site Templates`. Using an existing site as the template is recommended.
  - The template is day-one only, doesn't support FIPS mode or CloudBlades, and needs ION 5.6.x+.
  - Sources: create-a-site-template and the site configuration template overview.
- **Validate, added:** **Re-validate the security posture on a schedule (Strata Cloud Manager Incidents).**
- **Not added:**
  - SCM best-practice and posture checks for SD-WAN. Security Posture Settings lists "Prisma SD-WAN" as a place it can be used, but the check list has no SD-WAN objects, so I didn't claim SD-WAN coverage.
  - Change-window alerting, because Validate already covers the audit log and its export.
- **Sources added:** Configuration incident codes, SCM Incidents for Prisma SD-WAN, SCM Incidents notifications, Site Configuration Template, Create a Site Template.

## paloalto-cortex-xdr.md

- **Platform:** the Cortex XDR console's profile and agent status checks (Cortex XDR). Evidence:
  - Malware prevention profiles: "Risky Profile Status: When setting an action to anything other than the recommended security posture, the platform may flag the profile as Risky." Source: https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/set-up-endpoint-protection/set-up-endpoint-profiles-and-exception-rules/set-up-malware-prevention-profiles
  - Operational Status shows Protected, Partially protected, Unprotected and Local Resource Impact (monitor-agent-operational-status).
  - Management Audit Logs include the types Policy & Profiles, Prevention Policy Rules and Agent Configuration, and forward to email, syslog or Slack (monitor-administrative-activity).
- **Moved:** *Baseline prevention profiles and check them at each review.*
- **Added:** none.
  - Audit-log alerting on profile and exception changes is already in Validate.
  - Exception review is already in `### Configuration` (*Review `Settings > Exception Configuration` regularly*).
- **Validate, added** after the weekly Operational Status line: **Re-validate the security posture on a schedule (Cortex XDR).**
- **Sources:** none added. Both pages were already cited.

## paloalto-cortex-cloud.md

- **Platform:** Cortex Cloud Posture Management CSPM (Cloud Posture Management licence). Evidence:
  - The CSPM licence: understand-license-plans lists "Cloud Posture Management … Cloud Security Posture Management (CSPM)".
  - "Cortex Cloud periodically scans the assets… Each time the assets are scanned, the findings are updated": issues-findings-and-events.
  - The Default Cloud Posture Security Policy is enabled by default and draws on CIS benchmarks and Palo Alto research; policies promote findings to issues: cloud-security-policies.
  - Path `Posture Management → Rules & Policies → Policies → Cloud Security`: create-a-cloud-security-policy.
- **Moved:** *Review the Ignored CVEs, Asset Groups, and Assets policy at each review.*
- **Added:** **Review disabled cloud security rules at each review.**
  - Path: `Posture Management → Rules & Policies → Rules → Cloud Security`. Disabling a rule "temporarily suspend[s]" it and controls asset evaluations.
  - Source: https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/rules-and-policies/cloud-security-rules-and-policies/create-and-manage-cloud-security-rules/enable-or-disable-a-rule
- **Validate, rewritten:** *Monthly: review compliance results and drift.* became **Re-validate the security posture on a schedule (Cortex Cloud compliance assessment profiles).**
  - "Monthly" was removed because no source gives it. STYLE.md says to "set and record a target" instead.
  - Its other content (Compliance Overview dashboard, owners for failing controls, reports as audit evidence) is kept.
- **Sources added:** What is Cortex Cloud Posture Management?, Issues findings and events, Cloud security policies, Enable or disable a rule.

## Uncertain, for a human check

1. **Licence for setting checks to Block.**
   - Security Posture Settings lists SCM Essentials or Pro.
   - The licence table marks "Security Posture Custom Configuration Settings" as Pro only.
   - Changing a predefined check's response probably counts as a custom setting, so the lines say **Strata Cloud Manager Pro**. That's the conservative choice. It may be available on Essentials.
2. **Posture settings menu path.** The posture settings page says both "moved to `Incidents > Settings`" and, further down, "Select Configuration > Posture > Settings". So the Block lines give no menu path.
3. **Exception expiry.** Compliance Center counts "expiring exceptions", but the Security Check Exception form documents only name, reason, conditions and Ticket Number, with no expiry field. The owner and expiry wording is a process control: record them in the reason or ticket.
4. **SD-WAN incident release "6.3.1".** The incident table's release column doesn't say whether this is the ION release or the controller release. The line says "release 6.3.1+".
5. **Cortex XDR "Risky" status.** The doc says a profile "may" be flagged. I found no documented list, report or alert of Risky profiles, so the Validate line has an admin re-check it by hand.
6. **Prisma Access licence wording.** "Strata Cloud Manager Essentials, included with Prisma Access" comes from the licence page's statement and migration table. Prisma Access customers who already had ADEM map to SCM Pro.
7. **Cortex docs domain.** The task said to verify on docs.paloaltonetworks.com, but Cortex docs now live only on cortex-docs.paloaltonetworks.com, so I verified Cortex claims there.
