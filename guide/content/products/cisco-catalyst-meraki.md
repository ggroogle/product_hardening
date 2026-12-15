---
title: Catalyst in Meraki Dashboard
vendor: cisco
practice: networking
order: 3
---

Cloud Config: Dashboard holds the config. Device config: the switch keeps its CLI config, so also apply the [standalone checklist](cisco-catalyst-standalone.html).

## Discover

::: checklist
- **Keep a live inventory of every switch, model and firmware (Meraki Dashboard).** Organization > Configure > Inventory (Download); API `GET /organizations/{organizationId}/devices` (`model`, `firmware`).
- **Track end of support per switch.** Inventory: add the End of Support date column (gear icon; co-termination and subscription licensing). See [End-of-life hardware and software review](discover-end-of-life.html).
- **Confirm switch local management on device config switches isn't reachable from the internet.** External scan of your public ranges. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Subscribe to IOS XE and Meraki advisories.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory.
- **Check device config releases in the Cisco Software Checker.** IOS XE release from the inventory.
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#networking). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Meraki Dashboard firmware upgrades for every switch.** Organization > Monitor > Firmware upgrades: every network's firmware and status (Good, Warning, Critical), bulk scheduling filtered by device type, version or status, upgrade now or later. Device config switches: Schedule upgrades with Configuration Source: Device. See [Patch and config automation](patch-automation.html).
- **Shield first, then patch (Cisco Live Protect).** Cloud Config C9350 and C9550 Smart Switches on IOS XE 26.2.1+; beta in early access (turn on Security Advisories, below), included in Essentials; not available in device config mode; Security > Security Advisories > Live Protect Shields, ••• > Deploy available; Monitor then Enforce mode (Promote to Enforcing); no reboot; it buys time to patch in the planned window, not instead of patching; retire (deactivate) the shield once the fixed release is installed. Check with Cisco for current device support.
- **Patch exploited flaws in hours, not weeks.** Schedule Upgrades: upgrade now, on every affected network at once; Cloud Config Smart Switches: the Live Protect shield above as the interim mitigation, otherwise the advisory's workaround; a pre-approved emergency change. Internet-facing network devices: 48 hours. [Essential Eight timeframes](framework.html#e8). Check with Cisco for current device support. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Device config: schedule IOS XE upgrades in Dashboard, or patch on the CLI.** Install mode required. Max 50 switches per run; no ISSU, xFSU or automatic rollback.
- **Migrate switches off legacy Cloud Monitoring.** It ended 31 Mar 2026. Move to device or cloud configuration.
- **Turn on Security Advisories.** Early access: Organization > Early Access.
- **Patch the Meraki tunnel information disclosure.** Catalyst 9200, 9300, MS390, CW9800H1 connected to Dashboard; no workaround. Check with `show meraki connect brief`. Fixed releases: [Current threats](current-threats-cisco.html#networking).
- **Stage Cloud Config upgrades in groups.** Organization > Monitor > Firmware upgrades > Schedule Upgrades, staged upgrades for a single switch network; edit groups under Switch > Staged Upgrades. Not for template-bound networks; device config switches go in their own group. See [Network firmware and appliance updates](patch-network-firmware.html).
- **Cloud Config: roll back a bad staged upgrade.** Rollback/Cancel with a scheduled time returns started groups to the pre-upgrade firmware.
:::

## Harden

### Dashboard access

::: checklist
- **SAML SSO with MFA (Cisco Duo).**
- **Two or more full organisation admins on a domain you control.**
- **Local accounts: enforce 2FA and login IP ranges.** These settings don't apply to SAML admins.
- **Scope admins to the networks they run.**
- **One vaulted local emergency admin.** For SAML failure only.
:::

### Configuration

::: checklist
- **Use Cloud Config where the feature set fits.** Required for Live Protect. Conversion wipes the local CLI config; reverting needs Meraki Support.
- **Device config switches: apply the [standalone checklist](cisco-catalyst-standalone.html).**
- **802.1X access policies (Cisco ISE).**
- **DHCP Guard and DAI; STP guard set to BPDU guard on access ports.** DHCP Guard and DAI are network-wide ("DHCP servers & ARP" page); DAI needs trusted uplinks. STP guard is per port.
- **Shut unused ports; isolate guest and IoT ports.**
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: use the Meraki Dashboard change log and change alerts.** Organization > Monitor > Change log: time, admin, page, old and new value, kept two years (12 months in the EU); Network-wide > Configure > Alerts: "Configuration settings are changed" for any Dashboard change. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Compare configuration changes with the baseline on a schedule.** API `GET /organizations/{organizationId}/configurationChanges` (`oldValue`, `newValue`); Organization > Change log. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Device config switches: diff the running config.** `show archive config differences`; see the [standalone checklist](cisco-catalyst-standalone.html).
- **Re-baseline after each major switch firmware release.** Check the firmware changelog for new or changed defaults; update the baseline used for the change-log comparison.
- **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes ports or networks left off the standard settings.
:::

## Validate

::: checklist
- **Re-validate the security posture on a schedule (Meraki Dashboard).** Re-run the comparison with the baseline (`configurationChanges` API) and review the change log; set and record a target; track the number of unapproved changes.
- **Event log and syslog to a central platform (Splunk).**
- **Alert on config changes and switches going offline.**
- **Treat shield hits as attack signals (Cisco Live Protect).** Security > Security Advisories > Live Protect Shields: hit counters (up to 15 minutes to appear); CLI: `show platform software live-protect shield`; investigate the source. Check with Cisco for current device support.
- **Quarterly: review API keys, integrations, admins and their scope.**
- **After each patch window, confirm every switch reports the fixed release.** API `GET /organizations/{organizationId}/devices` (`firmware`); Organization > Monitor > Firmware upgrades.
- **Alert on any switch not on its network's scheduled firmware.** Compare `firmware` per network with the approved version. See [Exposure validation](validate-exposure-tenable.html).
:::

::: sources
**Sources:** [Organization Settings](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Menu/Organization_Settings) · [Live Protect Configuration Guide](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide) · [cisco-sa-iosxe_infodis-6J847uEB](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-iosxe_infodis-6J847uEB) · [IOS XE upgrades, device config mode](https://documentation.meraki.com/Switching/Cloud_Management_with_IOS_XE/Operate_and_Maintain/Schedule_and_Monitor_IOS_XE_Firmware_Upgrades_for_Device_Config_Mode_Switches) · [Cloud Monitoring end of service](https://documentation.meraki.com/Cloud_Monitoring_for_Catalyst/End-of-Service_for_cloud_monitoring_and_onboarding_application) · [Release Notes for Cisco C9350 Series Smart Switches, Release Cisco IOS XE 26.2.x](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/release-notes/c9350-series-smart-switches-release-notes-262x.html) · [Cisco Trust Center: Live Protect](https://www.cisco.com/site/us/en/about/trust-center/live-protect.html)
· [Using the Organization Inventory](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Inventory_and_Devices/Using_the_Organization_Inventory) · [Meraki API: Get Organization Devices](https://developer.cisco.com/meraki/api-v1/get-organization-devices/) · [Meraki Switching Firmware Upgrades (staged upgrades)](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Meraki_Switching_Firmware_Upgrades) · [Meraki API: Get Organization Configuration Changes](https://developer.cisco.com/meraki/api-v1/get-organization-configuration-changes/) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Managing Firmware Upgrades](https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Meraki: Organization Change Log](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Change_Log) · [Meraki: Alerts and Notifications](https://documentation.meraki.com/General_Administration/Cross-Platform_Content/Alerts_and_Notifications)
:::
