---
title: Cisco video devices (RoomOS)
vendor: cisco
practice: collaboration
order: 38
---

Board, Desk and Room Series on RoomOS, registered to Control Hub or on-premises. Settings are RoomOS `xConfiguration` paths; live reference: [roomos.cisco.com/xapi](https://roomos.cisco.com/xapi).

## Patch

::: checklist
- **Register devices to Control Hub for automatic updates.**
- **Upgrade on-premises-registered devices every quarter.** They don't update themselves.
- **Replace devices past end of software support.**
- **Remove unknown macros, extensions and integrations.**
- **Factory reset before reuse or disposal.** `xCommand SystemUnit FactoryReset` without `Keep`, so certificates, uploaded files and settings are all removed.
:::

## Admin access

::: checklist
- **Strong, unique admin passphrase on every device.** Current RoomOS forces one at first sign-in; check older devices for blank or shared passphrases.
- **Lock the Settings menu behind the admin passphrase.** `UserInterface SettingsMenu Mode: Locked` (default `Unlocked`).
- **Remove unused local user accounts.**
- **Web interface off, or HTTPS only.** `NetworkServices HTTP Mode: Off` or `HTTPS`.
- **SSH and SNMP off unless in use.** `NetworkServices SSH Mode: Off` (default `On`); `NetworkServices SNMP Mode: Off`.
:::

## Hardening

::: checklist
- **Keep auto-answer off.** `Conference AutoAnswer Mode: Off` is the default; check nobody turned it on.
- **Accept SIP calls only from the registrar.** `SIP ListenPort: Off`.
- **802.1X on device switch ports; shut unused ports.** RoomOS has no PC-port setting and doesn't pass traffic between its LAN and peripheral ports, so control access at the switch. Desk phones: [Unified CM](cisco-unified-cm.html).
- **Own network segment (Cisco ISE profiling).** Apart from user and server networks.
:::

## Monitoring

::: checklist
- **Device audit logs to your SIEM (Splunk).**
- **Alert on admin logins and configuration changes.**
- **Alert when devices go offline or reset.** A reset can wipe settings you rely on.
- **Weekly: check device health in Control Hub.** Out-of-date devices and reported problems.
- **Quarterly: review device inventory and owners.** Every device has a known location and owner.
:::

::: sources
**Sources:** [Cisco Board, Desk, and Room Series API Reference Guide (RoomOS 26.2)](https://www.cisco.com/c/dam/en/us/td/docs/telepresence/endpoint/roomos-2602/api-reference-guide-roomos-2602.pdf) · [Add certificates on Board, Desk, and Room Series devices](https://help.webex.com/en-us/article/n959q76)
:::
