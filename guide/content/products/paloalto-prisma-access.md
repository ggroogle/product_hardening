---
title: Prisma Access
vendor: paloalto
practice: networking
order: 5
---

Prisma Access managed from Strata Cloud Manager (Panorama-managed differences noted): tenant admin, mobile users (GlobalProtect, Prisma Agent, explicit proxy), remote networks, service connections, policy, ZTNA Connector and logging.

::: warning
**GlobalProtect app 6.0 and 6.1 are past end of life (31 Dec 2025).** Extensions for 6.0 in FIPS-CC mode and 6.1 on iOS, Android and ChromeOS end 31 Dec 2026.
:::

## Patch

::: checklist
- **Know what you patch.** Palo Alto Networks: infrastructure, PAN-OS updates, availability, log delivery. You: user onboarding and authentication, device management, policy, connectivity, log analysis. Panorama-managed: you also upgrade Panorama and the Cloud Services plugin, and back up Panorama.
- **Set dataplane upgrade preferences for every scheduled upgrade (Strata Cloud Manager).** You're emailed for each. Choose the first locations or Palo Alto Networks will. Window: 4 hours from 10:00 pm compute-region time; only urgent upgrades in July, November and December.
- **Let urgent security upgrades go ahead.** CVE/PSIRT fixes: aim of 48 hours' notice, sometimes less. Exceptions via your account representative leave you exposed. [Current threats](current-threats-paloalto.html#networking).
- **Keep the active GlobalProtect app version supported (Prisma Access).** You choose the active version from those hosted. 6.2 EoL 30 Jun 2027; Linux engineering support ends 30 Dec 2026. (E8: patch applications)
- **Panorama-managed: upgrade the Cloud Services plugin when notified.** If a dataplane upgrade needs it, upgrade once the dataplane upgrade completes.
:::

## Admin access

::: checklist
- **Admin SSO with MFA (Common Services Identity Federations).** Verify your domain (DNS TXT record), add the federation under Identity & Access, enforce MFA in the IdP for every Strata Cloud Manager account. (E8: multi-factor authentication)
- **Superuser only for those needing unrestricted access.** Others: Network Administrator, Security Administrator, Auditor, View Only Administrator, or a trimmed clone. (E8: restrict administrative privileges)
- **Check role assignments across every scope.** Permissions add up: a narrow Prisma Access role plus an All Apps & Services role grants both. `Identity & Access > Access Management > Roles`.
- **Limit admins to their folders and deployments (scope management).** Scopes restrict folders, firewalls, Prisma Access deployments and snippets.
- **Minimal roles for service accounts; secrets in a vault.** Roles are optional; add only what the integration uses. A leaked client secret works without MFA.
- **Override Security Check Block Action permission for a few admins only.** Failed blocking best-practice checks stop a push; only this permission allows Ignore Security Check Failures (off by default).
:::

## Hardening

::: checklist
- **Mobile users: SAML with MFA via Cloud Identity Engine.** `GlobalProtect > Infrastructure > User Authentication` (recommended by Palo Alto Networks). Prisma Agent (also documented as Prisma Access Agent) requires Cloud Identity Engine SAML 2.0. (E8: multi-factor authentication)
- **Check device posture (HIP profiles).** `Configuration > NGFW and Prisma Access > Objects > HIP`: disk encryption, anti-malware, patch management, host firewall. Combine into HIP profiles in mobile user security rules.
- **Moving to the Prisma Agent: verify before removing GlobalProtect.** Install in active mode, test, then uninstall GlobalProtect. Rebuild split-tunnel exclusions as matching forwarding profiles.
- **Restrict and inspect explicit proxy (Prisma Access Explicit Proxy).** Limit source IPs with address objects, groups or EDLs. At least one decryption policy and certificate. PAC file: bypass all SAML, Cloud Identity Engine and Authentication Cache Service URLs.
- **IKEv2 and the highest DH group on every tunnel (remote networks and service connections).** Start from the recommended settings for your Branch Device Type; IKEv2 Only Mode where supported. Default DH is group 2. Tunnel monitoring and a secondary tunnel.
- **Security profiles on every allow rule (security profile groups).** Profiles reach a rule only via a group. Built-in best-practice rules cover URL blocking, malicious files and threats. Advanced Threat Prevention, Advanced URL Filtering, Advanced WildFire, Advanced DNS Security where licensed; Enterprise DLP for data loss prevention.
- **Private apps through ZTNA Connector with explicit allow rules.** Denied by default. Rules by user, group and posture. Connectors in the app's subnet; separate connector groups per app; service connections for dynamic-port apps (active FTP, VoIP).
:::

