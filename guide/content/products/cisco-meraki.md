---
title: Meraki organisations
vendor: cisco
practice: networking
order: 4
---

Organisation-wide: admin sign-in, Dashboard API, MX/MR/MS. Apply to every organisation.

## Dashboard access

::: checklist
- **SAML SSO with MFA (Cisco Duo).**
- **Local admins: force 2FA, account lockout and idle timeout.** Only idle timeout applies to SAML admins; enforce MFA in your IdP.
- **Local admins: restrict logins to your IP ranges.** Doesn't apply to SAML admins.
- **Two or more full organisation admins on a domain you control.**
- **Partners: scoped access, removed when the work ends.**
:::

## API

::: checklist
- **API unused: issue no keys and revoke any that exist.** The API is on by default, with no documented way to disable it.
- **Issue keys from service accounts, not personal accounts.**
- **Restrict API access to known IP ranges.** Organization > Settings: Login IP ranges (Dashboard and API, or API only). OAuth integrations bypass it.
- **Vault and rotate keys.** Keys never expire; max two per admin.
- **Quarterly: review OAuth integrations and webhooks.** Minimum scopes only.
:::

## Hardening

::: checklist
- **Schedule firmware upgrades on every network.**
- **MX: turn on intrusion prevention and malware protection.** Needs Advanced Security or Secure SD-WAN Plus.
- **WPA3-Enterprise (802.1X, Cisco ISE) on corporate SSIDs.**
- **802.1X on MS switch ports (Cisco ISE).**
- **Disable local status pages or set a strong password.** Network-wide > General. Password required on networks created after 1 Aug 2025.
:::

## Monitoring

::: checklist
- **Review the Dashboard change log.**
- **Event log and syslog to a central platform (Splunk).**
- **Alert on new admins and SAML or login setting changes.**
- **Alert on rogue APs and offline devices.**
- **Quarterly: review admins, roles and scope.**
:::

::: sources
**Sources:** [Organization Settings](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Menu/Organization_Settings) · [Dashboard Administrators and Permissions](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Managing_Dashboard_Access/Managing_Dashboard_Administrators_and_Permissions) · [Large Scale Design Best Practice](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/Cisco_Meraki_Large_Scale_Design_Best_Practice)
:::
