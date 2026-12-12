---
title: Webex Calling Dedicated Instance
vendor: cisco
practice: collaboration
order: 36
---

Unified CM and related applications run by Cisco in the Webex cloud. Cisco patches the applications; you own admin access, the dial plan and anything on-premises that connects to it.

## Patch and ownership

::: checklist
- **Agree which controls Cisco, your partner and you each own.** Cisco patches Dedicated Instance applications and owns its vulnerability management; partners and customers aren't permitted to scan it. You (or your managed service provider) patch the linked on-premises servers and gateways.
- **Respond to Cisco upgrade notices within 2–3 days.** Fixed regional maintenance windows, at least 10 days' notice. On a conflict, your partner can reschedule a UC application upgrade once, at least a week ahead, by service request. Don't defer security upgrades; infrastructure maintenance and urgent security fixes can't be moved.
- **Secure on-premises servers still linked to Dedicated Instance.** Apply the [Unified CM](cisco-unified-cm.html) and [calling edge](cisco-calling-edge.html) checklists.
:::

## Admin access

::: checklist
- **SSO with MFA for every admin login (Cisco Duo).** No shared or password-only admin accounts.
- **Named admin accounts with narrow roles.**
- **A few Control Hub full administrators only.** Every full admin can change settings for the whole organisation.
- **Remove admin access the day people leave.** Unified CM and Control Hub accounts.
- **Admin pages from management networks only.** Block them from user and guest networks.
:::

## Hardening

::: checklist
- **Allow only the on-premises sites and subnets that need Dedicated Instance.**
- **TLS and SRTP on trunks to on-premises PSTN gateways.**
- **Disable the PC port on IP desk phones where unused.** Phone's product-specific configuration in Unified CM.
:::

## Toll fraud

::: checklist
- **Bar international and premium calls by default.** Block 0011 (international) and 19xx (premium); allow them only for users who need them.
- **Calling search spaces per device.** Each phone, line and trunk gets only the partitions it needs.
- **Block off-net to off-net transfers and conferences.** System > Service Parameters > Cisco CallManager: `Block OffNet to OffNet Transfer` = `True` (default False); `Drop Ad Hoc Conference` = `When No OnNet Parties Remain in the Conference`. The transfer block works only once gateways and trunks are marked on-net or off-net.
- **Disable auto-registration of new phones.** System > Cisco Unified CM: tick `Auto-registration Disabled on this Cisco Unified Communications Manager`. Register phones deliberately.
- **Rewrite Unity Connection restriction tables for Australian dialling.** Defaults assume North American dialling with access code 9 and block nothing here. Block 0011 and 19xx, set voicemail PIN rules, and restrict the rerouting and out-of-dialog REFER calling search spaces on the Unified CM trunk to Unity Connection.
:::

## Monitoring

::: checklist
- **CDRs and admin audit logs to your SIEM (Splunk).**
- **Alert on international calls outside business hours.** Toll fraud usually runs overnight and at weekends.
- **Alert on admin logins and dial plan changes.** Especially new route patterns and calling search space changes.
- **Enrol for Control Hub Maintenance and Outages alerts and act on them.** Cisco uses them for upgrades, maintenance and incidents.
- **Quarterly: review admins and the dial plan.** Remove stale accounts and permissions.
:::

::: sources
**Sources:** [Security Guide for Cisco Unified Communications Manager, Release 15 and SUs](https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/security/15_0/cucm_b_security-guide-release-15.html) · [Dedicated Instance Partner operations guide](https://help.webex.com/en-us/article/ntqlhe1/Partner-operations-guide)
:::