## Monitoring

::: checklist
- **Logs to your SIEM (Strata Logging Service).** Microsoft Sentinel, syslog over TLS (RFC 5425), HTTPS (Splunk HEC, Google Chronicle). TLS 1.2; receiver must present its full certificate chain.
- **Review every push in Config Version Snapshots.** `Configuration > Operations > Config Version Snapshots`: who edited and pushed; compare any two versions. Kept up to six months or 200 versions.
- **Save a named snapshot of each known-good config.** Roll back by loading it into candidate and pushing, or restore an earlier version in its original push scope.
- **Check Push Status after every push.** Shows result and admin. Broken push: revert to the last running config.
- **Confirm mobile users sign in through SAML.** Log Viewer: successful Cloud Identity Engine logins after any authentication change.
- **Quarterly: review admin roles, service accounts, scopes and identity federations.** (E8: restrict administrative privileges)
:::

::: sources
**Sources:** [Prisma Access Infrastructure Management](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-overview/prisma-access-infrastructure-management) · [Prisma Access Dataplane Upgrades](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/upgrade-your-prisma-access-dataplane) · [End-of-Life Summary](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary) · [About Roles and Permissions Through Common Services](https://docs.paloaltonetworks.com/common-services/identity-and-access-access-management/manage-identity-and-access/about-roles-and-permissions) · [System Settings: Scope Management](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/system-settings/system-settings-scope-management) · [Configure Third-Party Identity Provider Integration with Microsoft Entra ID](https://docs.paloaltonetworks.com/content/techdocs/en_US/common-services/identity-and-access-access-management/manage-third-party-identity-provider-integrations/configure-entra-id-saml-integration.html) · [Configure Mobile Users using Cloud Identity Engine (Recommended)](https://docs.paloaltonetworks.com/prisma-access/integration/microsoft-integrations-with-prisma-access/azure-ad-saml-authentication-for-mobile-user-deployments/configure-mobile-users-using-cloud-identity-engine) · [Set Up GlobalProtect Mobile Users](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-mobile-users/mobile-users-globalprotect/set-up-globalprotect-mobile-users) · [Migrate from GlobalProtect to Prisma Agent](https://docs.paloaltonetworks.com/prisma-agent/administration/migrate-gp-to-paa) · [Add a HIP Object (Strata Cloud Manager)](https://docs.paloaltonetworks.com/network-security/security-policy/administration/objects/hip-objects/add-a-hip-object-cm) · [Explicit Proxy Best Practices](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-mobile-users/mobile-users-explicit-proxy/explicit-proxy-best-practices) · [Connect a Remote Network Site to Prisma Access](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-remote-networks/connect-a-remote-network-site-to-prisma-access) · [Define IKE Crypto Profiles (Strata Cloud Manager)](https://docs.paloaltonetworks.com/network-security/ipsec-vpn/administration/set-up-site-to-site-vpn/define-cryptographic-profiles/define-ike-crypto-profiles-prisma-access-cloud-management) · [ZTNA Connector in Prisma Access](https://docs.paloaltonetworks.com/prisma-access/administration/ztna-connector-in-prisma-access) · [All Available Apps and Services](https://docs.paloaltonetworks.com/prisma-access/activation-and-onboarding/your-prisma-access-license/all-available-apps-and-services) · [Advanced DNS Security License Options](https://docs.paloaltonetworks.com/dns-security/activation-and-onboarding/dns-security-license-options) · [Log Forwarding from Strata Logging Service](https://docs.paloaltonetworks.com/strata-logging-service/administration/forward-logs) · [Configuration: Push Config](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/operations/push-config) · [Configuration: Push Status](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/operations/push-status) · [Configuration: Config Version Snapshots](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/configuration-scm/operations/config-snapshot) · [Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) (ASD)
:::
