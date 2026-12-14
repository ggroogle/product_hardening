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
- **Register devices to Control Hub for automatic updates.**
- **Upgrade on-premises-registered devices every quarter.** They don't update themselves.
- **Replace devices past end of software support.**
- **Remove unknown macros, extensions and integrations.**
- **Factory reset before reuse or disposal.** `xCommand SystemUnit FactoryReset` without `Keep`, so certificates, uploaded files and settings are all removed.
- **Pilot each release before the estate.** Devices > Software > Management: Advanced Software Upgrade; put pilot devices on the Trial channel, then pin the tested release to the Stable channel.
- **On-premises devices: turn on cloud upgrades.** Webex Edge for Devices: `Webex CloudUpgrades Mode: On`. See [Network firmware and appliance updates](patch-network-firmware.html).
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

### Drift

::: checklist
- **Apply settings through Control Hub configuration templates; re-apply after changes.** Devices: configuration templates. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
:::

## Validate

::: checklist
- **Device audit logs to your SIEM (Splunk).**
- **Alert on admin logins and configuration changes.**
- **Alert when devices go offline or reset.** A reset can wipe settings you rely on.
- **Weekly: check device health in Control Hub.** Out-of-date devices and reported problems.
- **Quarterly: review device inventory and owners.** Every device has a known location and owner.
- **After each release, confirm every device moved to it.** Devices list: Software Lifecycle and Software upgrade channel columns; Devices > Software tab. See [Exposure validation](validate-exposure-tenable.html).
:::

::: sources
**Sources:** [Cisco Board, Desk, and Room Series API Reference Guide (RoomOS 26.2)](https://www.cisco.com/c/dam/en/us/td/docs/telepresence/endpoint/roomos-2602/api-reference-guide-roomos-2602.pdf) · [Add certificates on Board, Desk, and Room Series devices](https://help.webex.com/en-us/article/n959q76)
· [Devices page in Control Hub](https://help.webex.com/z3elky/Devices-page-in-Control-Hub) · [RoomOS software upgrades](https://help.webex.com/en-us/article/idba5c/RoomOS-software-upgrades) · [Webex Edge for Devices](https://help.webex.com/en-us/cy2l2z/Webex-Edge-for-Devices) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
:::
