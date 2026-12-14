---
title: Webex Calling Dedicated Instance
vendor: cisco
practice: collaboration
order: 36
---

Unified CM and related applications run by Cisco in the Webex cloud. Cisco patches the applications; you own admin access, the dial plan and anything on-premises that connects to it.

## Discover

::: checklist
- **Record every Dedicated Instance application and its version.** Control Hub: Services > Calling > Dedicated Instance > Manage (Version per UC application).
- **List every on-premises component linked to it.** Gateways, CUBE, Expressway and any on-premises Unified CM: inventory them with the [calling edge](cisco-calling-edge.html) and [Unified CM](cisco-unified-cm.html) checklists.
- **Confirm any on-premises admin interface isn't reachable from the internet.** External scan of your public ranges. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Subscribe to advisories for what you own.** IOS XE (gateways, CUBE), Expressway, on-premises UC: Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory.
- **Exploited UC flaws and CISA KEV entries: the same day, confirm Cisco's status for Dedicated Instance and match your on-premises parts.** [Current threats](current-threats-cisco.html#collaboration). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: use Webex Control Hub for what Cisco patches, and your own tooling for what you own.** Cisco upgrades the Dedicated Instance applications: subscribe to Control Hub Maintenance and Outages alerts; request device firmware COP files by Control Hub service request (Cisco uploads them to SFTP, your partner installs them); Webex App: Organization Settings update controls. Linked on-premises IOS XE gateways: Catalyst Center SWIM. See [Patch and config automation](patch-automation.html).
- **Patch exploited flaws in hours, not weeks.** Cisco applies urgent security fixes immediately or at the next maintenance window, and they can't be rescheduled; for linked on-premises gateways and Expressways, stage the fixed image and run a pre-approved emergency change. Internet-facing: 48 hours. [Essential Eight timeframes](framework.html#e8). See [Network firmware and appliance updates](patch-network-firmware.html). ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Agree which controls Cisco, your partner and you each own.** Cisco patches Dedicated Instance applications and owns its vulnerability management; partners and customers aren't permitted to scan it. You (or your managed service provider) patch the linked on-premises servers and gateways.
- **Respond to Cisco upgrade notices within 2–3 days.** Fixed regional maintenance windows, at least 10 days' notice. On a conflict, your partner can reschedule a UC application upgrade once, at least a week ahead, by service request. Don't defer security upgrades; infrastructure maintenance and urgent security fixes can't be moved.
- **Secure on-premises servers still linked to Dedicated Instance.** Apply the [Unified CM](cisco-unified-cm.html) and [calling edge](cisco-calling-edge.html) checklists.
:::

## Harden

### Admin access

::: checklist
- **SSO with MFA for every admin login (Cisco Duo).** No shared or password-only admin accounts.
- **Named admin accounts with narrow roles.**
- **A few Control Hub full administrators only.** Every full admin can change settings for the whole organisation.
- **Remove admin access the day people leave.** Unified CM and Control Hub accounts.
- **Admin pages from management networks only.** Block them from user and guest networks.
:::

### Configuration

::: checklist
- **Allow only the on-premises sites and subnets that need Dedicated Instance.**
- **TLS and SRTP on trunks to on-premises PSTN gateways.**
- **Disable the PC port on IP desk phones where unused.** Phone's product-specific configuration in Unified CM.
:::

### Toll fraud

::: checklist
- **Bar international and premium calls by default.** Block 0011 (international) and 19xx (premium); allow them only for users who need them.
- **Calling search spaces per device.** Each phone, line and trunk gets only the partitions it needs.
- **Block off-net to off-net transfers and conferences.** System > Service Parameters > Cisco CallManager: `Block OffNet to OffNet Transfer` = `True` (default False); `Drop Ad Hoc Conference` = `When No OnNet Parties Remain in the Conference`. The transfer block works only once gateways and trunks are marked on-net or off-net.
- **Disable auto-registration of new phones.** System > Cisco Unified CM: tick `Auto-registration Disabled on this Cisco Unified Communications Manager`. Register phones deliberately.
- **Rewrite Unity Connection restriction tables for Australian dialling.** Defaults assume North American dialling with access code 9 and block nothing here. Block 0011 and 19xx, set voicemail PIN rules, and restrict the rerouting and out-of-dialog REFER calling search spaces on the Unified CM trunk to Unity Connection.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: use Control Hub admin activities for Control Hub changes.** Management > Security > Audit, Admin activities: each change with the admin, IP address and resource; kept one year; CSV export or the admin audit event APIs for your SIEM. Cisco doesn't document changes made inside the Dedicated Instance applications appearing there: ask Cisco or your partner which audit logs you can get, and keep the comparison below. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Compare calling search spaces and route patterns with the baseline on a schedule.** Unified CM Administration, cross-launched from Services > Calling > Dedicated Instance > Manage; ask Cisco or your partner which export tools your role can use. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Re-baseline after each Cisco upgrade.** Re-check calling search spaces, route patterns and Unity Connection restriction tables against the baseline.
- **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes every user or device allowed international or premium calls.
:::

## Validate

::: checklist
- **CDRs and admin audit logs to your SIEM (Splunk).**
- **Alert on international calls outside business hours.** Toll fraud usually runs overnight and at weekends.
- **Alert on admin logins and dial plan changes.** Especially new route patterns and calling search space changes.
- **Enrol for Control Hub Maintenance and Outages alerts and act on them.** Cisco uses them for upgrades, maintenance and incidents.
- **Quarterly: review admins and the dial plan.** Remove stale accounts and permissions.
- **After each Cisco upgrade, confirm the new version.** Services > Calling > Dedicated Instance > Manage (Version).
- **After each patch window, confirm linked gateways and Expressways run the fixed release.** `show version`; Expressway Overview page. See [Exposure validation](validate-exposure-tenable.html).
- **Re-validate the security posture on a schedule (Control Hub, Unified CM Administration).** Re-run the calling search space and route pattern comparison and review admin activities; set and record a target; track the trend.
:::

::: sources
**Sources:** [Security Guide for Cisco Unified Communications Manager, Release 15 and SUs](https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/security/15_0/cucm_b_security-guide-release-15.html) · [Dedicated Instance Partner operations guide](https://help.webex.com/en-us/article/ntqlhe1/Partner-operations-guide)
· [Access Dedicated Instance applications from Control Hub](https://help.webex.com/en-us/article/n2hzeox) · [Expressway Administrator Guide X15.5: Maintenance](https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/expressway/admin_guide/X15-5/exwy_b_cisco-expressway-administrator-guide-x155/exwy_m_maintenance.html) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Webex App desktop update controls](https://help.webex.com/en-us/article/wlgw73/Product-Update-Controls-for-Webex) · [Catalyst Center User Guide 3.3.x: Manage Software Images](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_0100.html) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Review administrator activity logs in Control Hub](https://help.webex.com/en-us/article/2tc9yx/Review-Your-Administrator-Activity-Logs-in-Control-Hub)
:::
