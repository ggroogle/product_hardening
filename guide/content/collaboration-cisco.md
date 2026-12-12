---
title: Cisco collaboration
short: Cisco collaboration
order: 40
eyebrow: Collaboration · Cisco
description: Hardening checklists for Cisco Unified CM, Webex Calling, Dedicated Instance, Webex Contact Center, RoomOS video devices and the calling edge, with a focus on admin access and toll fraud.
---

Your calling and collaboration platforms carry live conversations, call recordings and a direct line to the public telephone network. A weak admin password or an open dial plan can lead to eavesdropping, data loss or a large toll fraud bill. Check Expressway and CUBE first, because they face the internet.

Who patches what depends on how you deploy. Cisco patches Webex cloud services, Dedicated Instance applications and cloud-registered devices. You (or your managed service provider) patch on-premises servers, gateways and on-premises-registered devices.

Start with the at-a-glance table, then work through the checklist for each environment you run. Each checklist has four groups of controls. For actively exploited flaws and the fixed releases that close them, see [Current threats](current-threats-cisco.html#collaboration).

## At a glance {#at-a-glance}

| Environment | Start with |
|---|---|
| [Unified Communications Manager](#unified-cm) (on-premises) | Bar international (0011) and premium (19xx) calls by default.<br>Encrypt calls with mixed mode or SIP OAuth and encrypted profiles.<br>Require SSO with MFA for every admin login (Cisco Duo).<br>Lock voicemail PINs, Unity Connection restriction tables and off-net transfers.<br>Back up with DRS, or a validated backup tool such as [Backup Assure](add-ons-cisco.html#backup-assure) (third-party). |
| [Webex Calling](#webex-calling) (cloud) | Require SSO with MFA for Control Hub admins (Cisco Duo).<br>Keep full administrators to a few people.<br>Keep international and premium calls blocked in outgoing permissions.<br>Set voicemail PIN rules. |
| [Webex Calling Dedicated Instance](#dedicated-instance) | Bar international and premium calls in the dial plan.<br>Require SSO with MFA for every admin login (Cisco Duo).<br>Lock voicemail PINs and Unity Connection restriction tables.<br>Harden the PSTN gateways linked to Dedicated Instance. |
| [Webex Contact Center](#contact-center) | Allow transfers and outdial to approved numbers only.<br>Require SSO with MFA for agents and admins.<br>Pause recording while customers give card details.<br>Narrow admin and supervisor roles. |
| [Cisco video devices (RoomOS)](#video-devices) | Set a strong, unique admin passphrase on every device.<br>Turn off web and SSH access if unused.<br>Authenticate devices to the network with 802.1X.<br>Keep software current. |
| [Calling edge: Expressway, CUBE and Local Gateway](#calling-edge) | Stop unauthenticated callers reaching PSTN or internal numbers (Expressway call policy).<br>Turn on Expressway automated intrusion protection and harden MRA.<br>Open only the firewall ports you need.<br>Limit the CUBE trusted list to your carrier, Unified CM and Webex Calling. |

## Security add-ons {#add-ons}

These add-ons strengthen the controls below, whether your calling is on-premises or in Webex. Splunk in particular flags toll fraud as it happens, not when the phone bill arrives.

| Add-on | What it does here |
|---|---|
| [Cisco Duo](add-ons-cisco.html#duo) | Enforces SSO and MFA for Webex users and for Unified CM and Control Hub admins. |
| [Cisco ISE](add-ons-cisco.html#ise) | Profiles phones and video devices and keeps them on their own network segment. |
| [Pro Pack for Control Hub](add-ons-cisco.html#pro-pack) | Adds collaboration restrictions, Hybrid Data Security and Bring Your Own Main Key for Webex. |
| [Extended Security Pack](add-ons-cisco.html#extended-security-pack) | Scans files shared in Webex App for malware and adds Cloudlock DLP (CASB) for Webex content. |
| [Backup Assure](add-ons-cisco.html#backup-assure) (third-party) | Backs up Unified CM, Unity Connection and UCCX, and validates each backup. A product of Backup Assure Pty Ltd, not Cisco. |
| [Splunk](add-ons-cisco.html#splunk) | Analyses call records and admin logs, and alerts on unusual international calling. |

## Unified Communications Manager {#unified-cm}

This checklist covers on-premises Cisco Unified Communications Manager (Unified CM) clusters, with Unity Connection and IM and Presence. Apply it to every cluster you or your managed service provider run.

::: sources
**Sources:** [Security Guide for Cisco Unified Communications Manager, Release 15 and SUs](https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/security/15_0/cucm_b_security-guide-release-15.html) · [Preferred Architecture for Cisco Collaboration 15 On-Premises Deployments, Design Overview](https://www.cisco.com/c/dam/en/us/td/docs/solutions/PA/overview/15x/clbpa15x.pdf)
:::

### Patch and encrypt

::: checklist
- **Upgrade Unified CM, Unity Connection and IM and Presence to a supported SU.** Plan upgrades so every node in the cluster stays on a release Cisco still patches.
- **Replace releases past end of software maintenance.** Releases that no longer get security fixes leave known flaws open.
- **Check every node against Cisco security advisories.** Upgrade to the fixed release in the latest Cisco hardening advisory; see [Current threats](current-threats-cisco.html#collaboration). Include any Engineering Special (ES) builds in the check.
- **Encrypt signalling and media with mixed mode, or SIP OAuth for soft clients.** Mixed mode alone doesn't encrypt calls: apply encrypted security profiles to phones and trunks so they use TLS and SRTP. Mixed mode needs export-controlled functionality allowed in Smart Licensing. For Jabber and Webex App, SIP OAuth gives encryption without mixed mode or CAPF.
- **Back up every node and test a restore.** Schedule Disaster Recovery System (DRS) backups for Unified CM, Unity Connection and UCCX, or use a validated backup tool such as [Backup Assure](add-ons-cisco.html#backup-assure) (third-party). Prove you can restore.
:::

### Lock down admin and device access

::: checklist
- **Require SSO with MFA for every admin login (Cisco Duo).** Shared or password-only admin accounts are the easiest way into the dial plan.
- **Give each admin a named account and a narrow role.** Named accounts make audit logs meaningful.
- **Restrict OS administration and CLI access to named admins.** Keep the platform administrator account for break-glass use only.
- **Set credential policies that lock accounts after failed logins.** Apply them to admin, end user and PIN credentials.
- **Allow admin pages only from management networks.** Block the admin interfaces from user and guest networks.
- **Disable the PC port on Cisco IP desk phones if unused.** Set it in the phone's product-specific configuration in Unified CM, so no one can plug a laptop into the voice network through the phone.
:::

### Stop toll fraud

::: checklist
- **Bar international and premium calls by default.** In Australia, block 0011 (international) and 19xx (premium) patterns, then allow them only for users who need them.
- **Restrict each device with calling search spaces.** Give each phone, line and trunk only the partitions it needs.
- **Block off-net to off-net transfers and conferences.** Set the service parameters `Block OffNet to OffNet Transfer` to `True` (the default is False) and `Drop Ad Hoc Conference` to `When No OnNet Parties Remain in the Conference`. The transfer block works only once gateways and trunks are marked on-net or off-net.
- **Turn off auto-registration of new phones.** Register phones deliberately so unknown devices can't get a line.
- **Rewrite Unity Connection restriction tables for Australian dialling.** The default tables assume a North American dial plan with access code 9, so they block nothing here. Block 0011 and 19xx patterns, set voicemail PIN rules, and restrict the rerouting and out-of-dialog REFER calling search spaces on the Unified CM trunk to Unity Connection.
:::

### Monitor and detect

::: checklist
- **Send CDRs, audit logs and syslog to your SIEM (Splunk).** Central records let you spot fraud and misuse quickly.
- **Alert on international calls outside business hours.** Toll fraud usually runs overnight and at weekends.
- **Alert on admin logins and dial plan changes.** An unexpected route pattern or calling search space change is an early sign of fraud.
- **Watch for unknown or unregistered devices.** Investigate any phone that appears without a matching request.
- **Review admins and the dial plan every quarter.** Remove stale accounts and permissions that are no longer needed.
:::

## Webex Calling {#webex-calling}

This checklist covers Webex Calling organisations managed in Control Hub. Cisco patches the cloud service; your job is identity, admin roles and calling permissions.

::: sources
**Sources:** [Configure call permissions in Control Hub](https://help.webex.com/en-us/article/q94e8c) · [Outgoing call permissions for Webex Calling locations](https://help.webex.com/en-us/article/nt2lz3d) · [Set up your organization in Control Hub](https://help.webex.com/en-us/article/7uuvuz)
:::

### Secure sign-in

::: checklist
- **Require SSO with MFA for every user (Cisco Duo).** Control Hub supports mandatory MFA; enforce it at your identity provider.
- **Sync users with SCIM so leavers lose access quickly.** Disabling a user in your directory should remove Webex access the same day.
- **Verify and claim every company domain.** Claimed domains stop staff creating Webex accounts outside your organisation.
- **Set idle timeouts for Control Hub and web clients.** Unattended sessions are closed automatically.
- **Rotate the IdP signing certificate before expiry and after any IdP advisory.** If your Control Hub SSO uses trust anchors, confirm a new IdP SAML certificate has been uploaded; see [Current threats](current-threats-cisco.html#collaboration).
:::

### Control admin access

::: checklist
- **Keep full administrators to two or three people.** Every full admin can change calling permissions for the whole organisation.
- **Use narrow roles such as User and device administrator.** Give people only the role their job needs.
- **Use Location administrator roles for site-level changes.** Limit site staff to their own locations.
- **Remove admin roles when people change jobs.** Check roles as part of every move and leaver process.
- **Grant API integrations the fewest scopes possible.** Review integrations and remove any you no longer use.
:::

### Stop toll fraud

::: checklist
- **Keep international and premium calls blocked by default.** Both are blocked by default in outgoing call permissions; check no one has opened them at the organisation or location level.
- **Allow international calls only for users who need them.** Set each call type to Allow, Block, Authorization Code or Auto-transfer per user or location.
- **Use authorisation codes for one-off international calls.** Each location can have up to 1,000 authorisation codes.
- **Block forwarding and transfer to international and premium numbers.** Turn off "Allow transfer/forwards" for those call types.
- **Set voicemail PIN rules.** Set length (6–30 digits), no repeats or sequences, PIN history and expiry. The lockout after 3 failed attempts is automatic.
:::

### Monitor and detect

::: checklist
- **Export admin and sign-in audit logs to your SIEM (Splunk).** The Webex Add-on for Splunk imports admin audit, sign-in audit and call history.
- **Alert on international call spikes and after-hours calls.** Toll fraud usually runs overnight and at weekends.
- **Review call records for unusual destinations.** Look for new countries and premium numbers.
- **Alert on new admins and calling permission changes.** Attackers widen permissions before they make calls.
- **Review users, devices and permissions every quarter.** Remove accounts and permissions that are no longer needed.
:::

## Webex Calling Dedicated Instance {#dedicated-instance}

Dedicated Instance runs Unified CM and related applications for you in the Webex cloud. Cisco patches the applications, but you still own admin access, the dial plan, and anything on-premises that connects to it.

::: sources
**Sources:** [Security Guide for Cisco Unified Communications Manager, Release 15 and SUs](https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/security/15_0/cucm_b_security-guide-release-15.html) · [Dedicated Instance Partner operations guide](https://help.webex.com/en-us/article/ntqlhe1/Partner-operations-guide)
:::

### Ownership and connectivity

::: checklist
- **Agree which controls Cisco, your partner and you each own.** Cisco patches Dedicated Instance applications; you (or your managed service provider) patch the on-premises servers and gateways linked to it.
- **Respond to Cisco upgrade notices within 2–3 days.** Cisco sets fixed regional maintenance windows with at least 10 days' notice. If a window conflicts, your partner can reschedule a UC application upgrade once, at least a week ahead, through a service request. Don't defer security upgrades; infrastructure maintenance and urgent security fixes can't be moved.
- **Limit which on-premises networks can reach Dedicated Instance.** Allow only the sites and subnets that need it.
- **Encrypt trunks to on-premises gateways with TLS and SRTP.** Protect signalling and media between Dedicated Instance and your PSTN gateways.
- **Secure any on-premises servers still linked to Dedicated Instance.** Apply the [Unified CM](#unified-cm) and [calling edge](#calling-edge) checklists to them.
:::

::: note
**Don't scan Dedicated Instance for vulnerabilities.** Partners and customers aren't permitted to scan it. Cisco is responsible for vulnerability management of the platform.
:::

### Lock down admin and device access

::: checklist
- **Require SSO with MFA for every admin login (Cisco Duo).** Shared or password-only admin accounts are the easiest way into the dial plan.
- **Give each admin a named account and a narrow role.** Named accounts make audit logs meaningful.
- **Keep Control Hub full administrators to a few people.** Every full admin can change settings for the whole organisation.
- **Remove admin access the day people leave.** Include Unified CM and Control Hub accounts in your leaver process.
- **Allow admin pages only from management networks.** Block the admin interfaces from user and guest networks.
- **Disable the PC port on Cisco IP desk phones if unused.** Set it in the phone's product-specific configuration in Unified CM, so no one can plug a laptop into the voice network through the phone.
:::

### Stop toll fraud

::: checklist
- **Bar international and premium calls by default.** In Australia, block 0011 (international) and 19xx (premium) patterns, then allow them only for users who need them.
- **Restrict each device with calling search spaces.** Give each phone, line and trunk only the partitions it needs.
- **Block off-net to off-net transfers and conferences.** Set the service parameters `Block OffNet to OffNet Transfer` to `True` (the default is False) and `Drop Ad Hoc Conference` to `When No OnNet Parties Remain in the Conference`. The transfer block works only once gateways and trunks are marked on-net or off-net.
- **Turn off auto-registration of new phones.** Register phones deliberately so unknown devices can't get a line.
- **Rewrite Unity Connection restriction tables for Australian dialling.** The default tables assume a North American dial plan with access code 9, so they block nothing here. Block 0011 and 19xx patterns, set voicemail PIN rules, and restrict the rerouting and out-of-dialog REFER calling search spaces on the Unified CM trunk to Unity Connection.
:::

### Monitor and detect

::: checklist
- **Send CDRs and admin audit logs to your SIEM (Splunk).** Central records let you spot fraud and misuse quickly.
- **Alert on international calls outside business hours.** Toll fraud usually runs overnight and at weekends.
- **Alert on admin logins and dial plan changes.** An unexpected route pattern or calling search space change is an early sign of fraud.
- **Enrol for Control Hub Maintenance and Outages alerts and act on them.** Cisco uses these notices for upgrades, maintenance and incidents.
- **Review admins and the dial plan every quarter.** Remove stale accounts and permissions that are no longer needed.
:::

## Webex Contact Center {#contact-center}

This checklist covers Webex Contact Center tenants. Contact centres handle payment details and personal information, and their call flows can be abused to place outbound calls, so protect flows and data as well as sign-in.

::: sources
**Sources:** [Set up security for Webex Contact Center](https://help.webex.com/en-us/article/3srgv1) · [Webex Contact Center Set up and Administrator's Guide](https://help.webex.com/en-us/article/n5595zd)
:::

### Secure sign-in

::: checklist
- **Require SSO with MFA for agents and supervisors (Cisco Duo).** Agents see customer data, so treat their accounts as sensitive.
- **Sync users with SCIM so leavers lose access quickly.** Disabling a user in your directory should remove access the same day.
- **Keep full administrators to two or three people.** Every full admin can change flows, numbers and recordings.
- **Limit supervisors to the teams they manage.** Supervisors shouldn't see other teams' agents or recordings.
- **Set idle timeouts on Agent Desktop.** Unattended sessions are closed automatically.
:::

### Protect call flows

::: checklist
- **Transfer calls only to approved numbers in each flow.** Open transfer targets let callers reach any number at your cost.
- **Restrict outdial to approved numbers and countries.** Use dial plans to limit which numbers agents can call.
- **Validate caller input before any transfer or lookup.** Don't pass raw caller digits to transfers, CRM lookups or APIs.
- **Let only named admins publish flows.** Review flow changes before they go live.
- **Remove test entry points and unused numbers.** Forgotten entry points are an easy way in.
:::

### Protect customer data

::: checklist
- **Pause recording while customers give card details.** Turn on pause and auto-resume in Tenant settings > Security (off by default).
- **Mask card and account numbers on Agent Desktop and restrict chat and email attachments.** Masking hides numbers on screen only; it doesn't remove the data from logs or encrypt it in the backend.
- **Restrict who can play and download recordings.** Give access only to roles that need it.
- **Set retention periods for recordings and transcripts.** Keep data only as long as you need it.
- **Scope CRM and API integrations to least privilege.** Review integrations and remove any you no longer use.
:::

### Monitor and detect

::: checklist
- **Export admin and sign-in audit logs to your SIEM (Splunk).** Central records let you spot misuse quickly.
- **Alert on flow, entry point and number changes.** Unexpected changes can redirect callers or open outdial.
- **Watch for outdial spikes to new countries.** These are a common sign of toll fraud.
- **Alert on bulk recording downloads.** Large downloads can mean data theft.
- **Review users, roles and flows every quarter.** Remove access and flows that are no longer needed.
:::

## Cisco video devices (RoomOS) {#video-devices}

This checklist covers Cisco Board, Desk and Room Series devices running RoomOS, whether registered to Control Hub or on-premises. Setting names come from the RoomOS API; the live reference is at [roomos.cisco.com/xapi](https://roomos.cisco.com/xapi).

::: sources
**Sources:** [Cisco Board, Desk, and Room Series API Reference Guide (RoomOS 26.2)](https://www.cisco.com/c/dam/en/us/td/docs/telepresence/endpoint/roomos-2602/api-reference-guide-roomos-2602.pdf) · [Add certificates on Board, Desk, and Room Series devices](https://help.webex.com/en-us/article/n959q76)
:::

### Patch and lifecycle

::: checklist
- **Register devices to Control Hub for automatic updates.** Control Hub-registered RoomOS devices update automatically.
- **Update on-premises-registered devices every quarter.** These devices don't update themselves; schedule upgrades.
- **Replace devices past end of software support.** Devices that no longer get fixes leave known flaws open.
- **Remove unknown macros, extensions and integrations.** Anything you can't account for may be collecting audio, video or data.
- **Factory reset devices before reuse or disposal.** Remove credentials, certificates and configuration first.
:::

### Lock down access

::: checklist
- **Set a strong, unique admin passphrase on every device.** Current RoomOS makes a passphrase mandatory at first sign-in; check older devices for blank or shared passphrases.
- **Lock the Settings menu behind the admin passphrase.** Use `SettingsMenu Mode` so people in the room can't change device settings.
- **Remove unused local user accounts.** Each account is another way in.
- **Turn off HTTP and allow HTTPS only when needed.** Set `HTTP Mode` so the web interface is off, or HTTPS-only where you need it.
- **Turn off SSH and SNMP unless they are in use.** Use `SSH Mode` and `SNMP Mode`.
:::

### Protect the room

::: checklist
- **Keep auto-answer off so no one can listen in.** `AutoAnswer` is off by default; check no one has turned it on.
- **Accept SIP calls only from the registrar.** Set `SIP ListenPort` to `Off` so the device is reachable only through its proxy.
- **Authenticate devices to the network with 802.1X and shut unused switch ports.** RoomOS has no PC-port setting and doesn't pass traffic between its LAN and peripheral ports, so control access at the switch. For Cisco IP desk phones, see [Unified CM](#unified-cm).
- **Place devices on their own network segment (Cisco ISE profiling).** Keep video devices apart from user and server networks.
:::

### Monitor and detect

::: checklist
- **Send device audit logs to your SIEM (Splunk).** Central logs let you spot misuse quickly.
- **Alert on admin logins and configuration changes.** Unexpected changes can mean a device has been taken over.
- **Alert when devices go offline or reset.** A reset can wipe settings you rely on.
- **Check device health in Control Hub each week.** Look for devices out of date or reporting problems.
- **Review device inventory and owners every quarter.** Every device should have a known location and owner.
:::

## Calling edge: Expressway, CUBE and Local Gateway {#calling-edge}

This checklist covers the systems that connect your calling to the internet and the PSTN: Cisco Expressway (including Mobile and Remote Access), Cisco Unified Border Element (CUBE) and Webex Calling Local Gateway routers. They face the internet, so check them first.

::: sources
**Sources:** [Cisco Guide to Harden Cisco Unified Border Element (CUBE) Enterprise Devices](https://www.cisco.com/c/en/us/support/docs/unified-communications/unified-border-element/220380-cisco-guide-to-harden-cisco-unified-bord.html) · [Cisco Expressway Administrator Guide (X15.5)](https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/expressway/admin_guide/X15-5/exwy_b_cisco-expressway-administrator-guide-x155.html) · [Configure Local Gateway on IOS XE for Webex Calling](https://help.webex.com/en-us/article/jr1i3r)
:::

### Patch and lifecycle

::: checklist
- **Upgrade Expressway to a supported, fixed release.** Upgrade to the fixed release in the latest Cisco hardening advisory; see [Current threats](current-threats-cisco.html#collaboration).
- **Upgrade IOS XE on CUBE and Local Gateway routers.** Keep them on a release Cisco still patches.
- **Check every edge node against Cisco security advisories.** Include every Expressway-C, Expressway-E and router.
- **Renew CA-signed certificates before they expire.** Expired certificates break TLS and tempt people to weaken settings.
- **Back up configurations off the box and test a restore.** Keep copies for every Expressway and router.
:::

### Lock down the edge

::: checklist
- **Open only the firewall ports Expressway needs.** Close everything else on both sides of Expressway-E.
- **Turn on Expressway automated intrusion protection.** It blocks addresses that repeatedly fail authentication.
- **Harden Mobile and Remote Access (MRA).** Authorise MRA with OAuth or SSO tokens, keep the HTTP allow list minimal, and make sure automated protection covers MRA (see "Automated Protection in MRA Deployments" in the X15.5 guide).
- **Replace the default admin with named accounts.** Named accounts make audit logs meaningful.
- **Allow admin pages only from management networks.** Never expose admin interfaces to the internet.
- **Set TLS 1.2 minimum and disable unused protocols.** Expressway X15.5 defaults to TLS 1.2; check older settings haven't been carried over.
:::

### Stop toll fraud

::: checklist
- **Stop unauthenticated callers reaching PSTN or internal numbers (Expressway call policy).** Use call policy and search rules so calls arriving from the internet through Expressway-E can't reach PSTN or internal number patterns.
- **Limit the CUBE and Local Gateway trusted list to known SIP peers.** Include only your carrier, Unified CM (and CVP if you use it) and the current Webex Calling signalling ranges.
- **Route known number ranges, not catch-all dial peers.** Catch-all peers can send any call to the PSTN.
- **Keep silent-discard and IP address trust checking enabled.** `silent-discard untrusted` and `ip address trusted authenticate` are on by default; check no one has turned them off. Add any extra SIP peers with `ip address trusted list`.
- **Encrypt SIP trunks with TLS and SRTP on every leg.** Disable SIP on port 5060 once TLS is in use.
:::

### Monitor and detect

::: checklist
- **Send Expressway and CUBE logs to your SIEM (Splunk).** Central logs let you spot attacks and fraud quickly.
- **Alert on blocked addresses and failed logins.** Repeated failures show who is probing your edge.
- **Alert on call spikes to international numbers.** Toll fraud usually runs overnight and at weekends.
- **Alert on configuration and admin changes.** Unexpected changes to call policy or dial peers are an early sign of fraud.
- **Review call policy and dial peers every quarter.** Remove rules and peers that are no longer needed.
:::
