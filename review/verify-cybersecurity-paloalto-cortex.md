# Verification: cybersecurity-paloalto-cortex.md (Cortex XDR / XSIAM, Cortex Cloud)

Checked 2026-12-12 against live Cortex documentation (cortex-docs.paloaltonetworks.com, Markdown versions), the Palo Alto Networks End-of-Life Summary, security.paloaltonetworks.com (JSON feed for Cortex XDR Agent, Cortex XSIAM, Cortex Cloud) and cyber.gov.au. All 37 cited URLs return 200 and go to the page their titles name.

## Changes

1. **Intro, version note**
   - Old: "tenants still on Cortex XDR 3.x use older paths and terms."
   - New: "tenants not yet upgraded to Cortex XDR 6.x use older paths and terms."
   - Reason: the current upgrade page is "Upgrade to Cortex XDR 6.x" and doesn't name a source version. The new wording is true whatever version a tenant is on.
   - Evidence: https://cortex-docs.paloaltonetworks.com/cortex-xdr/learn-about-cortex-xdr/upgrade-to-cortex-xdr-5.x ; https://cortex-docs.paloaltonetworks.com/upgrade-to-cortex-xdr-6/readme

2. **Agent Auto-Upgrade exclusions (XDR, Patch and lifecycle)**
   - Old: "Auto-upgrade isn't available for VDI, Terminal Server or mobile installs, so reinstall golden images yourself."
   - New: "Auto-upgrade isn't supported for non-persistent VDI and temporary sessions, so update golden images yourself."
   - Reason: the source says "Automatic upgrades are not supported with non-persistent VDI and temporary sessions." It doesn't mention Terminal Server or mobile.
   - Evidence: https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/set-up-endpoint-protection/set-up-endpoint-profiles-and-exception-rules/set-up-agent-settings-profiles

3. **Parallel upgrades limit (XDR, Patch and lifecycle)**
   - Old: "...to suit your bandwidth; it can't exceed 2,000."
   - New: "...to suit your bandwidth."
   - Reason: Palo Alto's own pages disagree. "Configure global agent settings" says the maximum is 2000, but "Guidelines for keeping Cortex XDR agents and content updated" says 500. I removed the number rather than pick one.
   - Evidence: https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/set-up-endpoint-protection/configure-global-agent-settings ; https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/endpoint-protection/guidelines-for-keeping-cortex-xdr-agents-and-content-updated

4. **Tenant upgrade bullet (XDR, Patch and lifecycle)**
   - Old: "Schedule the tenant upgrade from Cortex XDR 3.x.** Administrators can upgrade now or schedule a time in **Notification Center**."
   - New: "Schedule the tenant upgrade to Cortex XDR 6.x.** Instance and account administrators can upgrade now or schedule a time, and manage the schedule in **Notification Center**."
   - Reason: the docs name the target version (6.x), not a source version. The schedule is set from a pop-up and then managed or cancelled in Notification Center. The "tenant unavailable" and "cases and issues replace incidents and alerts" points are confirmed.
   - Evidence: https://cortex-docs.paloaltonetworks.com/upgrade-to-cortex-xdr-6/early-upgrade-with-flexible-scheduling ; https://cortex-docs.paloaltonetworks.com/upgrade-to-cortex-xdr-6/improved-incident-management-workflow-with-cases-and-issues

5. **Advisory patching bullet (XDR, Patch and lifecycle)**
   - Old: "Apply fixed agent releases from Palo Alto Networks security advisories promptly."
   - New: "Apply fixed agent releases and content updates from Palo Alto Networks security advisories promptly. Some Cortex XDR agent fixes are delivered through content updates rather than a new agent release."
   - Reason: the most recent agent-specific advisory (April 2026, local administrator can disable the agent on Windows) is fixed mainly by Content Update 2120. An agent upgrade is only a complementary hardening step. Advice that only mentions agent releases would miss that. No CVE ID added.
   - Evidence: https://security.paloaltonetworks.com/json/?product=Cortex+XDR+Agent (advisory CVE-2026-0232, published 2026-04-08)

6. **Uninstall password scope (XDR, Harden)**
   - Old: "The built-in default is `Password1`, and it protects uninstalling, stopping the agent and protected Cytool commands."
   - New: "The built-in default is `Password1`. It's needed to uninstall the agent and also protects against tampering through Cytool commands."
   - Reason: matches the source wording: required to uninstall, and "also used to protect against tampering attempts using Cytool commands". "Stopping the agent" isn't stated as a separate item. The default `Password1` and the 15-character minimum are confirmed.
   - Evidence: https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/set-up-endpoint-protection/configure-global-agent-settings ; set-up-agent-settings-profiles (above)

7. **Prisma Cloud to Cortex Cloud move (Cortex Cloud intro)**
   - Old: "...by linking tenants and copying their configuration."
   - New: "...by linking tenants and copying their configuration, with both tenants running in parallel during the move."
   - Reason: makes clear that Prisma Cloud tenants still exist during the transition. The Upgrade Helper runs both in parallel and doesn't modify the Prisma Cloud tenant. Prisma Cloud is also still listed as a product on security.paloaltonetworks.com.
   - Evidence: https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/onboard-and-configure/deployment-steps-and-checklist/upgrade-from-prisma-cloud-to-cortex-cloud/about-the-upgrade-helper

