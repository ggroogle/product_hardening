---
title: Palo Alto Networks SASE
short: Palo Alto SASE
order: 11
eyebrow: Networking · Palo Alto Networks
description: Hardening checklists for Prisma Access and Prisma SD-WAN, covering Strata Cloud Manager admin access, mobile user authentication, remote network tunnels, ION device lifecycle and logging, with Essential Eight mappings for Australian organisations.
---

Prisma Access and Prisma SD-WAN carry your users' internet traffic, your branch traffic and access to your private applications. Palo Alto Networks runs the cloud infrastructure, but you still own who can administer the tenant, how users and sites authenticate, what the security policy allows and where the logs go. An attacker with a Strata Cloud Manager admin login, or with weak tunnel and device settings, can change policy for every user and site at once.

Start with the [at-a-glance](#at-a-glance) table, then work through the checklist for each service you run. Where a control maps to the Essential Eight, it is noted in brackets. Specific vulnerabilities and fixed releases change often, so they are listed on the [Current threats](current-threats-paloalto.html#networking) page rather than here.

The checklists name the Palo Alto Networks feature that delivers each control, but the control is what matters. If you already use another tool for MFA or log analysis, apply the same control with that tool.

## At a glance {#at-a-glance}

| Environment | Start with |
|---|---|
| [Prisma Access](#prisma-access) | Sign admins in through your identity provider with MFA; keep Superuser to a named few<br>Authenticate mobile users with SAML and MFA through the Cloud Identity Engine, and check device posture with HIP profiles<br>Keep the active GlobalProtect app version supported and set dataplane upgrade preferences<br>Use IKEv2 and the strongest DH group on remote network and service connection tunnels<br>Forward Strata Logging Service logs to your SIEM and review every config push |
| [Prisma SD-WAN](#prisma-sdwan) | Move ION devices off end-of-life releases; replace ION 7000 before 1 February 2027<br>Sign admins in with SSO and MFA, and authenticate device CLI logins with TACACS+<br>Apply the zone-based firewall at every site and restrict management services on every interface<br>Use AES-256-GCM on Secure Fabric tunnels<br>Send ION logs to your SIEM over TLS syslog and review the audit log |

## Subscriptions and licences {#add-ons}

Some controls below need a Prisma Access add-on, or are switched on only on request. Check your entitlements in Strata Cloud Manager before you plan a control around them.

| Capability | Licence | What it does here |
|---|---|---|
| [Prisma Access](add-ons-paloalto.html#subscriptions) | Prisma Access licence | Includes Strata Logging Service and the Cloud Identity Engine for all licence types. A Prisma Access Base (ZTNA or Enterprise) licence includes 10 ZTNA Connectors. |
| [Advanced URL Filtering and Advanced WildFire](add-ons-paloalto.html#subscriptions) | Listed as Prisma Access security services | URL categorisation and inspection of files for unknown malware. |
| [Advanced Threat Prevention](add-ons-paloalto.html#subscriptions) | Prisma Access add-on licence | Adds machine-learning detection, including data exfiltration over DNS and HTTP headers. |
| [Advanced DNS Security](add-ons-paloalto.html#subscriptions) | Enabled only on request through your Prisma Access representative; needs Threat Prevention or Advanced Threat Prevention | Blocks malicious domains and detects DNS hijacking. The older DNS Security licence is end of sale. |
| [Private App Access](add-ons-paloalto.html#subscriptions) | Prisma Access add-on licence | Raises the ZTNA Connector limit to up to 200 connectors. |
| [Enterprise DLP](add-ons-paloalto.html#subscriptions) | Prisma Access add-on licence (also in the CASB bundle and Next-Generation CASB-X) | Stops sensitive data leaving through mobile users and remote networks. |
| [SaaS Security Inline](add-ons-paloalto.html#subscriptions) | Prisma Access add-on licence | Shows sanctioned and unsanctioned SaaS use. |
| [Strata Logging Service log forwarding](add-ons-paloalto.html#strata-cloud-manager) | Strata Cloud Manager Pro or Strata Logging Service | Forwards Prisma Access logs to your SIEM, syslog or HTTPS receiver. |
| [Prisma SD-WAN](add-ons-paloalto.html#subscriptions) | Prisma SD-WAN licence (also offered as a Prisma Access add-on) | Branch SD-WAN with ION devices, the zone-based firewall and Secure Fabric tunnels. |

Strata Cloud Manager ends up controlling security policy for every user and site, so harden it like any other admin tool. See [Secure the security tools](add-ons-paloalto.html#secure-the-tools).

## Prisma Access {#prisma-access}

This checklist covers Prisma Access managed from Strata Cloud Manager, with notes for Panorama-managed deployments. It covers tenant administration, mobile users (GlobalProtect, the Prisma Agent and explicit proxy), remote networks and service connections, security policy, private app access through ZTNA Connector, and logging.

::: sources
**Sources:** [Prisma Access Infrastructure Management](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-overview/prisma-access-infrastructure-management) · [Prisma Access Dataplane Upgrades](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/upgrade-your-prisma-access-dataplane) · [End-of-Life Summary](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary) · [About Roles and Permissions Through Common Services](https://docs.paloaltonetworks.com/common-services/identity-and-access-access-management/manage-identity-and-access/about-roles-and-permissions) · [System Settings: Scope Management](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/system-settings/system-settings-scope-management) · [Configure Third-Party Identity Provider Integration with Microsoft Entra ID](https://docs.paloaltonetworks.com/content/techdocs/en_US/common-services/identity-and-access-access-management/manage-third-party-identity-provider-integrations/configure-entra-id-saml-integration.html) · [Configure Mobile Users using Cloud Identity Engine (Recommended)](https://docs.paloaltonetworks.com/prisma-access/integration/microsoft-integrations-with-prisma-access/azure-ad-saml-authentication-for-mobile-user-deployments/configure-mobile-users-using-cloud-identity-engine) · [Set Up GlobalProtect Mobile Users](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-mobile-users/mobile-users-globalprotect/set-up-globalprotect-mobile-users) · [Migrate from GlobalProtect to Prisma Agent](https://docs.paloaltonetworks.com/prisma-agent/administration/migrate-gp-to-paa) · [Add a HIP Object (Strata Cloud Manager)](https://docs.paloaltonetworks.com/network-security/security-policy/administration/objects/hip-objects/add-a-hip-object-cm) · [Explicit Proxy Best Practices](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-mobile-users/mobile-users-explicit-proxy/explicit-proxy-best-practices) · [Connect a Remote Network Site to Prisma Access](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-remote-networks/connect-a-remote-network-site-to-prisma-access) · [Define IKE Crypto Profiles (Strata Cloud Manager)](https://docs.paloaltonetworks.com/network-security/ipsec-vpn/administration/set-up-site-to-site-vpn/define-cryptographic-profiles/define-ike-crypto-profiles-prisma-access-cloud-management) · [ZTNA Connector in Prisma Access](https://docs.paloaltonetworks.com/prisma-access/administration/ztna-connector-in-prisma-access) · [All Available Apps and Services](https://docs.paloaltonetworks.com/prisma-access/activation-and-onboarding/your-prisma-access-license/all-available-apps-and-services) · [Advanced DNS Security License Options](https://docs.paloaltonetworks.com/dns-security/activation-and-onboarding/dns-security-license-options) · [Log Forwarding from Strata Logging Service](https://docs.paloaltonetworks.com/strata-logging-service/administration/forward-logs) · [Configuration: Push Config](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/operations/push-config) · [Configuration: Push Status](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/operations/push-status) · [Configuration: Config Version Snapshots](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/configuration-scm/operations/config-snapshot) · [Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) (ASD)
:::

::: warning
**GlobalProtect app 6.0 and 6.1 are past end of life.** Both reached end of life on 31 December 2025. The remaining extensions, for 6.0 in FIPS-CC mode and 6.1 on iOS, Android and ChromeOS, end on 31 December 2026.
:::

### Keep current and supported

::: checklist
- **Know which parts Palo Alto Networks patches and which you own.** Palo Alto Networks runs the infrastructure, PAN-OS updates, availability and log delivery. You own user onboarding and authentication, device management, policy, connectivity and log analysis. On Panorama-managed deployments you also upgrade Panorama and its Cloud Services plugin, and back up the Panorama configuration.
- **Set your dataplane upgrade preferences for every scheduled upgrade (Strata Cloud Manager).** Strata Cloud Manager emails you about each scheduled upgrade. If you don't choose the first locations, Palo Alto Networks chooses them for you. Each window is four hours from 10:00 pm in the compute region's time zone, and only urgent upgrades run in July, November and December.
- **Let urgent security upgrades go ahead.** For CVE and PSIRT fixes Palo Alto Networks aims to give 48 hours' notice, sometimes less. You can ask your account representative for an exception, but deferring a security fix leaves you exposed. See [Current threats](current-threats-paloalto.html#networking).
- **Keep the active GlobalProtect app version on a supported release (Prisma Access).** Prisma Access hosts several app versions and you choose which one is active. GlobalProtect 6.2 reaches end of life on 30 June 2027, and its Linux engineering support ends on 30 December 2026. (Essential Eight: patch applications)
- **On Panorama-managed deployments, upgrade the Cloud Services plugin when notified.** If a dataplane upgrade needs a newer plugin, Palo Alto Networks recommends upgrading it once the dataplane upgrade completes.
:::

### Lock down administration

::: checklist
- **Sign admins in through your identity provider with MFA (Common Services Identity Federations).** Verify your domain with a DNS TXT record, then add the identity federation under Identity & Access. Enforce MFA in your identity provider for every account that can reach Strata Cloud Manager. (Essential Eight: multi-factor authentication)
- **Give Superuser only to people or service accounts that need unrestricted access.** This is Palo Alto Networks' own guidance. Use narrower predefined roles such as Network Administrator, Security Administrator, Auditor or View Only Administrator, or clone a role and trim it. (Essential Eight: restrict administrative privileges)
- **Check role assignments across every scope.** Permissions add up, so a narrow Prisma Access role combined with an All Apps & Services role gives both sets of rights. Review each role's permissions under Identity & Access > Access Management > Roles.
- **Limit admins to the folders and deployments they manage (scope management).** Scopes restrict which folders, firewalls, Prisma Access deployments and snippets an admin can reach.
- **Give service accounts only the roles they need, and keep their secrets in a vault.** Roles are optional for service accounts, so add only what the integration uses. A leaked client secret works without MFA.
- **Keep the Override Security Check Block Action permission to a few admins.** Strata Cloud Manager stops a push when a best-practice check set to block fails. Only admins with this permission can tick Ignore Security Check Failures, which is off by default.
:::

### Harden the configuration

::: checklist
- **Authenticate mobile users with SAML and MFA (Cloud Identity Engine).** Palo Alto Networks recommends the Cloud Identity Engine for GlobalProtect users. Set it under GlobalProtect > Infrastructure > User Authentication. The Prisma Agent (also documented as the Prisma Access Agent) requires Cloud Identity Engine SAML 2.0. (Essential Eight: multi-factor authentication)
- **Check device posture before granting access (HIP profiles).** Build HIP objects for disk encryption, anti-malware, patch management and host firewall under Configuration > NGFW and Prisma Access > Objects > HIP. Combine them into HIP profiles and add them to security rules for mobile users.
- **When moving to the Prisma Agent, verify it before you remove GlobalProtect.** Install it in active mode, check that it works, then uninstall GlobalProtect. Rebuild your split-tunnel exclusions as forwarding profiles, matching the exclusions you have today.
- **Restrict and inspect explicit proxy traffic (Prisma Access Explicit Proxy).** Limit source IP addresses with address objects, address groups or EDLs. Configure at least one decryption policy and decryption certificate. In the PAC file, bypass all SAML, Cloud Identity Engine and Authentication Cache Service URLs.
- **Use IKEv2 and the strongest DH group on every tunnel (remote networks and service connections).** Start from the recommended settings for your Branch Device Type and choose IKEv2 Only Mode where the device supports it. Palo Alto Networks advises the highest-numbered DH group; the default is group 2. Turn on tunnel monitoring and add a secondary tunnel.
- **Attach security profiles to every allow rule (security profile groups).** Prisma Access ships best-practice rules for URL blocking, malicious file blocking and threat protection. In Strata Cloud Manager, profiles reach a rule only through a security profile group. Use Advanced Threat Prevention, Advanced URL Filtering, Advanced WildFire and Advanced DNS Security where licensed, and Enterprise DLP where you need data loss prevention.
- **Publish private apps through ZTNA Connector with explicit allow rules.** Prisma Access denies private app access by default. Write each rule with users, groups and device posture. Put connectors in the app's subnet, give different apps separate connector groups, and keep service connections for dynamic-port apps such as active FTP and VoIP.
:::

### Monitor and detect

::: checklist
- **Forward Prisma Access logs to your SIEM (Strata Logging Service).** Supported targets include Microsoft Sentinel, syslog over TLS (RFC 5425) and HTTPS receivers such as Splunk HEC and Google Chronicle. Forwarding uses TLS 1.2, and your receiver must present its full certificate chain.
- **Review every push in Config Version Snapshots.** Find them under Configuration > Operations > Config Version Snapshots. Each version shows who edited and who pushed the change, and you can compare any two versions. Snapshots are kept for up to six months or 200 versions.
- **Save a named snapshot of each known-good configuration.** Load it into the candidate configuration and push it to roll back, or restore an earlier version in its original push scope.
- **Check Push Status after every push.** It shows the result and the admin who started the push. If a push breaks something, revert Prisma Access to the last running configuration.
- **Confirm mobile users sign in through SAML.** After you change authentication, check the Log Viewer for successful Cloud Identity Engine logins.
- **Review admin roles, service accounts, scopes and identity federations every quarter.** Remove anyone who no longer needs access. (Essential Eight: restrict administrative privileges)
:::

## Prisma SD-WAN {#prisma-sdwan}

This checklist covers Prisma SD-WAN (formerly CloudGenix) managed from Strata Cloud Manager: the ION devices at your branches and data centres, the controller tenant, and the connection to Prisma Access. Palo Alto Networks updates the controller. Upgrading ION devices is up to you.

::: sources
**Sources:** [Prisma SD-WAN Releases and Upgrades](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/get-started-with-prisma-sd-wan/prisma-sd-wan-releases-and-upgrades) · [Features Introduced in February 2026](https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/release-notes/new-features/prisma-sd-wan-release-information/prisma-sd-wan-features-introduced-in-2026/features-introduced-in-february-2026.html) · [End-of-Life Summary](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary) · [Hardware End-of-Life Dates](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/hardware-end-of-life-dates) · [Prisma SD-WAN Administrator Authorization and Authentication](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication) · [System Roles](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication/role-based-access-control/system-roles) · [TACACS+ Authentication](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication/tacacs-authentication) · [Add TACACS+ Profile](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication/tacacs-authentication/add-tacacs-profile) · [Audit Logs](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication/audit-logs) · [Configure the ION Device at a Branch Site](https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/configure-the-ion-at-a-branch-site.html) · [Configure Device Access One-Time Password](https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-devices/configure-device-access-otp.html) · [Claim the ION Device](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-devices/claim-the-ion) · [Prisma SD-WAN ZBFW](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-stacked-security-policies/prisma-sd-wan-security-policies/prisma-sd-wan-zbfw) · [Device Management Policies](https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/administration/prisma-sd-wan-stacked-policies/configure-device-management-policies.html) · [Configure Ciphers](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-sites/configure-ciphers) · [Prisma SD-WAN SASE Easy Onboarding](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-native-integrations) · [Configure a Site Protection Profile](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-sites/configure-a-site-protection-profile) · [Configure Syslog Server Support](https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/use-external-services-for-monitoring/syslog-server-support-in-prisma-sd-wan/configure-syslog-server-support.html) · [Configure IPFIX Profiles and Templates](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/use-external-services-for-monitoring/configure-ipfix-profiles) · [Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) (ASD)
:::

::: warning
**ION releases 5.6 and 6.1 reached end of life on 30 June 2026, and ION 7000 hardware reaches end of life on 1 February 2027.** Devices on these releases no longer get fixes. The ION 7000's last supported releases are 6.1 and 6.3, so replace it rather than upgrade it.
:::

### Patch and lifecycle

::: checklist
- **Upgrade ION software yourself: Palo Alto Networks won't do it for you.** Palo Alto Networks updates the controller with advance notice, but ION device upgrades are your responsibility and never happen automatically. Follow the ION Software Release Guidelines on Live Community. (Essential Eight: patch operating systems)
- **Move every ION off releases past end of life.** Releases 5.6 and 6.1 ended on 30 June 2026. Release 6.4 ends on 28 February 2027, 6.3 on 31 August 2027 and 6.5 on 15 February 2028. Since February 2026 the Devices page flags ION devices running end-of-life software.
- **Replace ION 7000 devices before 1 February 2027.** That is their hardware end-of-life date. Their last supported releases are 6.1, already past end of life, and 6.3.
- **Plan replacement of ION 1000, 2000, 3000 and 9000 devices.** The ION 1000, 2000 and 3000 can't run releases later than 6.5. The ION 1000 and 2000 reach end of life on 1 February 2029, and the ION 3000 and 9000 on 1 August 2029.
- **Apply urgent fixes quickly.** Urgent controller upgrades can carry fixes for zero-day vulnerabilities, and Palo Alto Networks aims to give 48 hours' notice, sometimes less. Subscribe to the Palo Alto Networks SASE status page, and see [Current threats](current-threats-paloalto.html#networking) for ION fixed releases.
:::

### Lock down administration

::: checklist
- **Sign admins in through your identity provider with MFA (Common Services).** In Strata Cloud Manager, Prisma SD-WAN identity and access are managed through Common Services, so use the same SAML federation and MFA as for Prisma Access. (Essential Eight: multi-factor authentication)
- **Keep Superuser and Multitenant Superuser to a named few.** Palo Alto Networks says to assign them only where full access is required. Give everyone else Network Administrator, Security Administrator or View-only User. (Essential Eight: restrict administrative privileges)
- **Authenticate ION CLI logins with TACACS+ (Prisma SD-WAN AAA profile).** Create the profile under Configuration > Prisma SD-WAN > Profiles and Templates > AAA, with up to four servers, and attach it to each device. The TACACS+ server sends the super, readonly or monitor role.
- **Turn on device session access only where you need it (Device Toolkit).** Enable Device Session Access per device. Leave Enable Outbound SSH at its default of No unless you need SSH from the ION. Set the Inactive Interval, Retry Login Count and Account Disabled Interval.
- **Limit offline recovery with one-time passwords (Device Access One-Time Password).** You generate one from the web interface as a Super user. Set the maximum attempts and expiry under Configuration > Prisma SD-WAN > System > Device Offline Access.
- **Physically secure every ION device.** Palo Alto Networks publishes the default console login for unclaimed devices in its documentation, so anyone with console access to an unsecured device has a head start. Keep ION devices in locked rooms or racks.
:::

### Harden the configuration

::: checklist
- **Claim only the ION devices you expect.** Match the serial number in Configuration > Prisma SD-WAN > ION Devices > Unclaimed before you claim. Claiming authenticates the device and loads your customer-specific certificates.
- **Apply the zone-based firewall at every site.** The built-in default rule denies traffic between zones, and unsolicited inbound traffic to a public WAN port is always dropped. Most organisations need three or four zones: guest, corporate LAN, internet underlay and corporate WAN.
- **Restrict management services on every interface (device management policies).** Internet ports block Ping, SNMP and SSH by default, but LAN and private WAN ports allow them. Limit these services to your management networks.
- **Use AES-256-GCM on Secure Fabric tunnels.** GCM needs release 6.5.1 or later on both ION devices. New sites enable all four ciphers, and the controller picks the strongest that both ends support. On existing sites, open the site's Branch Site Details > Configure Ciphers and enable GCM.
- **Connect sites to Prisma Access with SASE Easy Onboarding.** It creates IPsec tunnels from your ION circuits to Prisma Access without a CloudBlade, so branch traffic gets Prisma Access inspection. Prisma SD-WAN and Prisma Access must be in the same tenant service group.
- **Keep the integration service account in a vault (Panorama-managed Prisma Access).** SASE Easy Onboarding on Panorama needs a service account with Superuser for All Apps and Services, so protect its client secret.
- **Limit flows per source address (Site Protection Profiles).** These profiles stop one source from overloading a site. Exceeding the threshold raises a `FLOW_LIMIT_PER_SOURCE_EXCEEDED` incident.
:::

### Monitor and detect

::: checklist
- **Send ION logs to your SIEM over TLS syslog.** The protocol defaults to UDP, so choose TLS (port 6514). Only TLS 1.2 is supported, self-signed certificates fail, and an FQDN must match the certificate's subject alternative name. From release 5.6.1, use a syslog profile for consistent settings.
- **Export flow records for traffic analysis (syslog flow logging or IPFIX).** Turn on flow logging on the syslog server, or attach an IPFIX profile to branch ION devices.
- **Review the audit log for config changes and failed logins.** It records who changed what and when, and every portal login, successful or failed. Entries expire after two years, so export them to CSV or your SIEM.
- **Alert on TACACS+ accounting failures.** The ION raises a critical alert when no TACACS+ server in the profile accepts accounting records.
- **Check the Devices page for end-of-life software each month.** It flags devices on end-of-life releases and links to release guidance.
- **Review admins, roles and TACACS+ users every quarter.** Remove anyone who no longer needs access. (Essential Eight: restrict administrative privileges)
:::
