---
title: Cisco video devices (RoomOS)
vendor: cisco
practice: collaboration
order: 38
---

Board, Desk and Room Series on RoomOS, registered to Control Hub or on-premises. Settings are RoomOS `xConfiguration` paths; live reference: [roomos.cisco.com/xapi](https://roomos.cisco.com/xapi).

## Discover

::: checklist
- **Keep a live inventory of every device, model and software lifecycle.** Control Hub > Devices: add Software Lifecycle and Software upgrade channel columns; select devices > Edit > Export device information to CSV.
- **Bring on-premises devices into Control Hub.** Webex Edge for Devices.
- **Track end of software support.** Software Lifecycle column. See [End-of-life hardware and software review](discover-end-of-life.html).
- **Confirm any device web interface or SSH isn't reachable from the internet.** External scan of your public ranges. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Subscribe to RoomOS advisories.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory.
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#collaboration). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Webex Control Hub software channels.** Cloud-registered devices upgrade automatically (Stable by default) and check for new software every 15 minutes; Devices > Software shows channels, device counts and the release schedule. On-premises registered devices: Webex Edge for Devices with cloud upgrades (`Webex CloudUpgrades Mode: On`; off by default). See [Patch and config automation](patch-automation.html).
- **Patch exploited flaws in hours, not weeks.** Cloud-registered devices take Cisco's critical patches, which can arrive without notice; with Advanced Software Upgrade, select the fixed release and install immediately (devices online and idle); on-premises devices without cloud upgrades need a pre-approved emergency change. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Upgrade on-premises devices without cloud upgrades on a set schedule.** They don't update themselves; set and record a target. See [Network firmware and appliance updates](patch-network-firmware.html).
- **Replace devices past end of software support.**
- **Remove unknown macros, extensions and integrations.**
- **Factory reset before reuse or disposal.** `xCommand SystemUnit FactoryReset` without `Keep`, so certificates, uploaded files and settings are all removed.
- **Pilot each release before the estate.** Devices > Software > Management: Advanced Software Upgrade; put pilot devices on the Trial channel, then pin the tested release to the Stable channel.
- **Alert before a pinned release expires.** Alerts center > Manage > All rules > Create rule (Software version expiry). Releases expire six months after release; the channel then reverts to automatic upgrades.
:::

## Harden

### Admin access

::: checklist
- **Strong, unique admin passphrase on every device.** Current RoomOS forces one at first sign-in; check older devices for blank or shared passphrases.
- **Lock the Settings menu behind the admin passphrase.** `UserInterface SettingsMenu Mode: Locked` (default `Unlocked`).
- **Remove unused local user accounts.**
- **Web interface off, or HTTPS only.** `NetworkServices HTTP Mode: Off` or `HTTPS`.
- **SSH and SNMP off unless in use.** `NetworkServices SSH Mode: Off` (default `On`); `NetworkServices SNMP Mode: Off`.
:::

### Configuration

::: checklist
- **Keep auto-answer off.** `Conference AutoAnswer Mode: Off` is the default; check nobody turned it on.
- **Accept SIP calls only from the registrar.** `SIP ListenPort: Off`.
- **802.1X on device switch ports; shut unused ports.** RoomOS has no PC-port setting and doesn't pass traffic between its LAN and peripheral ports, so control access at the switch. Desk phones: [Unified CM](cisco-unified-cm.html).
- **Own network segment (Cisco ISE profiling).** Apart from user and server networks.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: set Control Hub configuration defaults.** Devices > Settings > Configuration Defaults, and per location; new devices inherit them; device settings override location and organisation, and Control Hub marks values that differ from defaults. Cloud-registered or Edge for Devices with Control Hub-managed configurations. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Apply settings through Control Hub configuration templates; re-apply after changes.** Devices: configuration templates. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Re-baseline after each RoomOS release.** Settings left on Default follow the device default, which can change in a software update; check the release notes and update the defaults.
- **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes every device-level override.
:::

## Validate

::: checklist
- **Device audit logs to your SIEM (Splunk).**
- **Alert on admin logins and configuration changes.**
- **Alert when devices go offline or reset.** A reset can wipe settings you rely on.
- **Weekly: check device health in Control Hub.** Out-of-date devices and reported problems.
- **Quarterly: review device inventory and owners.** Every device has a known location and owner.
- **After each release, confirm every device moved to it.** Devices list: Software Lifecycle and Software upgrade channel columns; Devices > Software tab. See [Exposure validation](validate-exposure-tenable.html).
- **Re-validate the security posture on a schedule (Control Hub).** Review devices with values that differ from defaults and re-apply templates; set and record a target; track the trend.
:::

::: sources
**Sources:** [Cisco Board, Desk, and Room Series API Reference Guide (RoomOS 26.2)](https://www.cisco.com/c/dam/en/us/td/docs/telepresence/endpoint/roomos-2602/api-reference-guide-roomos-2602.pdf) · [Add certificates on Board, Desk, and Room Series devices](https://help.webex.com/en-us/article/n959q76)
· [Devices page in Control Hub](https://help.webex.com/z3elky/Devices-page-in-Control-Hub) · [RoomOS software upgrades](https://help.webex.com/en-us/article/idba5c/RoomOS-software-upgrades) · [Webex Edge for Devices](https://help.webex.com/en-us/cy2l2z/Webex-Edge-for-Devices) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Device configurations for Board, Desk, and Room Series devices](https://help.webex.com/en-us/article/n5pqqcm)
:::
