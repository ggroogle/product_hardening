---
title: Prisma Access
vendor: paloalto
practice: networking
order: 8
---

Prisma Access managed from Strata Cloud Manager (Panorama-managed differences noted): tenant admin, mobile users (GlobalProtect, Prisma Agent, explicit proxy), remote networks, service connections, policy, ZTNA Connector and logging.

::: warning
**GlobalProtect app 6.0 and 6.1 are past end of life (31 Dec 2025).** Extensions for 6.0 in FIPS-CC mode and 6.1 on iOS, Android and ChromeOS end 31 Dec 2026.
:::

## Discover

::: checklist
- **Record the tenant's versions.** `Configuration > NGFW and Prisma Access > Overview > General Information` (Prisma Access scope): Prisma Access Version, PAN-OS dataplane version, Release Type, Applications & Threat content. Panorama-managed: `Panorama > Cloud Services > Configuration > Service Setup`, which adds Cloud Services plugin and active GlobalProtect app versions.
- **Track the GlobalProtect app versions on endpoints.** Log Viewer, GlobalProtect logs: GlobalProtect Client Version and Endpoint OS Version. ([End-of-life hardware and software review](discover-end-of-life.html))
- **Scan what Prisma Access exposes on your behalf.** Portal and gateway addresses, remote network and service connection tunnel endpoints in your external scan scope ([Attack surface and asset discovery](discover-attack-surface.html)).
:::

## Prioritise

