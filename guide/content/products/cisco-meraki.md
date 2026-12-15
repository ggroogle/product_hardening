---
title: Meraki organisations
vendor: cisco
practice: networking
order: 5
---

Organisation-wide: admin sign-in, Dashboard API, MX/MR/MS. Apply to every organisation.

## Discover

::: checklist
- **Keep a live inventory of every device in every organisation.** Organization > Configure > Inventory (Download); API `GET /organizations/{organizationId}/devices` (`model`, `firmware`, `productType`).
- **Track end of support per device.** Inventory: add the End of Support date column (gear icon; co-termination and subscription licensing). See [End-of-life hardware and software review](discover-end-of-life.html).
- **Confirm only intended MX services face the internet.** External scan of MX WAN addresses: client VPN, port forwards, local status pages. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Subscribe to Cisco PSIRT for Meraki MX, MR, MS, MG and MV.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory.
- **Watch firmware status.** Organization > Monitor > Firmware upgrades > Overview: networks in Warning or Critical (end of firmware maintenance).
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#networking). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Meraki Dashboard firmware upgrades.** Organization > Monitor > Firmware upgrades: every network's firmware and its status (Good, Warning, Critical, from the End of Firmware Maintenance date), bulk scheduling filtered by device type, version or status, rescheduling up to a month at a time. See [Patch and config automation](patch-automation.html).
- **Patch exploited flaws in hours, not weeks.** Schedule Upgrades: Perform the upgrade now, on every affected network at once; the advisory's workaround until then; a pre-approved emergency change for MX and other internet-facing devices: 48 hours. [Essential Eight timeframes](framework.html#e8). ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Upgrade switch networks in stages.** Staged upgrades for a single switch network: Switch > Staged Upgrades. Not for template-bound networks. See [Network firmware and appliance updates](patch-network-firmware.html).
- **Keep a rollback path.** Overview > Most recent upgrades > Rollback, within 14 days, to the previous version only.
:::

## Harden

### Dashboard access

::: checklist
- **SAML SSO with MFA (Cisco Duo).**
- **Local admins: force 2FA, account lockout and idle timeout.** Only idle timeout applies to SAML admins; enforce MFA in your IdP.
- **Local admins: restrict logins to your IP ranges.** Doesn't apply to SAML admins.
- **Two or more full organisation admins on a domain you control.**
- **Partners: scoped access, removed when the work ends.**
:::

### API

::: checklist
- **API unused: issue no keys and revoke any that exist.** The API is on by default, with no documented way to disable it.
- **Issue keys from service accounts, not personal accounts.**
- **Restrict API access to known IP ranges.** Organization > Settings: Login IP ranges (Dashboard and API, or API only). OAuth integrations bypass it.
- **Vault and rotate keys.** Keys never expire; max two per admin.
- **Quarterly: review OAuth integrations and webhooks.** Minimum scopes only.
:::

### Configuration

::: checklist
- **Schedule firmware upgrades on every network.**
- **MX: turn on intrusion prevention and malware protection.** Needs Advanced Security or Secure SD-WAN Plus.
- **WPA3-Enterprise (802.1X, Cisco ISE) on corporate SSIDs.**
- **802.1X on MS switch ports (Cisco ISE).**
- **Disable local status pages or set a strong password.** Network-wide > General. Password required on networks created after 1 Aug 2025.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: use the Meraki Dashboard change log, change alerts and template overrides.** Organization > Monitor > Change log: time, admin, page, old and new value, kept two years (12 months in the EU); Network-wide > Configure > Alerts: "Configuration settings are changed"; local changes override a template until the network is unbound and rebound. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Bind like networks to configuration templates.** Organization > Configuration templates.
- **Compare configuration changes with the baseline on a schedule.** API `GET /organizations/{organizationId}/configurationChanges` (`oldValue`, `newValue`). See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Re-baseline after each major firmware release.** Check the firmware changelog for new or changed defaults; update the templates and the baseline.
- **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes networks not bound to a template and local overrides.
:::

## Validate

::: checklist
- **Re-validate the security posture on a schedule (Meraki Dashboard).** Re-run the comparison with the baseline (`configurationChanges` API), review the change log and list networks not bound to a template; set and record a target; track the trend.
- **Event log and syslog to a central platform (Splunk).**
- **Alert on new admins and SAML or login setting changes.**
- **Alert on rogue APs and offline devices.**
- **Quarterly: review admins, roles and scope.**
- **After each patch window, confirm every device reports the target firmware.** API `GET /organizations/{organizationId}/devices` (`firmware`); `GET /organizations/{organizationId}/firmware/upgrades/byDevice` for upgrade status.
- **Alert on any device not on its network's scheduled firmware.** Compare `firmware` per network with the approved version. See [Exposure validation](validate-exposure-tenable.html).
:::

::: sources
**Sources:** [Organization Settings](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Menu/Organization_Settings) · [Dashboard Administrators and Permissions](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Managing_Dashboard_Access/Managing_Dashboard_Administrators_and_Permissions) · [Large Scale Design Best Practice](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/Cisco_Meraki_Large_Scale_Design_Best_Practice)
· [Using the Organization Inventory](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Inventory_and_Devices/Using_the_Organization_Inventory) · [Meraki API: Get Organization Devices](https://developer.cisco.com/meraki/api-v1/get-organization-devices/) · [Managing Firmware Upgrades](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades) · [Meraki Switching Firmware Upgrades (staged upgrades)](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Meraki_Switching_Firmware_Upgrades) · [Meraki API: Get Organization Configuration Changes](https://developer.cisco.com/meraki/api-v1/get-organization-configuration-changes/) · [Meraki API: Get Organization Firmware Upgrades By Device](https://developer.cisco.com/meraki/api-v1/get-organization-firmware-upgrades-by-device/) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Meraki: Organization Change Log](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Change_Log) · [Meraki: Alerts and Notifications](https://documentation.meraki.com/General_Administration/Cross-Platform_Content/Alerts_and_Notifications) · [Meraki: Managing Multiple Networks with Configuration Templates](https://documentation.meraki.com/General_Administration/Templates_and_Config_Sync/Managing_Multiple_Networks_with_Configuration_Templates)
:::
