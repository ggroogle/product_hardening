---
title: Webex Contact Center
vendor: cisco
practice: collaboration
order: 37
---

Webex Contact Center tenants. Protect call flows and customer data (payment and personal details) as well as sign-in: flows can be abused to place outbound calls.

## Admin access

::: checklist
- **SSO with MFA for agents and supervisors (Cisco Duo).** Agents see customer data; treat their accounts as sensitive.
- **Sync users with SCIM.** Disabling a user in your directory removes access the same day.
- **Two or three full administrators.** Every full admin can change flows, numbers and recordings.
- **Limit supervisors to the teams they manage.** No access to other teams' agents or recordings.
- **Idle timeouts on Agent Desktop.**
:::

## Call flows

::: checklist
- **Transfer only to approved numbers in each flow.** Open transfer targets let callers reach any number at your cost.
- **Restrict outdial to approved numbers and countries.** Use dial plans.
- **Validate caller input before any transfer or lookup.** Never pass raw caller digits to transfers, CRM lookups or APIs.
- **Only named admins publish flows.** Review changes before they go live.
- **Remove test entry points and unused numbers.**
:::

## Customer data

::: checklist
- **Pause recording while customers give card details.** Pause and auto-resume in Tenant settings > Security (off by default).
- **Mask card and account numbers on Agent Desktop; restrict chat and email attachments.** Masking is on screen only: it doesn't remove the data from logs or encrypt it in the backend. Attachments: Webex Engage › Settings › Agent console › Conversation pane › Global settings › Attachments (**Enable attachment**, per-channel size, count and formats); live chat widget: **Allow Attachments** in the Webex Connect chat asset.
- **Restrict who can play and download recordings.**
- **Retention periods for recordings and transcripts.**
- **Least-privilege CRM and API integrations.** Remove integrations you no longer use.
:::

## Monitoring

::: checklist
- **Admin and sign-in audit logs to your SIEM (Splunk).**
- **Alert on flow, entry point and number changes.** They can redirect callers or open outdial.
- **Alert on outdial spikes to new countries.** A common sign of toll fraud.
- **Alert on bulk recording downloads.**
- **Quarterly: review users, roles and flows.**
:::

::: sources
**Sources:** [Set up security for Webex Contact Center](https://help.webex.com/en-us/article/3srgv1) · [Webex Contact Center Set up and Administrator's Guide](https://help.webex.com/en-us/article/n5595zd) · [Webex Engage Administration guide](https://help.webex.com/en-us/article/nma0a2v/Webex-Engage-Administration-guide)
:::
