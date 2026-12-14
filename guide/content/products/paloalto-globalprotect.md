---
title: GlobalProtect
vendor: paloalto
practice: security
order: 31
---

GlobalProtect portals and gateways on PA-Series and VM-Series firewalls, and the app on endpoints. Moving remote access to the cloud? See [Prisma Access](paloalto-prisma-access.html).

::: warning
**One of the most attacked Palo Alto services.** Exploited: command injection (2024, firewall takeover); authentication override cookie bypass (2026, ransomware per CISA); SAML signature validation flaw that crashes or reboots SAML portals and gateways (2026). Fixed releases and workarounds: [Current threats](current-threats-paloalto.html#cybersecurity).
:::

## Discover

::: checklist
- **List every portal and gateway and where it listens.** `Network > GlobalProtect > Portals` and `Gateways` on each firewall or Panorama template: interface, IP address, zone. Add every public address to external scanning ([Attack surface and asset discovery](discover-attack-surface.html)).
- **Record the features each portal and gateway uses.** SAML, authentication override cookies, Clientless VPN, portal login page: advisories' Required Configuration sections key on these.
- **Track the app versions in use.** GlobalProtect logs: Client Version, Client OS and Client OS Version per Host ID. Version offered to users: `Device > GlobalProtect Client` (Currently Activated), or the GlobalProtect Client column in `Panorama > Managed Devices > Summary`.
:::

## Prioritise

::: checklist
- **Subscribe to PAN-OS and GlobalProtect App advisories.** [RSS feed](https://security.paloaltonetworks.com/rss.xml) into your ticketing tool, or email via Customer Support Portal preferences.
- **Match each new advisory and CISA KEV entry against your portals and gateways the same day.** Affected PAN-OS and app versions plus Required Configuration; record a decision and owner. Exploited = emergency change. ([Rapid Exposure Assessment](prioritise-rapid-exposure.html); [Current threats](current-threats-paloalto.html#cybersecurity))
:::

## Patch

::: checklist
- **Patch critical or exploited GlobalProtect flaws within 48 hours.** Fixed release from the latest advisory: [Current threats](current-threats-paloalto.html#cybersecurity). (E8: patch operating systems)
- **Can't patch yet? Apply the advisory's workarounds and Threat IDs.** Threat Prevention signatures are a stopgap, not a fix.
- **Keep the app on a supported version (`Device > GlobalProtect Client`).** 6.0 and 6.1 EoL 31 Dec 2025 (6.0 FIPS-CC mode and 6.1 on iOS, Android, ChromeOS: 31 Dec 2026). 6.2 EoL 30 Jun 2027. (E8: patch applications)
- **Auto-upgrade the app after a pilot.** Portal agent config: Allow User to Upgrade GlobalProtect App = Allow Transparently.
- **Pilot app upgrades by user group.** `Network > GlobalProtect > Portals > <portal> > Agent`: clone DEFAULT, add the pilot group in Config Selection Criteria, Allow Transparently, move it above DEFAULT; DEFAULT = Disallow until the pilot passes.
- **Pre-approve an emergency change for portal and gateway firewalls (E8: 48 hours).** Named approver and window agreed in advance; HA pairs one peer at a time ([firewall checklist](paloalto-ngfw.html)). ([Network firmware and appliance updates](patch-network-firmware.html))
:::

## Harden

### User authentication

::: checklist
- **MFA on every connection (SAML or RADIUS).** Portals and gateways support MFA only via SAML or RADIUS, not MFA vendor APIs. (E8: multi-factor authentication)
- **Device certificate plus user credentials on managed devices.** Keep Allow Authentication with User Credentials OR Client Certificate at its default, No (User Credentials AND Client Certificate Required); add a certificate profile.
- **Dedicated certificate for authentication override cookies, or turn them off.** Never reuse the portal or gateway certificate as Certificate to Encrypt/Decrypt Cookie. Short Cookie Lifetime: typical 24 hours (gateway), 15 days (portal).
- **Gateway session limits.** Login Lifetime and Inactivity Logout in the gateway's Connection Settings.
- **Block quarantined devices.** Gateway: Block login for quarantined devices. Quarantine lost or compromised endpoints.
:::

### Configuration

::: checklist
- **Disable the portal login page if users don't download the app from it.** `Network > GlobalProtect > Portals > <portal> > General`: Portal Login Page = Disable. Deploy the app with your software distribution tool.
- **Clientless VPN for one trusted app only, never multiple websites.** Page rewriting bypasses the browser's Same Origin Policy.
- **Check device posture (Host Information Profile, GlobalProtect subscription).** HIP profiles in Security rules. The gateway rechecks posture hourly.
- **Terminate tunnels in their own zone (e.g. `corp-vpn`).** Rules by user group and App-ID with best-practice security profiles.
- **Block known malicious IPs from the portal and gateways (built-in external dynamic lists, Advanced Threat Prevention).** Deny `Palo Alto Networks - Known malicious IP addresses` above the rules allowing GlobalProtect.
- **TLS 1.2 minimum on portal and gateway (SSL/TLS service profile).** Min Version TLSv1.2 in each profile they use.
:::

### Drift checks

::: checklist
- **Keep portal and gateway settings in Panorama templates and check they stay in sync.** `Panorama > Managed Devices > Summary`: Template status synchronised on every GlobalProtect firewall; investigate local overrides. ([Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html))
:::

## Validate

::: checklist
- **GlobalProtect and authentication logs to your SIEM.** GlobalProtect events: `Monitor > Logs > GlobalProtect`; authentication service events stay in System logs. Forward both from `Device > Log Settings`. (E8: multi-factor authentication)
- **Alert on bursts of failed logins.** Many failures from one address, or one address trying many usernames (password spraying).
- **Alert on logins from unusual places or devices.** New countries, unfamiliar host IDs or app versions, failed HIP checks in HIP Match logs.
- **Investigate unexpected reboots and maintenance mode.** Repeated exploitation of the 2026 SAML flaw causes them.
- **Quarterly: review VPN users and portal and gateway config.** Remove users who no longer need access; confirm authentication override, Clientless VPN and login page settings.
- **After each patch window, prove the fix landed.** Fixed release on every portal and gateway firewall in `Panorama > Managed Devices > Summary`; GlobalProtect logs show Client Version at or above the fixed app release; rescan portal and gateway addresses ([Exposure validation](validate-exposure-tenable.html)).
- **Where you rely on Threat IDs, prove they're active.** Apps and Threat content at or above the advisory's version; signature action block in the Vulnerability Protection profile on the rule allowing portal and gateway traffic (`Objects > Security Profiles > Vulnerability Protection > Exceptions`); hits in `Monitor > Logs > Threat`. PAN-OS 12.2.2+: PAN-OS Shield enabled (off by default).
:::

::: sources
**Sources:** [GlobalProtect Administrator's Guide](https://docs.paloaltonetworks.com/globalprotect/administration) (last revised March 2026) · [PAN-OS Administrator's Guide](https://docs.paloaltonetworks.com/ngfw/administration) · [Palo Alto advisory CVE-2026-0257: GlobalProtect Authentication Bypass](https://security.paloaltonetworks.com/CVE-2026-0257) · [Palo Alto advisory CVE-2026-0342: Improper Signature Validation](https://security.paloaltonetworks.com/CVE-2026-0342) · [End-of-Life Summary](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary) (GlobalProtect app) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Security advisories RSS feed](https://security.paloaltonetworks.com/rss.xml) · [Palo Alto advisory CVE-2024-0012 (Required Configuration, Threat IDs)](https://security.paloaltonetworks.com/CVE-2024-0012) · [GlobalProtect Log Fields](https://docs.paloaltonetworks.com/ngfw/administration/monitoring/use-syslog-for-monitoring/syslog-field-descriptions/globalprotect-log-fields) · [Managing the GlobalProtect App Software](https://docs.paloaltonetworks.com/ngfw/help/12-1/globalprotect/device-globalprotect-client/managing-the-globalprotect-agent-software) · [Managed Firewall Information](https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-managed-devices-summary/managed-firewall-information) · [Stagger GlobalProtect App Updates](https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-mobile-users/mobile-users-globalprotect/globalprotect-app-upgrades/stagger-globalprotect-app-updates-panorama) · [GlobalProtect Portals Agent App Tab](https://docs.paloaltonetworks.com/ngfw/help/12-1/globalprotect/network-globalprotect-portals/globalprotect-portals-agent-configuration-tab/globalprotect-portals-agent-app-tab) · [Create Threat Exceptions](https://docs.paloaltonetworks.com/advanced-threat-prevention/administration/configure-threat-prevention/create-threat-exceptions) · [PAN-OS Shield](https://docs.paloaltonetworks.com/ngfw/administration/security-settings/panos-shield)
:::
