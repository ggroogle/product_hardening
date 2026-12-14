---
title: Webex Calling
vendor: cisco
practice: collaboration
order: 35
---

Webex Calling organisations managed in Control Hub. Cisco patches the service; you own identity, admin roles and calling permissions.

## Discover

::: checklist
- **Keep a live inventory of devices, models and firmware channel.** Control Hub > Devices: add Software Lifecycle and Software upgrade channel columns; Export device information to CSV.
- **List every Local Gateway and trunk.** Services > Calling > Call Routing > Trunk (certificate-based trunks: Services > PSTN & Routing > Gateway configurations > Trunk).
- **Confirm Local Gateways accept SIP only from Webex and your carrier.** External scan ([calling edge checklist](cisco-calling-edge.html)). See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Subscribe to advisories for Webex App, phones and Local Gateway IOS XE.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory.
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#collaboration). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Webex Control Hub update controls for apps and phones.** Webex App: Organization Settings, Automatic updates (Controlled by Cisco) or Custom scheduled updates with deferrals (Latest: defer up to 4 weeks). Phones: software upgrade channel per device or in bulk (Devices > select up to 1,000 > Edit). Local Gateway routers: Catalyst Center SWIM. See [Patch and config automation](patch-automation.html).
- **Patch exploited flaws in hours, not weeks.** Cisco applies critical Webex App patches to all users immediately, whatever your deferrals; a phone moved to a new channel on its own updates in minutes (bulk changes wait for the nightly maintenance period); VDI clients and Local Gateway IOS XE are yours: a pre-approved emergency change, Local Gateways 48 hours. [Essential Eight timeframes](framework.html#e8). See [Network firmware and appliance updates](patch-network-firmware.html). ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Never let Webex App desktop fall past end of life.** Cisco sets a new minimum version every four months.
- **VDI: keep Webex App current yourself.** It doesn't warn or lock out unsupported versions in VDI mode.
- **Phones: Stable channel for production; Preview on a few pilot phones.** Stable delay holds a previous Stable release while you investigate an issue. Device details > Software > Software Upgrade Channel; bulk: select up to 1,000 devices > Edit.
:::

## Harden

### Sign-in

::: checklist
- **SSO with MFA for every user (Cisco Duo).** Enforce MFA at your identity provider; for any users not on SSO, enforce mandatory MFA in Control Hub (Management > Organization Settings).
- **Sync users with SCIM.** Disabling a user in your directory removes Webex access the same day.
- **Verify and claim every company domain.** Stops staff creating Webex accounts outside your organisation.
- **Idle timeouts for Control Hub and web clients.**
- **Rotate the IdP signing certificate before expiry and after any IdP advisory.** If Control Hub SSO uses trust anchors, confirm the new IdP SAML certificate is uploaded. See [Current threats](current-threats-cisco.html#collaboration).
:::

### Admin access

::: checklist
- **Two or three full administrators.** Every full admin can change calling permissions for the whole organisation.
- **Narrow roles, e.g. User and device administrator.**
- **Location administrator roles for site staff.** Limited to their own locations.
- **Remove admin roles on every move and leaver.**
- **API integrations with the fewest scopes.** Remove integrations you no longer use.
:::

### Toll fraud

::: checklist
- **Keep international and premium calls blocked; allow per user or location only where needed.** Both blocked by default in outgoing call permissions; check nobody opened them at organisation or location level. Per call type: Allow, Block, Authorization Code or Auto-transfer.
- **Authorisation codes for one-off international calls.** Up to 1,000 per location.
- **Block transfer and forwarding to international and premium numbers.** Turn off "Allow transfer/forwards" for those call types.
- **Voicemail PIN rules.** Length 6–30 digits, no repeats or sequences, PIN history and expiry. Lockout after 3 failed attempts is automatic.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: use Control Hub admin activities.** Management > Security > Audit, Admin activities: each change with the admin, IP address and resource; kept one year; CSV export or the admin audit event APIs for your SIEM. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Compare outgoing call permissions with the recorded baseline on a schedule.** Organisation and location outgoing call permissions; Control Hub admin audit log. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Validate Local Gateway configuration after every change (Control Hub).** Config Validation on each enrolled gateway; see [calling edge](cisco-calling-edge.html).
- **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes every user or location allowed international or premium calls.
:::

## Validate

::: checklist
- **Admin and sign-in audit logs to your SIEM (Splunk).** The Webex Add-on for Splunk imports admin audit, sign-in audit and call history.
- **Alert on international call spikes and after-hours calls.** Toll fraud usually runs overnight and at weekends.
- **Review call records for new countries and premium numbers.**
- **Alert on new admins and calling permission changes.** Attackers widen permissions before they make calls.
- **Quarterly: review users, devices and permissions.**
- **After each release, confirm devices updated.** Devices list: Software Lifecycle column; device details > Software shows the running version.
- **Rescan Local Gateways after each fix.** See [Exposure validation](validate-exposure-tenable.html).
- **Re-validate the security posture on a schedule (Control Hub).** Re-check organisation and location outgoing call permissions against the baseline and review admin activities; set and record a target; track the trend.
:::

::: sources
**Sources:** [Configure call permissions in Control Hub](https://help.webex.com/en-us/article/q94e8c) · [Outgoing call permissions for Webex Calling locations](https://help.webex.com/en-us/article/nt2lz3d) · [Set up your organization in Control Hub](https://help.webex.com/en-us/article/7uuvuz)
· [Devices page in Control Hub](https://help.webex.com/z3elky/Devices-page-in-Control-Hub) · [MPP software upgrade channels](https://help.webex.com/en-us/article/db4xxl/MPP-Software-upgrade-channels) · [Configure trunks, route groups and dial plans for Webex Calling](https://help.webex.com/n0xb944/Configure-trunks,-route-groups,-and-dial-plans-for-Webex-Calling) · [Webex App desktop update controls](https://help.webex.com/en-us/article/wlgw73/Product-Update-Controls-for-Webex) · [Webex App support policy](https://help.webex.com/ne3khsm/Webex-App-support-policy) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Catalyst Center User Guide 3.3.x: Manage Software Images](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_0100.html) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Review administrator activity logs in Control Hub](https://help.webex.com/en-us/article/2tc9yx/Review-Your-Administrator-Activity-Logs-in-Control-Hub) · [Validate Cisco Local Gateway configuration through Control Hub](https://help.webex.com/en-us/article/2zx7fg/Validate-Cisco-Local-Gateway-configuration-through-Control-Hub)
:::
