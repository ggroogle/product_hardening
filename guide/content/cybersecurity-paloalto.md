---
title: Palo Alto Networks network security
short: Palo Alto network security
order: 33
eyebrow: Cybersecurity · Palo Alto Networks
description: Hardening checklists for Palo Alto Networks next-generation firewalls (PAN-OS on PA-Series and VM-Series), Panorama and Strata Cloud Manager, and GlobalProtect remote access, mapped to the Essential Eight.
---

Your Palo Alto Networks firewalls sit at the edge of your network and see every connection in and out of it. Their management interfaces, their GlobalProtect portals and gateways, and the Panorama servers that manage them are prized targets: whoever controls them can change your security policy, read your traffic and reach the rest of your network. Attackers know this. CISA added four PAN-OS flaws to its Known Exploited Vulnerabilities catalog in 2026 alone, in GlobalProtect, the management interface, the User-ID Authentication Portal and SAML authentication, and it records earlier GlobalProtect and management interface flaws as used in ransomware campaigns.

Patch internet-facing firewalls first, then work through the rest of each checklist. Start with the at-a-glance table, check which subscriptions you already hold, then use the product checklists to review each firewall, Panorama server and GlobalProtect deployment. Controls are mapped to the [Essential Eight](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) where they apply. Specific fixed releases and advisories change often, so they are kept on the [current threats](current-threats-paloalto.html#cybersecurity) page rather than in these checklists.

## At a glance {#at-a-glance}

| Environment | Start with |
|---|---|
| [Next-generation firewalls](#ngfw) | Patch exploited PAN-OS flaws on internet-facing firewalls within 48 hours.<br>Keep the management interface off the internet and limit it to a management network.<br>Authenticate admins with SAML or RADIUS and MFA; keep one vaulted local superuser.<br>Attach best-practice security profiles to every allow rule.<br>Replace firewalls that can't run a supported PAN-OS release. |
| [Panorama and Strata Cloud Manager](#panorama) | Protect Panorama as Tier 0: it controls every firewall it manages.<br>Patch Panorama as fast as the firewalls.<br>Limit admins with Admin Role profiles and access domains.<br>Federate Strata Cloud Manager sign-in to your identity provider with MFA.<br>Schedule daily configuration exports off Panorama. |
| [GlobalProtect](#globalprotect) | Patch GlobalProtect flaws first; it is one of the most attacked Palo Alto services.<br>Require MFA on every connection, plus a device certificate for managed devices.<br>Use a dedicated certificate for authentication override cookies, or turn the cookies off.<br>Disable the portal login page if users don't download the app from it.<br>Alert on bursts of failed GlobalProtect logins. |

## Subscriptions and licences {#add-ons}

Many PAN-OS controls need a subscription. Check which ones are active on each firewall in **Device > Licenses**. When a licence is within 30 days of expiry, the firewall writes a warning to the System log every day.

| Capability | Subscription | What it does here |
|---|---|---|
| Software updates | Support | You can't update PAN-OS without a valid support licence. |
| [Threat prevention](add-ons-paloalto.html#subscriptions) | Threat Prevention or Advanced Threat Prevention | Antivirus, anti-spyware and vulnerability protection, plus built-in external dynamic lists of known malicious IP addresses. Palo Alto often publishes Threat IDs in its advisories that block exploitation until you can patch. Advanced Threat Prevention adds inline cloud detection of evasive and unknown command-and-control traffic. |
| [URL filtering](add-ons-paloalto.html#subscriptions) | Advanced URL Filtering | URL category blocking and credential phishing prevention. URL Filtering is no longer sold as a standalone subscription. |
| [Malware analysis](add-ons-paloalto.html#subscriptions) | WildFire or Advanced WildFire | Basic WildFire comes with Threat Prevention. The WildFire subscription adds frequent signature updates and more file types; Advanced WildFire adds Intelligent Run-time Memory Analysis for evasive malware. |
| [DNS protection](add-ons-paloalto.html#subscriptions) | DNS Security or Advanced DNS Security | Cloud-based detection of malicious domains; Advanced DNS Security also detects hijacked and misconfigured domains. Both need a Threat Prevention licence. |
| [GlobalProtect](add-ons-paloalto.html#subscriptions) | GlobalProtect subscription (GlobalProtect Gateway license) | Host Information Profile (HIP) checks, the GlobalProtect mobile app, IPv6 on external gateways and Clientless VPN. Portals and gateways without HIP checks run without it. |
| [Strata Cloud Manager](add-ons-paloalto.html#strata-cloud-manager) | Strata Cloud Manager Essentials (free with NGFW) or Pro (these replace AIOps for NGFW) | Best practice scores, field checks and the Best Practice Assessment. Pro adds Strata Logging Service with one year of log retention. |
| [Strata Logging Service](add-ons-paloalto.html#subscriptions) | Strata Logging Service | Cloud-based central log storage. |

## Next-generation firewalls (PAN-OS on PA-Series and VM-Series) {#ngfw}

This checklist covers PA-Series hardware and VM-Series virtual firewalls running PAN-OS, whether you manage them locally or from Panorama or Strata Cloud Manager. Apply it to every firewall, at the internet edge or inside your network. If a firewall also runs GlobalProtect, work through the [GlobalProtect](#globalprotect) checklist as well.

::: warning
**PAN-OS is under active attack.** In 2024 attackers exploited a GlobalProtect command injection flaw and chained two management interface flaws to take over firewalls; CISA records both campaigns as used by ransomware. In 2026 CISA added four more PAN-OS flaws to its Known Exploited Vulnerabilities catalog: a User-ID Authentication Portal flaw that gives an unauthenticated attacker root (May), a GlobalProtect authentication bypass used in ransomware campaigns (May), a management interface code injection flaw (October), and a SAML signature validation flaw that affects GlobalProtect, management interface and Panorama logins (December). See [current threats](current-threats-paloalto.html#cybersecurity) for the fixed releases.
:::

::: sources
**Sources:** [PAN-OS Administrator's Guide](https://docs.paloaltonetworks.com/ngfw/administration) (last revised September 2026) · [Administrative Access Best Practices](https://docs.paloaltonetworks.com/best-practices/10-1/administrative-access-best-practices) · [Internet Gateway Best Practice Security Policy](https://docs.paloaltonetworks.com/best-practices/internet-gateway-best-practices) · [DoS and Zone Protection Best Practices](https://docs.paloaltonetworks.com/best-practices/dos-and-zone-protection-best-practices) · [Configure the Master Key](https://docs.paloaltonetworks.com/ngfw/administration/certificate-management/master-key-encryption/configure-master-key/configure-the-master-key-panorama-and-pan-os) · [Administrative Authentication](https://docs.paloaltonetworks.com/ngfw/administration/firewall-administration/manage-firewall-administrators/administrative-authentication) · [End-of-Life Summary](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary) · [Hardware End-of-Life Dates](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/hardware-end-of-life-dates) · [Support PAN-OS Software Release Guidance](https://live.paloaltonetworks.com/t5/Customer-Resources/Support-PAN-OS-Software-Release-Guidance/ta-p/258304) · [Palo Alto Networks Security Advisories](https://security.paloaltonetworks.com/) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model)
:::

### Patch and lifecycle

::: checklist
- **Patch exploited PAN-OS flaws on internet-facing firewalls within 48 hours.** Upgrade to the fixed release in the latest Palo Alto advisory, starting with every PAN-OS flaw on CISA's Known Exploited Vulnerabilities list; see [current threats](current-threats-paloalto.html#cybersecurity). Patch other flaws on internet-facing firewalls within two weeks (Essential Eight: patch operating systems).
- **Choose a supported release from Palo Alto's preferred release guidance.** The [Support PAN-OS Software Release Guidance](https://live.paloaltonetworks.com/t5/Customer-Resources/Support-PAN-OS-Software-Release-Guidance/ta-p/258304) lists the preferred release for each version. Check the security advisories before you pick one, and read the release notes before you upgrade.
- **Plan upgrades before your PAN-OS version reaches end of life.** PAN-OS 11.0, 10.1 and earlier are past end of life. Extended support for 10.2 ends 31 March 2027, and for 11.1 and 11.2 on 31 August 2027. PAN-OS 12.1 is supported until 28 August 2029 and 12.2 until 30 July 2030 (Essential Eight: patch operating systems).
- **Replace firewalls that can't run a current PAN-OS release.** PA-220 and PA-220R stop at PAN-OS 10.2, PA-800 and PA-3200 Series at 11.1, and PA-5200 Series at 11.2. Those releases stay supported on that hardware only until it reaches end of life: 31 January 2028 for the PA-220 (31 January 2030 for the PA-220R), 31 August 2028 for the PA-3200 and PA-5200, and 31 August 2029 for the PA-800.
- **Schedule content updates and subscribe to advisories.** Schedule Applications and Threats and other content updates in `Device > Dynamic Updates`, and check they succeed. Subscribe to security advisories and software update emails on the Customer Support Portal.
- **Back up each firewall's configuration off the firewall.** Use `Device > Setup > Operations > Export named configuration snapshot`, or Panorama's scheduled export (see [Panorama](#panorama)). Palo Alto recommends keeping important configuration backups on a host outside the firewall (Essential Eight: regular backups).
:::

### Lock down administration

::: checklist
- **Keep the management interface off the internet and limit it to a management network (PAN-OS permitted IP addresses).** In `Device > Setup > Interfaces > Management`, allow only HTTPS and SSH and set Permitted IP Addresses to your bastion host and management subnets. Palo Alto's advisories for exploited management interface flaws say limiting access to trusted internal IP addresses minimises the risk.
- **Never enable management on internet-facing or untrusted interfaces (Interface Mgmt profiles).** In `Network > Network Profiles > Interface Mgmt`, never enable HTTP, HTTPS, SSH or Telnet on those interfaces. Turn off Response Pages on interfaces in untrusted zones, don't expose the User-ID Authentication Portal to them, and disable the portal if you don't use it. A management profile on an interface that hosts a GlobalProtect portal or gateway exposes the management web interface to the internet. Palo Alto lists devices its internet scans found with an exposed management interface in the Customer Support Portal ([CVE-2024-0012 advisory](https://security.paloaltonetworks.com/CVE-2024-0012)), so check that list.
- **Route and inspect management traffic like any other traffic.** Palo Alto recommends reaching management only through a bastion host, and routing inbound management traffic through a data port so Security policy, decryption and a Vulnerability Protection profile can inspect it.
- **Authenticate admins centrally with MFA (SAML or RADIUS).** PAN-OS supports SAML, RADIUS, TACACS+, LDAP and Kerberos for admins, but MFA for the web interface works only through SAML or RADIUS. SAML can't sign in to the CLI, so use RADIUS with MFA or SSH key authentication there (Essential Eight: multi-factor authentication).
- **Replace the default admin account with one vaulted local superuser.** Create a new local account (Administrator Type Dynamic, Superuser), sign in with it, then delete `admin`. Store its credentials in a vault for break-glass use only; it should be the only local account.
- **Give each admin a named account with least privilege (Admin Role profiles).** Use read-only dynamic roles or custom Admin Role profiles (`Device > Admin Roles`) instead of Superuser. Custom profiles don't gain new features automatically, so review them after upgrades (Essential Eight: restrict administrative privileges).
- **Set lockout, session, password and API key limits.** In `Device > Setup > Management > Authentication Settings`, set Idle Timeout, Failed Attempts, Lockout Time and API Key Lifetime. Enable Minimum Password Complexity for the local account. Revoke all API keys if one is compromised.
- **Use your own certificate and TLS 1.2 or later for management (SSL/TLS service profile).** Replace the default management certificate with one from your enterprise CA (SHA-256 or stronger). Set Min Version to TLSv1.2 in an SSL/TLS Service Profile and select it under `Device > Setup > Management > General Settings`.
:::

### Harden the configuration

::: checklist
- **Block traffic to and from known malicious IP addresses (built-in external dynamic lists, Advanced Threat Prevention).** Put deny rules for the `Palo Alto Networks - Known malicious IP addresses` list at the top of the rulebase, in both directions, with logging on.
- **Attach best-practice security profiles to every allow rule (Advanced Threat Prevention, Advanced WildFire, Advanced URL Filtering, Advanced DNS Security).** Use Antivirus, Anti-Spyware, Vulnerability Protection, URL Filtering, File Blocking and WildFire Analysis profiles. Put them in a security profile group named `default` so new rules get them automatically.
- **Write allow rules by application and user, never by port (App-ID).** Set Service to `application-default` instead of `any`, and use Policy Optimizer to convert port-based rules. Enable Log at Session End on the `interzone-default` rule so you see what's denied.
- **Apply Zone Protection to every zone and DoS Protection to critical servers.** Zone Protection profiles limit floods, reconnaissance and packet-based attacks on a whole zone; classified DoS Protection profiles protect individual internet-facing servers. Put dedicated DDoS protection in front of the firewall for volumetric attacks.
- **Decrypt traffic so your security profiles can inspect it (decryption policy).** Palo Alto recommends decrypting everything except sensitive categories such as financial-services, health-and-medicine and government. Traffic you don't decrypt can't be scanned for threats.
- **Stop users submitting corporate credentials to risky sites (credential phishing prevention, Advanced URL Filtering).** Block User Credential Submission for known-bad URL categories such as phishing and malware on every rule that allows internet access, and set up credential detection through User-ID.
- **Replace the default master key and rotate it (Device > Master Key and Diagnostics).** Set a Lifetime of two years or less and a Time for Reminder, change the key at the reminder, and store it in a secure, access-controlled location. If the key expires, the firewall reboots into maintenance mode and needs a factory reset. From PAN-OS 12.2.2, commits fail once a grace period (60 days by default) ends after the firewall detects the default key.
- **Encrypt the HA1 control link between high availability peers.** Exchange HA keys (`Device > Certificate Management > Certificates > Export HA key`), then select Encryption Enabled under `Device > High Availability > HA Communications > Control Link (HA1)`. Palo Alto says this is typically used to secure the link when the peers aren't directly connected.
:::

### Monitor and detect

::: checklist
- **Forward logs to your SIEM over TLS (Log Forwarding profiles).** Create a Log Forwarding profile named `default` (`Objects > Log Forwarding`) so new rules and zones use it. Send System, Configuration, User-ID, GlobalProtect and HIP Match logs from `Device > Log Settings`. Syslog over SSL uses TLS 1.2 (Essential Eight: restrict administrative privileges).
- **Alert on admin logins, failed logins and configuration changes.** Look for repeated or unusual-hour logins, logins from unusual addresses, new accounts, password and role changes, and unscheduled commits. Check the administrator login activity indicators on the Dashboard too.
- **Track admin activity and audit every change.** Configure Tracking of Administrator Activity to send web interface and CLI audit logs to syslog; they aren't stored on the firewall. Require a commit description, and use `Device > Config Audit` to compare configurations.
- **Investigate unexpected reboots and maintenance mode.** Repeated exploitation of the 2026 SAML flaw reboots firewalls into maintenance mode.
- **Run Palo Alto's Best Practice Assessment regularly (Strata Cloud Manager).** It checks your rulebase, security profiles and authentication settings against Palo Alto's best practices, and shows where each check fails.
- **Review admin accounts, roles and management access rules every quarter.** Remove people who no longer manage firewalls from management groups, Permitted IP lists and Security rules, and update them whenever staff change.
:::

## Panorama and Strata Cloud Manager {#panorama}

This checklist covers Panorama (M-Series appliances or virtual appliances), its Log Collectors, and Strata Cloud Manager, Palo Alto's cloud-delivered management for NGFWs and Prisma Access. Treat Panorama and your Strata Cloud Manager tenant as Tier 0: they can push policy to every firewall they manage, so a compromise of either is a compromise of your whole firewall estate. Panorama runs PAN-OS, so the firewall controls for patching, management access and authentication apply to it too.

::: sources
**Sources:** [Panorama Administrator's Guide](https://docs.paloaltonetworks.com/panorama/administration) (last revised April 2026) · [Best Practices for Managing Firewalls with Panorama](https://docs.paloaltonetworks.com/best-practices/10-1/best-practices-for-managing-firewalls-with-panorama) · [Administrative Access Best Practices](https://docs.paloaltonetworks.com/best-practices/10-1/administrative-access-best-practices) · [Strata Cloud Manager Getting Started](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started) · [Common Services: Identity & Access](https://docs.paloaltonetworks.com/common-services/identity-and-access-access-management) · [Hardware End-of-Life Dates](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/hardware-end-of-life-dates) · [Palo Alto Networks Security Advisories](https://security.paloaltonetworks.com/)
:::

### Patch and lifecycle

::: checklist
- **Patch Panorama as fast as the firewalls.** The exploited 2026 management interface and SAML flaws affect Panorama as well as firewalls. Use the fixed release on the [current threats](current-threats-paloalto.html#cybersecurity) page (Essential Eight: patch operating systems).
- **Replace M-500 appliances and plan for M-200 and M-600.** The M-500 reached end of life on 28 February 2025. M-200 and M-600 stop at PAN-OS 11.2 and reach end of life on 15 February 2029; Palo Alto's replacements are the M-300 and M-700.
- **Schedule daily configuration exports off Panorama (Panorama > Scheduled Config Export).** Each export holds Panorama's running configuration and every managed firewall's. Use SCP rather than FTP, and set it up on both HA peers because Panorama doesn't synchronise scheduled exports (Essential Eight: regular backups).
- **Keep master keys recorded and rotated across the estate.** Panorama can deploy new master keys to managed firewalls. Commit pending changes first, and disable Config Sync on firewall HA pairs before you deploy a new key.
:::

### Lock down administration

::: checklist
- **Keep Panorama on the management network, away from the internet.** Set Permitted IP Addresses on `Panorama > Setup > Interfaces > Management`, allow access only from your bastion host, and keep managed firewalls in the management network.
- **Authenticate Panorama admins centrally with MFA (SAML or RADIUS).** Configure Authentication Settings in `Panorama > Setup > Management`, and keep one vaulted local superuser for break-glass use (Essential Eight: multi-factor authentication).
- **Limit admins with Admin Role profiles and access domains.** Create roles in `Panorama > Admin Roles` and access domains in `Panorama > Access Domain` so each team manages only its device groups, templates and firewalls. Prefer Device Group and Template admins to Superuser (Essential Eight: restrict administrative privileges).
- **Federate Strata Cloud Manager sign-in to your identity provider.** Add a SAML identity federation in `Common Services > Identity & Access > Identity Federations` so your identity provider's MFA and joiner-leaver processes apply (Essential Eight: multi-factor authentication).
- **Give Strata Cloud Manager users and service accounts least-privilege roles.** Keep Superuser and Multitenant Superuser to a few named admins, and use predefined or custom roles for everyone else.
:::

### Harden the configuration

::: checklist
- **Push hardened management settings from templates.** Palo Alto recommends use-case templates, for example for admins and role-based access, so every firewall gets the same authentication, logging and management settings.
- **Override local configuration when you bring firewalls under Panorama.** Push with Merge with Device Candidate Config, Include Device and Network Templates and Force Template Values so Panorama's template values overwrite conflicting local settings.
- **Use custom certificates between Panorama, Log Collectors and firewalls.** In `Panorama > Setup > Management > Secure Communications Settings`, select Customize Secure Server Communication with your own SSL/TLS service profile and certificate profile. Once every device uses custom certificates, select Allow Custom Certificate Only.
- **Install a device certificate on every managed firewall.** Firewalls need it to use Palo Alto cloud services; Panorama can install it on all managed firewalls that lack one.
:::

### Monitor and detect

::: checklist
- **Forward Panorama and Log Collector logs to your SIEM.** Send Panorama's own logs from `Panorama > Log Settings`, and firewall logs from each Collector Group's Collector Log Forwarding settings (Essential Eight: restrict administrative privileges).
- **Track admin activity across Panorama, firewalls and Log Collectors.** Configure Tracking of Administrator Activity to send audit logs of every page visited and command run to syslog.
- **Alert on commits and pushes you can't match to a change.** A push from Panorama changes many firewalls at once.
- **Review Strata Cloud Manager audit logs and best practice scores.** Strata Cloud Manager keeps Audit Logs in System Settings, and shows best practice scores and failed checks for your configuration.
- **Review Panorama roles, access domains and Strata Cloud Manager users every quarter.** Remove admins who have left or changed roles, and service accounts you no longer use.
:::

## GlobalProtect {#globalprotect}

This checklist covers GlobalProtect portals and gateways on PA-Series and VM-Series firewalls, and the GlobalProtect app on your endpoints. Portals and gateways face the internet by design, which makes them one of the most attacked Palo Alto services. If you're moving remote access to a cloud service, see [Prisma Access](networking-paloalto.html#prisma-access).

::: warning
**GlobalProtect is one of the most attacked Palo Alto services.** Attackers exploited a GlobalProtect command injection flaw in 2024 to take over firewalls. In 2026 they exploited an authentication bypass in authentication override cookies, which CISA lists as used in ransomware campaigns, and a SAML signature validation flaw that can crash or reboot SAML-authenticated portals and gateways. See [current threats](current-threats-paloalto.html#cybersecurity) for the fixed releases and interim workarounds.
:::

::: sources
**Sources:** [GlobalProtect Administrator's Guide](https://docs.paloaltonetworks.com/globalprotect/administration) (last revised March 2026) · [PAN-OS Administrator's Guide](https://docs.paloaltonetworks.com/ngfw/administration) · [Palo Alto advisory CVE-2026-0257: GlobalProtect Authentication Bypass](https://security.paloaltonetworks.com/CVE-2026-0257) · [Palo Alto advisory CVE-2026-0342: Improper Signature Validation](https://security.paloaltonetworks.com/CVE-2026-0342) · [End-of-Life Summary](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary) (GlobalProtect app) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model)
:::

### Patch and exposure

::: checklist
- **Patch critical or exploited GlobalProtect flaws on your firewalls within 48 hours.** Upgrade to the fixed release in the latest Palo Alto advisory; see [current threats](current-threats-paloalto.html#cybersecurity) (Essential Eight: patch operating systems).
- **If you can't patch at once, apply the advisory's workarounds and Threat IDs.** Advisories often give interim workarounds and Threat Prevention signatures; treat them as a stopgap, not a fix.
- **Disable the portal login page if users don't download the app from it.** Select Disable for Portal Login Page in `Network > GlobalProtect > Portals > <portal> > General`, and deploy the app with your software distribution tool. Palo Alto documents this to prevent unauthorised attempts to authenticate to the portal.
- **Use Clientless VPN only for a single trusted application.** Clientless VPN rewrites web pages, so the browser's Same Origin Policy no longer protects users. Palo Alto says never to use it to reach multiple websites.
- **Keep the GlobalProtect app current on every endpoint (Device > GlobalProtect Client).** Versions 6.0 and 6.1 reached end of life on 31 December 2025 (6.0 in FIPS-CC mode and 6.1 on iOS, Android and ChromeOS on 31 December 2026). Version 6.2 reaches end of life on 30 June 2027 (Essential Eight: patch applications).
- **Roll out app upgrades automatically once tested.** Set Allow User to Upgrade GlobalProtect App to Allow Transparently in the portal agent configuration, after a pilot group has tested the new version.
:::

### Authenticate users

::: checklist
- **Require MFA on every connection (SAML or RADIUS).** For GlobalProtect portals and gateways, PAN-OS supports MFA only through SAML or RADIUS, not through MFA vendor APIs (Essential Eight: multi-factor authentication).
- **Require a device certificate as well as user credentials for managed devices.** Leave Allow Authentication with User Credentials OR Client Certificate at its default, No (User Credentials AND Client Certificate Required), and add a certificate profile.
- **Use a dedicated certificate for authentication override cookies, or turn the cookies off.** Never reuse the portal or gateway certificate as the Certificate to Encrypt/Decrypt Cookie. If you keep the cookies, keep Cookie Lifetime short: Palo Alto's typical values are 24 hours for gateways and 15 days for the portal.
- **Set session limits on the gateway.** Set Login Lifetime and Inactivity Logout in the gateway's Connection Settings so sessions don't stay open indefinitely.
- **Block logins from quarantined devices.** Select Block login for quarantined devices on the gateway, and quarantine lost or compromised endpoints.
:::

### Harden the configuration

::: checklist
- **Check device posture before granting access (Host Information Profile, GlobalProtect subscription).** Use HIP profiles in Security rules so only devices that meet your baseline reach internal apps. The gateway rechecks posture every hour.
- **Terminate VPN tunnels in their own zone and inspect that traffic.** Palo Alto recommends a separate zone such as `corp-vpn`. Write rules by user group and App-ID, with best-practice security profiles, as for any other zone.
- **Block known malicious IP addresses from reaching the portal and gateways (built-in external dynamic lists, Advanced Threat Prevention).** Deny traffic from the `Palo Alto Networks - Known malicious IP addresses` list ahead of the rules that allow GlobalProtect.
- **Set TLS 1.2 as the minimum on the portal and gateway (SSL/TLS service profile).** Set Min Version to TLSv1.2 in the SSL/TLS Service Profile each portal and gateway uses.
:::

### Monitor and detect

::: checklist
- **Forward GlobalProtect and authentication logs to your SIEM.** GlobalProtect events are in `Monitor > Logs > GlobalProtect`; authentication events from the authentication service stay in System logs. Forward both from `Device > Log Settings` (Essential Eight: multi-factor authentication).
- **Alert on bursts of failed GlobalProtect logins.** Many failures from one address, or one address trying many usernames, point to password spraying.
- **Alert on logins from unusual places or devices.** Watch for successful logins from new countries, unfamiliar host IDs or app versions, and failed HIP checks in HIP Match logs.
- **Investigate any unexpected reboot or maintenance mode.** Repeated exploitation of the 2026 SAML flaw reboots firewalls into maintenance mode.
- **Review VPN users, portal and gateway configurations every quarter.** Remove users who no longer need access, and check that authentication override, Clientless VPN and login page settings are still as you intend.
:::