::: checklist
- **Subscribe to advisories for Prisma Access, Prisma Access Agent and GlobalProtect App.** [RSS feed](https://security.paloaltonetworks.com/rss.xml) into your ticketing tool, or email via Customer Support Portal preferences. Prisma Access upgrade emails: Strata Cloud Manager notification profile.
- **Check each PAN-OS advisory's Prisma Access row the same day.** Match against your dataplane version; record a decision and owner. ([Rapid Exposure Assessment](prioritise-rapid-exposure.html); [Current threats](current-threats-paloalto.html#networking))
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Strata Cloud Manager to manage Prisma Access upgrades (Prisma Access licence).** Palo Alto Networks upgrades the infrastructure and dataplane; in Strata Cloud Manager you set upgrade preferences and alerts (`Configuration > Prisma Access Upgrades`), pick the active GlobalProtect app version (`Configuration > NGFW and Prisma Access`, scope Prisma Access > Mobile Users: GlobalProtect Setup > GlobalProtect App > Global App Settings) and how users get it (Upgrade GlobalProtect App in each App Settings); Panorama-managed: Cloud Services plugin, `Panorama > Cloud Services > Configuration > Service Setup` > Activate new GlobalProtect App version. See [Network firmware and appliance updates](patch-network-firmware.html).
- **Patch exploited flaws in hours, not weeks.** CVE and PSIRT fixes are urgent dataplane upgrades, with an aim of 48 hours' notice, sometimes less: let them run; an exception via your account representative leaves you exposed. Meanwhile, apply the advisory's workaround to your Prisma Access config and push it. GlobalProtect app flaws: activate the fixed app version and set Upgrade GlobalProtect App to Allow Transparently (allow `pan-gp-client.s3.dualstack.us-west-2.amazonaws.com`). ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)). [Current threats](current-threats-paloalto.html#networking).
- **Know what you patch.** Palo Alto Networks: infrastructure, PAN-OS updates, availability, log delivery. You: user onboarding and authentication, device management, policy, connectivity, log analysis. Panorama-managed: you also upgrade Panorama and the Cloud Services plugin, and back up Panorama.
- **Set dataplane upgrade preferences for every scheduled upgrade (Strata Cloud Manager).** You're emailed for each. Choose the first locations or Palo Alto Networks will. Window: 4 hours from 10:00 pm compute-region time; only urgent upgrades in July, November and December.
- **Keep the active GlobalProtect app version supported (Prisma Access).** You choose the active version from those hosted. 6.2 EoL 30 Jun 2027; Linux engineering support ends 30 Dec 2026. (E8: patch applications)
- **Panorama-managed: upgrade the Cloud Services plugin when notified.** If a dataplane upgrade needs it, upgrade once the dataplane upgrade completes.
- **Before each dataplane upgrade, confirm your allow lists cover every Mobile Users GlobalProtect address.** Retrieve all active gateway and portal IP addresses and add any missing; urgent CVE upgrades run under a pre-approved emergency change.
- **Panorama-managed: stagger GlobalProtect app updates by user group.** `Network > GlobalProtect > Portals` (Mobile_User_Template) > GlobalProtect_Portal > Agent: clone DEFAULT for a pilot group, Allow Transparently, move it above DEFAULT; Disallow for the rest until the pilot passes. ([Patch and config automation](patch-automation.html))
:::

## Harden

### Admin access

::: checklist
- **Admin SSO with MFA (Common Services Identity Federations).** Verify your domain (DNS TXT record), add the federation under Identity & Access, enforce MFA in the IdP for every Strata Cloud Manager account. (E8: multi-factor authentication)
- **Superuser only for those needing unrestricted access.** Others: Network Administrator, Security Administrator, Auditor, View Only Administrator, or a trimmed clone. (E8: restrict administrative privileges)
- **Check role assignments across every scope.** Permissions add up: a narrow Prisma Access role plus an All Apps & Services role grants both. `Identity & Access > Access Management > Roles`.
- **Limit admins to their folders and deployments (scope management).** Scopes restrict folders, firewalls, Prisma Access deployments and snippets.
- **Minimal roles for service accounts; secrets in a vault.** Roles are optional; add only what the integration uses. A leaked client secret works without MFA.
- **Override Security Check Block Action permission for a few admins only.** Failed blocking best-practice checks stop a push; only this permission allows Ignore Security Check Failures (off by default).
:::

### Configuration

::: checklist
- **Mobile users: SAML with MFA via Cloud Identity Engine.** `GlobalProtect > Infrastructure > User Authentication` (recommended by Palo Alto Networks). Prisma Agent (also documented as Prisma Access Agent) requires Cloud Identity Engine SAML 2.0. (E8: multi-factor authentication)
- **Check device posture (HIP profiles).** `Configuration > NGFW and Prisma Access > Objects > HIP`: disk encryption, anti-malware, patch management, host firewall. Combine into HIP profiles in mobile user security rules.
- **Moving to the Prisma Agent: verify before removing GlobalProtect.** Install in active mode, test, then uninstall GlobalProtect. Rebuild split-tunnel exclusions as matching forwarding profiles.
- **Restrict and inspect explicit proxy (Prisma Access Explicit Proxy).** Limit source IPs with address objects, groups or EDLs. At least one decryption policy and certificate. PAC file: bypass all SAML, Cloud Identity Engine and Authentication Cache Service URLs.
- **IKEv2 and the highest DH group on every tunnel (remote networks and service connections).** Start from the recommended settings for your Branch Device Type; IKEv2 Only Mode where supported. Default DH is group 2. Tunnel monitoring and a secondary tunnel.
- **Security profiles on every allow rule (security profile groups).** Profiles reach a rule only via a group. Built-in best-practice rules cover URL blocking, malicious files and threats. Advanced Threat Prevention, Advanced URL Filtering, Advanced WildFire, Advanced DNS Security where licensed; Enterprise DLP for data loss prevention.
- **Private apps through ZTNA Connector with explicit allow rules.** Denied by default. Rules by user, group and posture. Connectors in the app's subnet; separate connector groups per app; service connections for dynamic-port apps (active FTP, VoIP).
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Strata Cloud Manager Zero Trust Posture Center (Strata Cloud Manager Essentials, included with Prisma Access; Pro adds impact recommendations).** `Insights > Posture > Zero Trust Posture Center`, filtered to Prisma Access: best practice checks on Prisma Access config, re-run every 3 minutes when Strata Cloud Manager manages it, or on each Panorama commit; failed checks raise incidents with remediation steps and a link to the config. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Track the Essential Eight framework in Compliance Center (Strata Cloud Manager Pro).** `Insights > Posture > Compliance Center` covers NGFW and Prisma Access; failed checks raise incidents. ([Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html))
- **Email the daily Best Practices report to the SASE team (Strata Cloud Manager).** Best Practices dashboard under `Insights > Posture`: share as PDF and schedule delivery; ticket each failed check.
- **Block non-compliant pushes (Strata Cloud Manager Pro security checks).** Set critical best practice checks to Block: the push stops; real-time checks stop the save.
- **Give every posture exception an owner and an expiry date.** Security check exceptions take a name, a reason and an optional ticket number; Compliance Center counts total and expiring exceptions. Remove any without a current owner at each review.
:::

## Validate

::: checklist
- **Logs to your SIEM (Strata Logging Service).** Microsoft Sentinel, syslog over TLS (RFC 5425), HTTPS (Splunk HEC, Google Chronicle). TLS 1.2; receiver must present its full certificate chain.
- **Review every push in Config Version Snapshots.** `Configuration > Operations > Config Version Snapshots`: who edited and pushed; compare any two versions. Kept up to six months or 200 versions.
- **Save a named snapshot of each known-good config.** Roll back by loading it into candidate and pushing, or restore an earlier version in its original push scope.
- **Check Push Status after every push.** Shows result and admin. Broken push: revert to the last running config.
- **Confirm mobile users sign in through SAML.** Log Viewer: successful Cloud Identity Engine logins after any authentication change.
- **Quarterly: review admin roles, service accounts, scopes and identity federations.** (E8: restrict administrative privileges)
- **Re-validate the security posture on a schedule (Strata Cloud Manager Zero Trust Posture Center).** Re-check the Prisma Access pass rate for each Zero Trust pillar, the open posture incidents and Policy Optimizer's over-permissive rules (Strata Cloud Manager Pro); set and record a target; track the trend against the industry average.
- **After each upgrade, prove the fixed release is running.** `Configuration > Prisma Access Upgrades > Upgrade Status by Tenants` = Success; General Information shows the PAN-OS version from the advisory's Prisma Access row.
- **Confirm mobile users run the fixed app.** Log Viewer, GlobalProtect logs: GlobalProtect Client Version at or above the fixed release. ([Vulnerability management as a service](validate-vmaas.html))
:::

::: sources
**Sources:** [Prisma Access Infrastructure Management](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-overview/prisma-access-infrastructure-management) · [Prisma Access Dataplane Upgrades](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/upgrade-your-prisma-access-dataplane) · [End-of-Life Summary](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary) · [About Roles and Permissions Through Common Services](https://docs.paloaltonetworks.com/common-services/identity-and-access-access-management/manage-identity-and-access/about-roles-and-permissions) · [System Settings: Scope Management](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/system-settings/system-settings-scope-management) · [Configure Third-Party Identity Provider Integration with Microsoft Entra ID](https://docs.paloaltonetworks.com/content/techdocs/en_US/common-services/identity-and-access-access-management/manage-third-party-identity-provider-integrations/configure-entra-id-saml-integration.html) · [Configure Mobile Users using Cloud Identity Engine (Recommended)](https://docs.paloaltonetworks.com/prisma-access/integration/microsoft-integrations-with-prisma-access/azure-ad-saml-authentication-for-mobile-user-deployments/configure-mobile-users-using-cloud-identity-engine) · [Set Up GlobalProtect Mobile Users](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-mobile-users/mobile-users-globalprotect/set-up-globalprotect-mobile-users) · [Migrate from GlobalProtect to Prisma Agent](https://docs.paloaltonetworks.com/prisma-agent/administration/migrate-gp-to-paa) · [Add a HIP Object (Strata Cloud Manager)](https://docs.paloaltonetworks.com/network-security/security-policy/administration/objects/hip-objects/add-a-hip-object-cm) · [Explicit Proxy Best Practices](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-mobile-users/mobile-users-explicit-proxy/explicit-proxy-best-practices) · [Connect a Remote Network Site to Prisma Access](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-remote-networks/connect-a-remote-network-site-to-prisma-access) · [Define IKE Crypto Profiles (Strata Cloud Manager)](https://docs.paloaltonetworks.com/network-security/ipsec-vpn/administration/set-up-site-to-site-vpn/define-cryptographic-profiles/define-ike-crypto-profiles-prisma-access-cloud-management) · [ZTNA Connector in Prisma Access](https://docs.paloaltonetworks.com/prisma-access/administration/ztna-connector-in-prisma-access) · [All Available Apps and Services](https://docs.paloaltonetworks.com/prisma-access/activation-and-onboarding/your-prisma-access-license/all-available-apps-and-services) · [Advanced DNS Security License Options](https://docs.paloaltonetworks.com/dns-security/activation-and-onboarding/dns-security-license-options) · [Log Forwarding from Strata Logging Service](https://docs.paloaltonetworks.com/strata-logging-service/administration/forward-logs) · [Configuration: Push Config](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/operations/push-config) · [Configuration: Push Status](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/operations/push-status) · [Configuration: Config Version Snapshots](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/configuration-scm/operations/config-snapshot) · [Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) (ASD) · [View Prisma Access Software Versions](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/view-prisma-access-software-versions) · [Use the Prisma Access App to Get Upgrade Alerts and Updates](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/use-the-prisma-access-app-to-get-upgrade-alerts-and-updates) · [Stagger GlobalProtect App Updates](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-mobile-users/mobile-users-globalprotect/globalprotect-app-upgrades/stagger-globalprotect-app-updates-panorama) · [GlobalProtect Log Fields](https://docs.paloaltonetworks.com/ngfw/administration/monitoring/use-syslog-for-monitoring/syslog-field-descriptions/globalprotect-log-fields) · [Palo Alto Networks Security Advisories](https://security.paloaltonetworks.com/) · [Security advisories RSS feed](https://security.paloaltonetworks.com/rss.xml) · [Insights: Compliance Center](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/compliance-center) · [Built-In Best Practices in Strata Cloud Manager](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/overview/built-in-best-practices) · [GlobalProtect log fields (Strata Logging Service)](https://docs.paloaltonetworks.com/strata-logging-service/log-reference/network-logs/network-globalprotect-log) · [ASD: ISM (December 2026), Guidelines for system management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Select the Active GlobalProtect App Version for Prisma Access](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-mobile-users/mobile-users-globalprotect/globalprotect-app-upgrades/select-the-active-globalprotect-app-version-for-prisma-access) · [Allow Users to Upgrade the GlobalProtect App](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-mobile-users/mobile-users-globalprotect/globalprotect-app-upgrades/allow-users-to-upgrade-the-globalprotect-app) · [Insights: Zero Trust Posture Center](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/zero-trust-posture-center) · [Security Posture Settings](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/configuration-scm/security-posture/security-posture-settings) · [Custom Posture Check Management (exceptions)](https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/manage-incidents/incident-settings-framework/custom-posture-check) · [Strata Cloud Manager Licenses](https://docs.paloaltonetworks.com/strata-cloud-manager/activation-and-onboarding/strata-cloud-manager-licenses-and-support) · [Policy Optimizer](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/configuration-scm/security-posture/policy-optimizer)
:::
