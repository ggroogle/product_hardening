---
title: Webex Contact Center
vendor: cisco
practice: collaboration
order: 37
---

Webex Contact Center tenants. Protect call flows and customer data (payment and personal details) as well as sign-in: flows can be abused to place outbound calls.

## Discover

::: checklist
- **Inventory flows and the entry points that run them.** Contact Center > Customer Experience > Flows; record which version label (Live, Test, Dev) each entry point uses.
- **Export every live flow and keep it with the inventory.** Flows page: Export a flow.
- **List agent desktop platforms and browser versions.** Your endpoint management tool. See [End-of-life hardware and software review](discover-end-of-life.html).
:::

## Prioritise

::: checklist
- **Subscribe to Webex Contact Center and Webex App advisories.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory.
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#collaboration). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Webex Control Hub update controls for Webex App, and your endpoint management tool for agent browsers.** Control Hub: Organization Settings, Automatic updates (Controlled by Cisco) or Custom scheduled updates with deferrals (Latest: defer up to 4 weeks). Browsers: updated centrally by your endpoint management tool. See [Patch and config automation](patch-automation.html).
- **Patch exploited flaws in hours, not weeks.** Cisco applies critical Webex App patches to all users immediately, whatever your deferrals; push browser fixes through your endpoint management tool and force a browser restart; a pre-approved emergency change. Web browsers: 2 weeks (48 hours at ML3). [Essential Eight timeframes](framework.html#e8). ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Agent Desktop: latest stable Chrome, Edge or Firefox only.**
:::

## Harden

### Admin access

::: checklist
- **SSO with MFA for agents and supervisors (Cisco Duo).** Agents see customer data; treat their accounts as sensitive.
- **Sync users with SCIM.** Disabling a user in your directory removes access the same day.
- **Two or three full administrators.** Every full admin can change flows, numbers and recordings.
- **Limit supervisors to the teams they manage.** No access to other teams' agents or recordings.
- **Idle timeouts on Agent Desktop.**
:::

### Call flows

::: checklist
- **Transfer only to approved numbers in each flow.** Open transfer targets let callers reach any number at your cost.
- **Restrict outdial to approved numbers and countries.** Use dial plans.
- **Validate caller input before any transfer or lookup.** Never pass raw caller digits to transfers, CRM lookups or APIs.
- **Only named admins publish flows.** Review changes before they go live.
- **Remove test entry points and unused numbers.**
:::

### Customer data

::: checklist
- **Pause recording while customers give card details.** Pause and auto-resume in Tenant settings > Security (off by default).
- **Mask card and account numbers on Agent Desktop; restrict chat and email attachments.** Masking is on screen only: it doesn't remove the data from logs or encrypt it in the backend. Attachments: Webex Engage › Settings › Agent console › Conversation pane › Global settings › Attachments (**Enable attachment**, per-channel size, count and formats); live chat widget: **Allow Attachments** in the Webex Connect chat asset.
- **Restrict who can play and download recordings.**
- **Retention periods for recordings and transcripts.**
- **Least-privilege CRM and API integrations.** Remove integrations you no longer use.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: use Control Hub admin activities.** Management > Security > Audit, Admin activities: each admin change, with a Contact Center audit trail for Contact Center events; kept one year; CSV export or the admin audit event APIs for your SIEM. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Promote flows through version labels; compare Live with the approved version.** Dev and Test labels on test entry points; Live only after review; Export a flow to compare. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Re-baseline after each release that adds security settings.** Check What's New in Webex Contact Center; update the baseline.
- **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes every outdial or transfer target outside the approved list.
:::

## Validate

::: checklist
- **Admin and sign-in audit logs to your SIEM (Splunk).**
- **Alert on flow, entry point and number changes.** They can redirect callers or open outdial.
- **Alert on outdial spikes to new countries.** A common sign of toll fraud.
- **Alert on bulk recording downloads.**
- **Quarterly: review users, roles and flows.**
- **After each browser release, confirm agents run it.** Your endpoint management tool's version report. See [Vulnerability management as a service](validate-vmaas.html).
- **After every flow change, confirm each production entry point still runs the Live label.** Contact Center > Customer Experience > Flows.
- **Re-validate the security posture on a schedule (Control Hub).** Export each Live flow and compare it with the approved version, and review admin activities; set and record a target; track the trend.
:::

::: sources
**Sources:** [Set up security for Webex Contact Center](https://help.webex.com/en-us/article/3srgv1) · [Webex Contact Center Set up and Administrator's Guide](https://help.webex.com/en-us/article/n5595zd) · [Webex Engage Administration guide](https://help.webex.com/en-us/article/nma0a2v/Webex-Engage-Administration-guide)
· [Webex Contact Center Flow Designer](https://help.webex.com/en-us/article/nhovcy4/Webex-Contact-Center-Flow-Designer) · [What's new for administrators in Webex Contact Center](https://help.webex.com/en-us/article/a1gx3h/What's-New-in-Webex-Contact-Center) · [System requirements for Webex Contact Center Desktop](https://help.webex.com/en-us/article/besrkt/System-requirements-for-Webex-Contact-Center) · [Webex App desktop update controls](https://help.webex.com/en-us/article/wlgw73/Product-Update-Controls-for-Webex) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Review activity logs in Control Hub for Webex Contact Center](https://help.webex.com/en-us/article/hi3lqs)
:::