8. **Sources line (Cortex Cloud)**: added the press release.
   - Added: [Palo Alto Networks introduces Cortex Cloud](https://www.paloaltonetworks.com/company/press/2025/palo-alto-networks-introduces-cortex-cloud--the-future-of-real-time-cloud-security)
   - Reason: the cited docs don't call Cortex Cloud "the next version of Prisma Cloud". The press release does: "Cortex Cloud, the next version of Prisma Cloud".

9. **Essential Eight compliance caveat (Cortex Cloud, Harden)**
   - Added: "These checks cover your cloud configuration only, not a full Essential Eight maturity assessment."
   - Reason: avoids overstating. Cortex Cloud's ACSC Essential Eight standard assesses onboarded cloud assets, while the E8 maturity model covers the whole environment.
   - Evidence: standards catalog (below) ; https://www.cyber.gov.au/publication/essential-eight-maturity-model

10. **Cloud workload agent types (Cortex Cloud, Harden)**
    - Old: "Use the **Cloud Optimized** agent type on Linux VMs and Kubernetes nodes, or the full **XDR agent** for active prevention. Turn on **XDR Agent Tampering Protection** in the Linux Agent Settings profile..."
    - New: "Use the low-footprint **Cloud Optimized** agent type on Linux VMs and Kubernetes nodes, or the **Standard** agent type for the full set of Cortex XDR agent capabilities. On Standard agents, turn on **XDR Agent Tampering Protection**..."
    - Reason: the agent types are named **Standard** and **Cloud Optimized**. The Cloud Optimized tab in Agent Settings profiles has only Disk Quota (and uses the Standard tab's proxy settings). Agent Security and Uninstall Password aren't documented for Cloud Optimized agents, so the tamper-protection step applies to Standard agents.
    - Evidence: https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/endpoint-security/install-and-manage-endpoints ; set-up-agent-settings-profiles ("Settings by agent type")

11. **Forwarding destinations (Cortex Cloud, Monitor)**
    - Old: "...Add Forwarding Configuration** with Splunk, syslog, Amazon S3, Amazon SQS, AWS Security Hub or a webhook."
    - New: "...Add Forwarding Configuration**. Issues can go to Splunk, syslog, Amazon S3, Amazon SQS, AWS Security Hub or a webhook; management audit logs can go to syslog or email."
    - Reason: the source says "Only issues and cases can be forwarded to Slack, Splunk, Amazon SQS, Amazon S3, or Webhook. Only issues can be forwarded to AWS Security Hub." Logs go to email or syslog. The bullet title promises audit-log forwarding to a SIEM.
    - Evidence: https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/onboard-and-configure/post-deployment-steps/set-up-your-environment/data-and-log-forwarding/forward-logs-and-data-from-cortex-cloud-to-external-services/configure-notification-forwarding ; https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/insights-and-tips-cortex-cloud/data-and-platform-administration/audit-logs

12. **Sources line (XDR)**: added the page that supports the audit-log bullet.
    - Added: [Monitor administrative activity](https://cortex-docs.paloaltonetworks.com/cortex-xdr/onboard-cortex-xdr/post-deployment-steps/set-up-your-environment/data-and-log-forwarding/forward-logs-and-data-from-cortex-xdr-to-external-services/monitor-administrative-activity)
    - Reason: the XDR "Forward management audit logs" bullet (Settings > Management Audit Logs, 365 days, email/syslog/Slack, Live Terminal command history) had no XDR source. This page confirms all of it.

## Confirmed claims (no change)

- Agent EoL (EoL Summary, "Traps, ESM and Cortex XDR agent"): 9.1 EoL 22 Nov 2026; 9.2 EoL 28 Feb 2027; 9.4 (to 22 Aug 2027), 9.3 (to 16 May 2027), 9.2, 9.1 CE (to 22 Jun 2028), 8.7 CE (to 2 Jul 2027) and 7.9.103 CE (to 31 Dec 2027, Win 7/2008 R2 only) are the supported releases as at Dec 2026.
- Standard releases are supported for 9 months and CE for 24 months; CE gets full content updates; menu path Settings > Configurations > General > Agent Configurations > Critical Environment Versions (CE page).
- Agent Auto-Upgrade is disabled by default; scope options include "One release before the latest one"; Delayed rollout is 7–45 days.
- Phased rollout example is control group, then 10%, 40%, 80%, 100%; content is released weekly; Staging Content and delays of up to 30 days; "Enable minor content version updates"; the warning that disabling or delaying content "may affect the security level" is quoted from the source.
- Uninstall password must be 15+ characters and can be overridden per Agent Settings profile.
- XDR Agent Tampering Protection: Windows service, process, pipe, file and registry protection; must be paired with the malware profile's Anti Tampering Protection set to Block on the same endpoints; Linux has separate toggles.
- Malware module names (Global Behavioral Threat Protection Rules, Ransomware, Credential Gathering, Anti Webshell, Anti Tampering) and the Risky-profile flag; exploit module names; restrictions profile Removable Media, Optical Drive and Network Location Files with trusted-location allow list.
- Disable Prevention rules; Disable Injection and Prevention rules max 48 hours; Settings > Exception Configuration.
- SSO: SAML 2.0 at Settings > Configurations > Access Management > Authentication Settings; Force Authentication; Default Role "strongly recommended" minimal read-only; keep a CSP backup user and don't assign the Cortex User role to SSO-only users (Set up authentication / Cortex Gateway guide).
- Predefined roles include Investigator, Responder and Viewer; Account Admin covers all tenants in the account; Instance Administrator is per tenant.
- Cortex Cloud predefined roles include Viewer, Developer, AppSec Admin, CLI Read Only Role and Security Admin; the CLI Role has Credentials set to None.
- Live Terminal None/View-Edit (tier-1 example: None); Agent Script Library Run High-Risk Scripts and Script Configurations sub-permissions; disabling script execution per endpoint is irreversible without reinstalling the agent.
- SBAC: Enable Scope Based Access Control under Settings > Configurations > General > Server Settings, off by default; assign scopes first; keep users with full access for cross-scope cases; automation rules run with full system scope; Cortex Cloud SBAC limits compliance profiles, results and reports to scoped asset groups.
- Security Settings: Approved IP Ranges (with API option), User Login Expiration 1–24 h with inactivity logout, Deactivate Inactive User, Same-Site Cookie Policy Strict (recommended).
- API keys: Advanced uses nonce and timestamp against replay; Enable Expiration Date; Credentials permission; Cortex Cloud path Settings > Configurations > Integrations > API Keys.
- Objects setting "Owners can Share objects they created" under Settings > Configurations > Access Management > Objects.
- Operational Status values (Partially protected / Unprotected) and meanings; Network Configuration under Inventory > Assets.
- Analytics: Settings > Configurations > Cortex XDR - Analytics > Enable, baseline up to three hours; Cloud Identity Engine must be in the same region, gives read-only directory access, and is required for Identity Analytics detection rules.
- NGFW ingestion needs the Data Collection add-on; Strata Logging Service integrations must be migrated before that licence expires (Migrate Devices).
- Ingestion health under Settings > Health Issues; `metrics_view` correlation rule example "no logs from the firewall for 20 minutes".
- Retention: ingested data 31 days, cases and issues 186 days, audit logs 365 days, forensic data 365 days (XSIAM, XDR and Cortex Cloud data-retention pages).
- Licences: Cortex XDR Pro EP / EP Cloud / ONE (Pro + Agentic Endpoint Security); XSIAM NG-SIEM / Enterprise (adds XDR agent) / Premium (adds cloud posture, runtime, threat intel); Enterprise Plus legacy note; Host Insights included in XSIAM Enterprise and Premium; ITDR, Forensics, Host Insights and Data Retention listed as XDR and Cortex Cloud add-ons; Cortex XDR Prevent has no Pro detection/response or third-party data collection, and no ingested data retention; licences are under Settings > Cortex License.
- Cortex Cloud Posture Management / Runtime Security: annual subscription by protected workload, 90-day average usage; contents (CSPM, CIEM, DSPM, AI-SPM, KSPM, ASM; CWP, CDR, WAAS).
- Cortex Cloud is "the next version of Prisma Cloud" (press release); move at your own pace; copy global, CSPM, CWP and Application Security configs; convert migrated custom rules to XQL; migrate CLI workflows.
- Legacy XDR Automation menu for Prisma-migrated tenants is read-only, with a recommendation to move to Investigation & Response > Automation > Automation Rules; rule creation needs Scripts and Playbooks with Edit Public Playbooks; only the first matching rule runs.
- Standards catalog includes ACSC Essential Eight (and Levels 1–3), ISM, ISM 2026, ISM Latest, APRA CPS 234 and AESCSF; assessment profiles at Posture Management > Compliance > Assessment Profiles with scheduled emailed reports.
- AWS onboarding: base role uses AWS-managed ReadOnlyAccess and SecurityAudit; Automation and log collection are opt-in; STS AssumeRole with sts:ExternalId; OIDC federation for audit logs; no static IAM keys; connector health warnings for missing permissions; org/OU scope via CloudFormation; Azure tenant/management group scope with ARM or Terraform.
- Kubernetes Connector has an Auto Upgrade option; issue syncing to Jira/ServiceNow via content pack, instance, sync profile and automation rule.
- Essential Eight mappings: patch applications covers "security products" and fortnightly automated asset discovery; restrict administrative privileges includes central logging of privileged access and account/group management events; MFA and application control mappings are reasonable as worded.
- Advisories: no advisory currently open against Cortex XSIAM or Cortex Cloud (only the Oct 2026 PHP bulletin, listed as not affected). Recent Cortex XDR Agent advisories (Mar/Apr 2026, local admin can disable agent) affect 9.0/8.9/CE lines. They are fixed by Content Update 2120 and later releases, which is consistent with "keep supported release + keep content updates on" (see change 5).
