---
title: Dashboard (Meraki & Catalyst)
vendor: cisco
practice: networking
order: 4
---

Org-wide controls every customer applies once per Dashboard organisation, which manages Meraki devices and Catalyst devices onboarded to it: admin sign-in, roles, the API, audit, firmware tooling, licensing and templates. Device settings: [Meraki wireless](cisco-meraki-wireless.html), [Meraki switches](cisco-meraki-switches.html), [Meraki MX security and SD-WAN](cisco-meraki-mx.html).

## Discover

::: checklist
- **Keep a live inventory of every device in every organisation.** Organization > Configure > Inventory (Download); API `GET /organizations/{organizationId}/devices` (`model`, `firmware`, `productType`).
- **Track end of support per device.** Inventory: add the End of Support date column (gear icon; co-termination and subscription licensing). See [End-of-life hardware and software review](discover-end-of-life.html).
- **Track licence expiry in every organisation.** Organization > Configure > License Info; co-termination: a 30-day grace period after expiry, then the organisation shuts down and devices stop passing client traffic; Organization > Configure > Settings, Manage alerts: choose who receives licensing alerts; SAML admins receive no Meraki email.
- **Keep a register of every access path: admins, API keys, OAuth integrations and webhooks.** Organization > Configure > Administrators; Organization > Configure > API & Webhooks; Organization > Integrations > My Integrations.
:::

## Prioritise

::: checklist
- **Subscribe to Cisco PSIRT for Meraki MX, MR, MS, MG and MV.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory.
- **Watch firmware status.** Organization > Monitor > Firmware upgrades > Overview: networks in Warning (End of Firmware Maintenance within six months) or Critical (past it; may have security vulnerabilities).
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#networking). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Meraki Dashboard firmware upgrades.** Organization > Monitor > Firmware upgrades: every network's firmware and its status (Good, Warning, Critical, from the End of Firmware Maintenance date), bulk scheduling filtered by device type, version or status, rescheduling up to a month at a time; Automation > Workflows: "Schedule Firmware Upgrade for Networks by Tag". See [Patch and config automation](patch-automation.html).
- **Patch exploited flaws in hours, not weeks.** Schedule Upgrades: Perform the upgrade now, on every affected network at once; Meraki may schedule critical security updates on a shorter timeline; the advisory's workaround until then; a pre-approved emergency change for MX and other internet-facing devices: 48 hours. [Essential Eight timeframes](framework.html#e8). ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Review every upgrade Meraki schedules before it runs.** Organisation admins and alert recipients get email 7–14 days ahead; with no action it runs in the network's maintenance window; some networks don't get one scheduled, so check every network on Schedule Upgrades.
- **Upgrade in rings: lab, pilot, then production.** Network tags define the rings; validate the Recommended Release (the default for scheduled upgrades) before production.
- **Keep a rollback path.** Overview > Most recent upgrades > Rollback, within 14 days, to the previous version only.
:::

## Harden

### Dashboard access

::: checklist
- **Sign admins in with SAML SSO and enforce MFA in your IdP (Cisco Duo or your IdP).** Organization > Configure > Settings > Authentication: SAML SSO enabled; roles in Organization > Administrators > SAML administrator roles; SAML admins can't use the API or receive Meraki emails or alerts.
- **Keep at least two full organisation admins on a domain you control, one of them local (non-SAML) for break-glass.** Dashboard won't remove the last non-SAML organisation admin.
- **Local admins: force 2FA, strong passwords, account lockout and idle timeout.** Organization > Configure > Settings > Security: two-factor authentication (only Meraki Support can turn it off again), strong passwords with the 12-character minimum, used passwords; only idle timeout applies to SAML admins. If MFA, SAML or these settings are missing, your account is in Meraki's identity system upgrade: contact Meraki Support to apply them.
- **Local admins: restrict logins to your IP ranges.** Login IP ranges; doesn't apply to SAML admins.
- **Grant the narrowest role that does the job.** Organization > Configure > Administrators: organisation Full, Read-only or None; network or tag scope with Full, Read-only, Monitor-only or Guest ambassador; port management privileges for tagged switch ports; privileges add up, so the highest applies.
- **Partners: scoped network access, removed when the work ends.** Not organisation admin.
- **Decide whether Meraki Support may view the organisation, and record the decision.** Organization > Configure > Settings > Meraki Support Access: Block Meraki Support; unblock while a support case needs it.
:::

### API

::: checklist
- **API unused: issue no keys and revoke any that exist.** The API is enabled by default in every organisation, and Meraki documents no setting to turn it off.
- **Issue keys from a dedicated local admin with the narrowest role, not personal accounts.** A key inherits its admin's permissions in every organisation that admin can reach; a read-only admin's key can only read (GET); SAML admins can't generate keys.
- **Restrict API access to known IP ranges.** Organization > Configure > Settings: Login IP ranges (Dashboard and API, or API only). OAuth integrations bypass it; `getOrganizations` calls are exempt.
- **Vault and rotate keys on a set schedule; revoke a key when its owner changes.** Organization > Configure > API & Webhooks > API keys and access; keys never expire, even when the admin's password does; two per admin.
- **Use OAuth 2.0 integrations with minimum scopes for third-party tools; review them and webhooks quarterly.** Organization > Integrations > My Integrations: revoke unused integrations.
:::

