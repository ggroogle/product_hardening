---
title: Webex Calling
vendor: cisco
practice: collaboration
order: 35
---

Webex Calling organisations managed in Control Hub. Cisco patches the service; you own identity, admin roles and calling permissions.

## Sign-in

::: checklist
- **SSO with MFA for every user (Cisco Duo).** Enforce MFA at your identity provider; for any users not on SSO, enforce mandatory MFA in Control Hub (Management > Organization Settings).
- **Sync users with SCIM.** Disabling a user in your directory removes Webex access the same day.
- **Verify and claim every company domain.** Stops staff creating Webex accounts outside your organisation.
- **Idle timeouts for Control Hub and web clients.**
- **Rotate the IdP signing certificate before expiry and after any IdP advisory.** If Control Hub SSO uses trust anchors, confirm the new IdP SAML certificate is uploaded. See [Current threats](current-threats-cisco.html#collaboration).
:::

## Admin access

::: checklist
- **Two or three full administrators.** Every full admin can change calling permissions for the whole organisation.
- **Narrow roles, e.g. User and device administrator.**
- **Location administrator roles for site staff.** Limited to their own locations.
- **Remove admin roles on every move and leaver.**
- **API integrations with the fewest scopes.** Remove integrations you no longer use.
:::

## Toll fraud

::: checklist
- **Keep international and premium calls blocked; allow per user or location only where needed.** Both blocked by default in outgoing call permissions; check nobody opened them at organisation or location level. Per call type: Allow, Block, Authorization Code or Auto-transfer.
- **Authorisation codes for one-off international calls.** Up to 1,000 per location.
- **Block transfer and forwarding to international and premium numbers.** Turn off "Allow transfer/forwards" for those call types.
- **Voicemail PIN rules.** Length 6–30 digits, no repeats or sequences, PIN history and expiry. Lockout after 3 failed attempts is automatic.
:::

## Monitoring

::: checklist
- **Admin and sign-in audit logs to your SIEM (Splunk).** The Webex Add-on for Splunk imports admin audit, sign-in audit and call history.
- **Alert on international call spikes and after-hours calls.** Toll fraud usually runs overnight and at weekends.
- **Review call records for new countries and premium numbers.**
- **Alert on new admins and calling permission changes.** Attackers widen permissions before they make calls.
- **Quarterly: review users, devices and permissions.**
:::

::: sources
**Sources:** [Configure call permissions in Control Hub](https://help.webex.com/en-us/article/q94e8c) · [Outgoing call permissions for Webex Calling locations](https://help.webex.com/en-us/article/nt2lz3d) · [Set up your organization in Control Hub](https://help.webex.com/en-us/article/7uuvuz)
:::
