---
title: Cortex XDR and Cortex XSIAM
vendor: paloalto
practice: security
order: 32
---

The Cortex XDR agent, its endpoint prevention profiles and the Cortex XDR or XSIAM tenant. XSIAM includes the agent and the same profiles (Enterprise and Premium tiers), plus SIEM data collection and playbooks. Agent settings apply to both; automation settings to XSIAM and any Cortex tenant running playbooks.

::: warning
**Older agents are out of support.** Standard releases: 9 months; Critical Environment (CE): 24 months. 9.1 (standard) EoL 22 Nov 2026; 9.2 EoL 28 Feb 2027. Supported at Dec 2026: 9.4, 9.3, 9.2, 9.1-CE, 8.7-CE, and 7.9.103-CE (Windows 7 and Server 2008 R2 only). Check the end-of-life summary for current dates.
:::

## Discover

::: checklist
- **Keep a live agent inventory.** `Inventory > Endpoints > All Endpoints`: add the Agent Version, Operational Status and Last upgrade status columns; filter by OS.
- **Group agents by release.** Dynamic endpoint groups on agent version (`Inventory > Endpoints > Groups > +Add Group`), one per unsupported or soon-unsupported release; Export group to TSV for owners. ([End-of-life hardware and software review](discover-end-of-life.html))
- **List every tenant and Broker VM.** Tenants in Cortex Gateway (Account Admin); Broker VMs in `Settings > Configurations > Data Broker > Broker VMs`.
- **Tag internet-facing and critical servers (endpoint tags).** Use the tags in endpoint groups to rank and target fixes.
:::

## Prioritise

