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

## Patch

::: checklist
- **Patch critical or exploited GlobalProtect flaws within 48 hours.** Fixed release from the latest advisory: [Current threats](current-threats-paloalto.html#cybersecurity). (E8: patch operating systems)
- **Can't patch yet? Apply the advisory's workarounds and Threat IDs.** Threat Prevention signatures are a stopgap, not a fix.
- **Keep the app on a supported version (`Device > GlobalProtect Client`).** 6.0 and 6.1 EoL 31 Dec 2025 (6.0 FIPS-CC mode and 6.1 on iOS, Android, ChromeOS: 31 Dec 2026). 6.2 EoL 30 Jun 2027. (E8: patch applications)
- **Auto-upgrade the app after a pilot.** Portal agent config: Allow User to Upgrade GlobalProtect App = Allow Transparently.
:::

## User authentication

::: checklist
- **MFA on every connection (SAML or RADIUS).** Portals and gateways support MFA only via SAML or RADIUS, not MFA vendor APIs. (E8: multi-factor authentication)
- **Device certificate plus user credentials on managed devices.** Keep Allow Authentication with User Credentials OR Client Certificate at its default, No (User Credentials AND Client Certificate Required); add a certificate profile.
- **Dedicated certificate for authentication override cookies, or turn them off.** Never reuse the portal or gateway certificate as Certificate to Encrypt/Decrypt Cookie. Short Cookie Lifetime: typical 24 hours (gateway), 15 days (portal).
- **Gateway session limits.** Login Lifetime and Inactivity Logout in the gateway's Connection Settings.
- **Block quarantined devices.** Gateway: Block login for quarantined devices. Quarantine lost or compromised endpoints.
:::

## Hardening

::: checklist
- **Disable the portal login page if users don't download the app from it.** `Network > GlobalProtect > Portals > <portal> > General`: Portal Login Page = Disable. Deploy the app with your software distribution tool.
- **Clientless VPN for one trusted app only, never multiple websites.** Page rewriting bypasses the browser's Same Origin Policy.
- **Check device posture (Host Information Profile, GlobalProtect subscription).** HIP profiles in Security rules. The gateway rechecks posture hourly.
- **Terminate tunnels in their own zone (e.g. `corp-vpn`).** Rules by user group and App-ID with best-practice security profiles.
- **Block known malicious IPs from the portal and gateways (built-in external dynamic lists, Advanced Threat Prevention).** Deny `Palo Alto Networks - Known malicious IP addresses` above the rules allowing GlobalProtect.
- **TLS 1.2 minimum on portal and gateway (SSL/TLS service profile).** Min Version TLSv1.2 in each profile they use.
:::

## Monitoring

::: checklist
- **GlobalProtect and authentication logs to your SIEM.** GlobalProtect events: `Monitor > Logs > GlobalProtect`; authentication service events stay in System logs. Forward both from `Device > Log Settings`. (E8: multi-factor authentication)
- **Alert on bursts of failed logins.** Many failures from one address, or one address trying many usernames (password spraying).
- **Alert on logins from unusual places or devices.** New countries, unfamiliar host IDs or app versions, failed HIP checks in HIP Match logs.
- **Investigate unexpected reboots and maintenance mode.** Repeated exploitation of the 2026 SAML flaw causes them.
- **Quarterly: review VPN users and portal and gateway config.** Remove users who no longer need access; confirm authentication override, Clientless VPN and login page settings.
:::

::: sources
**Sources:** [GlobalProtect Administrator's Guide](https://docs.paloaltonetworks.com/globalprotect/administration) (last revised March 2026) · [PAN-OS Administrator's Guide](https://docs.paloaltonetworks.com/ngfw/administration) · [Palo Alto advisory CVE-2026-0257: GlobalProtect Authentication Bypass](https://security.paloaltonetworks.com/CVE-2026-0257) · [Palo Alto advisory CVE-2026-0342: Improper Signature Validation](https://security.paloaltonetworks.com/CVE-2026-0342) · [End-of-Life Summary](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary) (GlobalProtect app) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model)
:::