### Configuration

::: checklist
- **Set an upgrade window on every network and keep beta firmware off.** API `PUT /networks/{networkId}/firmwareUpgrades`: `upgradeWindow`; `participateInNextBetaRelease` false unless a named pilot needs beta.
- **Opt in to Early Access features only on test networks; review opt-ins quarterly.** Organization > Early Access: limit scope to named networks; check opt-out eligibility first; API `GET /organizations/{organizationId}/earlyAccess/features/optIns`.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: use the Meraki Dashboard change log, change alerts and template overrides.** Organization > Monitor > Change log: time, admin, page, old and new value, kept two years (12 months in the EU); Network-wide > Configure > Alerts: "Configuration settings are changed"; local changes override a template until the network is unbound and rebound. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Bind like networks to configuration templates; test template changes on a staging network first.** Organization > Configuration templates: one template per site type; a change reaches every bound network.
- **Compare configuration changes with the baseline on a schedule.** API `GET /organizations/{organizationId}/configurationChanges` (`oldValue`, `newValue`). See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Re-baseline after each major firmware release.** Check the firmware changelog for new or changed defaults; update the templates and the baseline.
- **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes networks not bound to a template and local overrides.
:::

## Validate

::: checklist
- **Re-validate the security posture on a schedule (Meraki Dashboard).** Re-run the comparison with the baseline (`configurationChanges` API), review the change log and list networks not bound to a template; set and record a target; track the trend.
- **Send Dashboard events and configuration changes to a central platform (Splunk).** Syslog per network (Network-wide > Configure > General > Reporting) doesn't carry configuration changes; pull them with the `configurationChanges` API or send "Configuration settings are changed" alerts to an HTTPS webhook receiver (CA-signed certificate).
- **Alert on new admins and SAML or login setting changes.** In your SIEM, alert on `configurationChanges` API results for the Administrators and Settings pages.
- **Review API use for unknown admins, applications and source IPs.** Organization > Configure > API & Webhooks > API analytics; CSV export holds the last 100,000 requests.
- **Quarterly: review admins, roles, scope and SAML login history.** Organization > Configure > Administrators.
- **After each patch window, confirm every device reports the target firmware.** API `GET /organizations/{organizationId}/devices` (`firmware`); `GET /organizations/{organizationId}/firmware/upgrades/byDevice` for upgrade status.
- **Alert on any device not on its network's scheduled firmware.** Compare `firmware` per network with the approved version. See [Exposure validation](validate-exposure-tenable.html).
:::

::: sources
**Sources:** [Organization Settings](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Menu/Organization_Settings) · [Dashboard Administrators and Permissions](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Managing_Dashboard_Access/Managing_Dashboard_Administrators_and_Permissions) · [Configuring SAML Single Sign-on for Dashboard](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Managing_Dashboard_Access/Configuring_SAML_Single_Sign-on_for_Dashboard) · [Temporary changes to account management and security settings](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Managing_Dashboard_Access/Temporary_changes_to_account_management_and_security_settings_affecting_select_users) · [Large Scale Design Best Practice](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/Cisco_Meraki_Large_Scale_Design_Best_Practice)
· [Cisco Meraki Dashboard API](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Meraki_Dashboard_API) · [Meraki API: Authorization](https://developer.cisco.com/meraki/api-v1/authorization/) · [Meraki API: Get Organization Early Access Features Opt Ins](https://developer.cisco.com/meraki/api-v1/get-organization-early-access-features-opt-ins/)
· [Using the Organization Inventory](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Inventory_and_Devices/Using_the_Organization_Inventory) · [Co-Term License Problem: Out of Compliance](https://documentation.meraki.com/Platform_Management/Product_Information/Meraki_Licensing/Co-Termination_Licensing/Co-Term_License_Problem_-_Out_of_Compliance) · [Meraki API: Get Organization Devices](https://developer.cisco.com/meraki/api-v1/get-organization-devices/)
· [Managing Firmware Upgrades](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades) · [Meraki Firmware Release Process](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Meraki_Firmware_Release_Process) · [Managing Meraki Firmware Upgrades for Managed Services (CVD)](https://www.cisco.com/c/en/us/solutions/collateral/design-zone/cisco-validated-profiles/CVD-Meraki-Managed-Firmware-Upgrade-Governance-Guide.html) · [Meraki API: Get Organization Configuration Changes](https://developer.cisco.com/meraki/api-v1/get-organization-configuration-changes/) · [Meraki API: Get Organization Firmware Upgrades By Device](https://developer.cisco.com/meraki/api-v1/get-organization-firmware-upgrades-by-device/)
· [Meraki: Organization Change Log](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Change_Log) · [Meraki: Alerts and Notifications](https://documentation.meraki.com/General_Administration/Cross-Platform_Content/Alerts_and_Notifications) · [Meraki Device Reporting: Syslog, SNMP and API](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Monitoring_and_Reporting/Meraki_Device_Reporting_-_Syslog%2C_SNMP%2C_and_API) · [Meraki: Webhooks](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Webhooks) · [Meraki: Managing Multiple Networks with Configuration Templates](https://documentation.meraki.com/General_Administration/Templates_and_Config_Sync/Managing_Multiple_Networks_with_Configuration_Templates)
· [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management)
:::