::: checklist
- **Subscribe to advisories for Cortex XDR Agent, Cortex XDR, Cortex XDR Broker VM and Cortex XSIAM.** [RSS feed](https://security.paloaltonetworks.com/rss.xml) into your ticketing tool, or email via Customer Support Portal preferences. Note whether the fix is an agent release or a content update.
- **Match each new advisory against the agent inventory the same day.** Affected versions per OS; record a decision and owner. ([Rapid Exposure Assessment](prioritise-rapid-exposure.html); [Current threats](current-threats-paloalto.html#cybersecurity))
- **Rank endpoint vulnerabilities (Host Insights add-on).** `Inventory > Endpoints > Host Insights > Vulnerability Assessment`: View affected endpoints per CVE. Needs Host Inventory Data Collection on. ([Vulnerability scanning and pen testing](prioritise-vuln-scanning.html))
:::

## Patch

::: checklist
- **Keep every agent on a supported release (Cortex XDR agent).** Check the Version column in `Inventory > Endpoints > All Endpoints` against the end-of-life summary. Unsupported agents get no fixes for their own flaws. (E8: patch applications)
- **Use Critical Environment releases on sensitive servers.** Full content updates, 24 months' support. `Settings > Configurations > General > Agent Configurations > Critical Environment Versions`.
- **Turn on Agent Auto-Upgrade in the Agent Settings profile (off by default).** Automatic Upgrade Scope, e.g. One release before the latest one; Delayed rollout of 7 to 45 days for production. Not supported for non-persistent VDI and temporary sessions: update golden images yourself.
- **Roll out agent upgrades in phases.** Control group, then 10%, 40%, 80%, 100%. Set Amount of Parallel Upgrades in global agent settings to suit bandwidth.
- **Keep content updates on, including minor content updates.** Released weekly. Use Content Staging on a test group and a short production delay rather than turning updates off.
- **Schedule the tenant upgrade to Cortex XDR 6.x.** Instance and account administrators upgrade now or schedule; manage it in Notification Center. Tenant unavailable during upgrade. Cases and issues replace incidents and alerts: review rules, dashboards and integrations after.
- **Apply fixed agent releases and content updates from advisories promptly.** Some agent fixes ship as content updates. [Current threats](current-threats-paloalto.html#cybersecurity).
- **Map each upgrade ring to an endpoint group.** One Agent Settings profile per ring, assigned to its group by policy rule; Agent Auto-Upgrade Scheduling (days and hours) per ring. ([Patch and config automation](patch-automation.html))
- **Push emergency agent upgrades from the console (E8: security products, 2 weeks; 48 hours at ML3).** Right-click endpoints in All Endpoints > `Endpoint Control > Upgrade Agent Version`, up to 5,000 per action; track in `Investigation & Response > Response > Action Center`.
- **Keep automatic Broker VM upgrades on.** Recommended in Palo Alto's 2026 Broker VM advisory.
:::

## Harden

### Admin access

::: checklist
- **SSO with MFA for every console user (SAML 2.0 identity provider).** `Settings > Configurations > Access Management > Authentication Settings`; MFA and conditional access in the IdP. Force Authentication to re-authenticate at the IdP. (E8: multi-factor authentication)
- **Read-only Default Role for SSO users.** Users without an explicit role or group then can't change security settings. One Customer Support Portal account with 2FA as IdP-outage backup; keep everyone else SSO-only by withholding the Cortex User role in Cortex Gateway.
- **Least-privilege custom roles, not Account Admin or Instance Administrator.** Copy Investigator, Responder or Viewer and trim. Account Admin covers every tenant in the account: a few named people only. (E8: restrict administrative privileges)
- **Live Terminal and high-risk scripts for named responders only.** Live Terminal = None for tier-1. Agent Script Library: Run High-Risk Scripts for senior responders only; Script Configurations for engineers. Live Terminal can be disabled per endpoint; disabling script execution is reversible only by reinstalling the agent.
- **Scope-Based Access Control.** Assign endpoint, asset, and case and issue scopes to users, groups and API keys, then Enable Scope Based Access Control in `Settings > Configurations > General > Server Settings`. Keep some users full-scope for cross-scope cases.
- **Restrict console and API access to approved networks.** `Settings > Configurations > General > Security Settings`: Approved IP Ranges (including the API option), User Login Expiration (1 to 24 hours) with inactivity logout, Deactivate Inactive User, Same-Site Cookie Policy = Strict.
- **API keys: Advanced security level, least-privilege role, expiry.** Advanced keys use a nonce and timestamp against replay. Enable Expiration Date, scope the key, role with Credentials = None unless it must read the credential store. Delete unused keys.
:::

### Configuration

::: checklist
- **Replace the default uninstall password (global agent settings).** Default is `Password1`; it also guards Cytool tampering. 15+ characters in `Settings > Configurations > General > Agent Configurations`; override per Agent Settings profile where needed.
- **XDR Agent Tampering Protection on; Anti Tampering Protection = Block.** Agent Settings profile (Windows: service, process, pipe, file, registry); malware profile Anti Tampering Protection = Block; assign both to the same endpoints. Linux: turn on each protection type separately.
- **Every malware profile module = Block.** Including Global Behavioral Threat Protection Rules, Ransomware Protection, Credential Gathering Protection, Anti Webshell Protection and file examination modules. Pilot on a test group; Cortex flags profiles weaker than recommended as risky.
- **Exploit protection = Block.** Browser Exploits Protection, Logical Exploits Protection, Known Vulnerable Processes Protection, Operating System Exploit Protection. Test Exploit Protection for Additional Processes with your apps before blocking.
- **Block execution from removable media, optical drives and untrusted network locations (restrictions profile).** Removable Media Files, Optical Drive Files, Network Location Files = Block, with an allow list for trusted shares. Complements, doesn't replace, application control. (E8: application control)
- **Narrowest exception for false positives.** IOC/BIOC exception or a Disable Prevention rule for one file or process, not modules on Report. Disable Injection and Prevention rules last at most 48 hours. Review `Settings > Exception Configuration` regularly.
- **Limit who can create automation rules and edit playbooks (Cortex XSIAM).** Rules run as "system" with full scope regardless of author. Full-access users only; turn off Owners can Share objects they created (`Settings > Configurations > Access Management > Objects`) for central control of sharing.
:::

### Drift checks

::: checklist
- **Baseline prevention profiles and check them at each review.** `Inventory > Endpoints > Policy Management > Prevention > Profiles`: Export Profile to version control; View policy Rules to confirm every group gets the approved profile. ([Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html))
:::

## Validate

::: checklist
- **Weekly: check agent Operational Status.** Add the column in All Endpoints; fix Partially protected or Unprotected (modules such as behavioural threat or malware protection not running). Watch for Connection Lost.
- **Find devices with no agent.** Define internal IP ranges and domains in `Inventory > Assets > Network Configuration`. Compare assets, CMDB and firewall logs against All Endpoints; install the agent where missing. (E8: patch applications, automated asset discovery)
- **Turn on the Analytics Engine and Identity Analytics.** `Settings > Configurations > Cortex XDR - Analytics` > Enable; first baseline up to three hours. Set up the Cloud Identity Engine in the tenant's region first; Identity Analytics rules need it.
- **Ingest firewall, identity and cloud logs (Data Collection add-on).** NGFWs and Panorama via `Settings > Data Sources & Integrations`; plus Microsoft Entra ID, Okta, Active Directory and cloud audit logs. On a Strata Logging Service integration, migrate devices before that licence expires.
- **Alert when a data source goes quiet.** Ingestion health issues in `Settings > Health Issues`; correlation rule on the `metrics_view` dataset, e.g. no firewall logs for 20 minutes.
- **Forward management audit logs to your SIEM.** `Settings > Management Audit Logs`: policy, exception, API key and authentication changes and every Live Terminal command, 365 days. Forward via email, syslog or Slack; alert on profile, exception and role changes. (E8: restrict administrative privileges)
- **Plan retention beyond the defaults.** Ingested data 31 days; cases and issues 186 days. Data Retention add-on or SIEM forwarding for longer.
- **After each ring, prove every agent reached the target release.** All Endpoints: filter by Agent Version and Last upgrade status = Failed; fix the Last upgrade failure reason and push again. A failed upgrade leaves the old version running.
- **Get emailed when tenant upgrades and hotfixes complete.** `Settings > Configurations > General > Notifications > + Add Forwarding Configuration`: Management Audit Logs, Type Tenant Management, Subtype Upgrade Completed and Hotfix Completed. ([MDR and managed SOC](validate-mdr.html))
:::

::: sources
**Sources:** [End-of-Life Summary](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary) · [Guidelines for keeping Cortex XDR agents and content updated](https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/endpoint-protection/guidelines-for-keeping-cortex-xdr-agents-and-content-updated) · [Set a Cortex XDR agent Critical Environment version](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/protect-your-endpoints/endpoint-security/install-and-manage-endpoints/harden-endpoint-security/set-a-cortex-xdr-agent-critical-environment-version) · [Configure global agent settings](https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/set-up-endpoint-protection/configure-global-agent-settings) · [Set up agent settings profiles](https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/set-up-endpoint-protection/set-up-endpoint-profiles-and-exception-rules/set-up-agent-settings-profiles) · [Set up malware prevention profiles](https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/set-up-endpoint-protection/set-up-endpoint-profiles-and-exception-rules/set-up-malware-prevention-profiles) · [Set up exploit prevention profiles](https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/set-up-endpoint-protection/set-up-endpoint-profiles-and-exception-rules/set-up-exploit-prevention-profiles) · [Set up restrictions prevention profiles](https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/set-up-endpoint-protection/set-up-endpoint-profiles-and-exception-rules/set-up-restrictions-prevention-profiles) · [Authenticate users using SSO](https://cortex-docs.paloaltonetworks.com/cortex-xdr/onboard-cortex-xdr/deployment-steps/set-up-authentication/authenticate-users-using-sso) · [Configure security settings](https://cortex-docs.paloaltonetworks.com/cortex-xdr/onboard-cortex-xdr/post-deployment-steps/set-up-your-environment/configure-security-settings) · [Manage user scope](https://cortex-docs.paloaltonetworks.com/cortex-xdr/onboard-cortex-xdr/post-deployment-steps/manage-user-roles-and-access-management/manage-user-scope) · [Manage API keys](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/learn-about-cortex-xsiam/manage-api-keys) · [Live Terminal permissions](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/reference-and-developer-docs/role-based-access-control/investigation-and-response-permissions/response-permissions/live-terminal-permissions) · [Agent Scripts Library permissions](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/reference-and-developer-docs/role-based-access-control/investigation-and-response-permissions/response-permissions/agent-scripts-library-permissions) · [Manage access to playbooks and scripts](https://cortex-docs.paloaltonetworks.com/cortex-xdr/onboard-cortex-xdr/post-deployment-steps/manage-user-roles-and-access-management/manage-access-to-objects/manage-access-to-playbooks-and-scripts) · [Monitor administrative activity](https://cortex-docs.paloaltonetworks.com/cortex-xdr/onboard-cortex-xdr/post-deployment-steps/set-up-your-environment/data-and-log-forwarding/forward-logs-and-data-from-cortex-xdr-to-external-services/monitor-administrative-activity) · [Monitor agent operational status](https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/manage-endpoint-protection/monitor-agent-operational-status) · [Configure XDR Analytics](https://cortex-docs.paloaltonetworks.com/cortex-xdr/onboard-cortex-xdr/deployment-steps/configure-xdr-analytics) · [Ingest data from Next-Generation Firewall](https://cortex-docs.paloaltonetworks.com/cortex-xdr/configure-cortex-xdr/cortex-xdr-data-sources/palo-alto-networks-integrations/next-generation-firewall/ingest-data-from-next-generation-firewall) · [Data ingestion health](https://cortex-docs.paloaltonetworks.com/cortex-xdr/insights-and-tips-cortex-xdr/data-and-platform-administration/data-ingestion-health) · [Data retention (Cortex XSIAM)](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/learn-about-cortex-xsiam/cortex-xsiam-product-licenses/data-retention) · [ASD Essential Eight maturity model](https://www.cyber.gov.au/publication/essential-eight-maturity-model) · [Define endpoint groups](https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/set-up-endpoint-protection/define-endpoint-groups) · [Manage endpoint tags](https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/manage-endpoint-protection/manage-endpoint-tags) · [About the Cortex Gateway](https://cortex-docs.paloaltonetworks.com/gateway-guide/readme) · [Standalone Broker VM](https://cortex-docs.paloaltonetworks.com/cortex-xdr/migrate-to-a-new-broker-vm-image/standalone-broker-vm) · [Palo Alto advisory CVE-2026-0304 (Broker VM automatic upgrades)](https://security.paloaltonetworks.com/CVE-2026-0304) · [Palo Alto Networks Security Advisories](https://security.paloaltonetworks.com/) · [Security advisories RSS feed](https://security.paloaltonetworks.com/rss.xml) · [Vulnerability Assessment](https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/harden-endpoint-security/vulnerability-assessment) · [Cortex XDR agent upgrade and rollout control](https://cortex-docs.paloaltonetworks.com/cortex-xdr/insights-and-tips-cortex-xdr/endpoint-and-cortex-xdr-agent-management/cortex-xdr-agent-upgrade-and-rollout-control) · [Monitor agent upgrade status](https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/manage-endpoint-protection/monitor-agent-upgrade-status) · [Manage endpoint prevention profiles](https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/manage-endpoint-protection/manage-endpoint-prevention-profiles) · [Set up email notifications for tenant updates](https://cortex-docs.paloaltonetworks.com/cortex-xdr/onboard-cortex-xdr/post-deployment-steps/set-up-your-environment/data-and-log-forwarding/forward-logs-and-data-from-cortex-xdr-to-external-services/set-up-email-notifications-for-tenant-updates) · [Manage endpoints](https://cortex-docs.paloaltonetworks.com/cortex-xdr/detect-investigate-and-respond-to-threats/investigate-and-respond-to-cases/investigate-endpoints/manage-endpoints) · [Overview of the Action Center](https://cortex-docs.paloaltonetworks.com/cortex-xdr/detect-investigate-and-respond-to-threats/investigate-and-respond-to-cases/investigate-endpoints/overview-of-the-action-center)
:::
