---
title: Catalyst in Meraki Dashboard
vendor: cisco
practice: networking
order: 3
---

Cloud Config: Dashboard holds the config. Device config: the switch keeps its CLI config, so also apply the [standalone checklist](cisco-catalyst-standalone.html).

## Patch

::: checklist
- **Cloud Config: schedule firmware upgrades on every network.**
- **Device config: schedule IOS XE upgrades in Dashboard, or patch on the CLI.** Install mode required. Max 50 switches per run; no ISSU, xFSU or automatic rollback.
- **Migrate switches off legacy Cloud Monitoring.** It ended 31 Mar 2026. Move to device or cloud configuration.
- **Turn on Security Advisories.** Early access: Organization > Early Access.
- **Cloud Config Smart Switches: deploy shields (Cisco Live Protect).** Security > Security Advisories > Live Protect Shields. C9350, C9550 on IOS XE 26.2.1+. Beta, included in Essentials; not available in device config mode. Check with Cisco for current device support.
- **Patch the Meraki tunnel information disclosure.** Catalyst 9200, 9300, MS390, CW9800H1 connected to Dashboard; no workaround. Check with `show meraki connect brief`. Fixed releases: [Current threats](current-threats-cisco.html#networking).
:::

## Dashboard access

::: checklist
- **SAML SSO with MFA (Cisco Duo).**
- **Two or more full organisation admins on a domain you control.**
- **Local accounts: enforce 2FA and login IP ranges.** These settings don't apply to SAML admins.
- **Scope admins to the networks they run.**
- **One vaulted local emergency admin.** For SAML failure only.
:::

## Hardening

::: checklist
- **Use Cloud Config where the feature set fits.** Required for Live Protect. Conversion wipes the local CLI config; reverting needs Meraki Support.
- **Device config switches: apply the [standalone checklist](cisco-catalyst-standalone.html).**
- **802.1X access policies (Cisco ISE).**
- **DHCP Guard and DAI; STP guard set to BPDU guard on access ports.** DHCP Guard and DAI are network-wide ("DHCP servers & ARP" page); DAI needs trusted uplinks. STP guard is per port.
- **Shut unused ports; isolate guest and IoT ports.**
:::

## Monitoring

::: checklist
- **Review the Dashboard change log.**
- **Event log and syslog to a central platform (Splunk).**
- **Alert on config changes and switches going offline.**
- **Quarterly: review API keys, integrations, admins and their scope.**
:::

::: sources
**Sources:** [Organization Settings](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Menu/Organization_Settings) · [Live Protect Configuration Guide](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide) · [cisco-sa-iosxe_infodis-6J847uEB](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-iosxe_infodis-6J847uEB) · [IOS XE upgrades, device config mode](https://documentation.meraki.com/Switching/Cloud_Management_with_IOS_XE/Operate_and_Maintain/Schedule_and_Monitor_IOS_XE_Firmware_Upgrades_for_Device_Config_Mode_Switches) · [Cloud Monitoring end of service](https://documentation.meraki.com/Cloud_Monitoring_for_Catalyst/End-of-Service_for_cloud_monitoring_and_onboarding_application)
:::
