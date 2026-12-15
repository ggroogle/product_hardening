# Writing guide for the Cisco Security Hardening Guide

Read this before writing any page in `guide/content/`.

## Audience and voice
- Readers are the IT and security teams of Australian organisations running Cisco. The guide is published by Data#3, a Cisco partner, on its public website.
- Write in the second person ("your switches", "you"). Never write "the customer", "we", "our" or "Data#3 will".
- Use Australian English in our own text (organisation, centre, licence, authorise). Keep Cisco's spelling in product names, document titles and UI labels (e.g. "Organization > Settings", "Webex Contact Center").
- Plain, direct, no marketing language. No exclamation marks.

## Control-first wording
Lead with the control, then name the Cisco product that delivers it in brackets.
- Good: **Require MFA for every admin login (Cisco Duo).**
- Bad: **Use Duo MFA for admins.**

## Evergreen checklists
- Don't put specific fixed release numbers or CVE IDs in checklists. Write "Upgrade to the fixed release in the latest Cisco hardening advisory" and link to the matching section of `current-threats.html` (anchors: `#network`, `#data-centre`, `#security`, `#collaboration`).
- These are fine: stable facts like syslog IDs, CLI commands, setting names, end-of-support dates ("support ended 31 August 2026") and minimum feature releases ("VPN threat detection needs ASA 9.16(4)67 or later").

## Accuracy rules
- Only state what the deck says and the review confirms, or what a review finding's suggested fix says. Apply every suggested fix in the findings files for your section. Don't invent controls, commands or settings that aren't in the deck or the findings.
- **Live Protect:** state only the documented support. Wherever Live Protect appears, add a note:
  `::: note` / **Live Protect is advancing quickly.** Check with Cisco for the latest supported devices and releases. / `:::`
  Use the note once per product section that mentions Live Protect, not on every bullet.
- **Backup Assure:** it is a third-party product (Backup Assure Pty Ltd), not Cisco. Only claim what its vendor states: it backs up Catalyst Center, ISE, APIC, Nexus Dashboard, Secure Firewall Management Center, Unified CM, Unity Connection and UCCX, and validates each backup. Never claim it backs up IOS XE switches, diffs configs or encrypts backups. Always give the native Cisco backup method first, then "or a validated backup tool such as Backup Assure (third-party)". Link the name to `add-ons.html#backup-assure`.
- Product names: "Catalyst switches in Meraki Dashboard" (never "Catalyst Dashboard"), "Splunk" (never "Cisco Splunk"), "Secure Email Threat Defense", "Standalone".

## Page format (pandoc Markdown)

Front matter:
```
---
title: Network protection
short: Network
order: 2
description: One sentence for search engines and the page header.
---
```

Page structure:
```
Intro: 2–3 short paragraphs (why this area matters, how to use the page).

## At a glance {#at-a-glance}
Table: Environment | Start with (the 3–5 most important controls, one line each, separated by <br>)

## Security add-ons {#add-ons}
Short table: Add-on | What it does here. Link each name to add-ons.html#<id>.

## <Product name> {#<product-id>}
One short paragraph: what this covers and when it applies.

::: sources
**Sources:** [Exact Cisco title](url) · [Exact Cisco title](url)
:::

### Patch and lifecycle
::: checklist
- **Imperative control sentence, max ~15 words.** One or two sentences on why it matters or how to do it. Use `inline code` for commands and setting names.
- ...
:::

### <Next group heading, as in the deck: e.g. Lock down management>
::: checklist
...
:::

### Monitor and detect
::: checklist
...
:::
```

Callouts are available: `::: note`, `::: warning` (use warning for active exploitation or end of support).
Each checklist keeps the deck's four groups. Five bullets per group is typical; add a bullet where a finding identified a gap; remove or merge where a finding says a control is wrong or duplicated.

## Anchors (use exactly these so cross-links work)
- network.html: `#catalyst-standalone`, `#catalyst-center`, `#catalyst-meraki`, `#meraki`
- data-centre.html: `#nexus-standalone`, `#nexus-dashboard`, `#ucs`
- security.html: `#firewall`, `#remote-access-vpn`, `#email-gateway`, `#web-appliance`
- collaboration.html: `#unified-cm`, `#webex-calling`, `#dedicated-instance`, `#contact-center`, `#video-devices`, `#calling-edge`
- add-ons.html: `#duo`, `#ise`, `#splunk`, `#live-protect`, `#backup-assure`, `#secure-network-analytics`, `#secure-workload`, `#hypershield`, `#secure-access`, `#email-threat-defense`, `#xdr`, `#pro-pack`, `#extended-security-pack`, `#secure-the-tools`
- current-threats.html: `#network`, `#data-centre`, `#security`, `#collaboration`

---

# Microsoft guides (added 2026-12-12)

The site is being reorganised into Data#3 practices (Networking, Hybrid Cloud, Cybersecurity, Collaboration, End User Computing), with a Cisco page and/or a Microsoft page per practice. All the rules above apply to Microsoft pages too, with these differences.

## No source deck: research-and-write
There's no deck to convert. Build each checklist from **primary, current, public sources**, and cite them in the `::: sources` block:
- **Microsoft:** Microsoft Learn security and hardening docs, Microsoft security baselines (Security Compliance Toolkit), product security best-practice pages, and Microsoft Security Response Center (MSRC) advisories.
- **Australian government:** the Essential Eight, the ASD Blueprint for Secure Cloud, and ASD/ACSC hardening guides (e.g. Windows 11 and Microsoft 365 Apps hardening, Active Directory guidance such as "Detecting and mitigating Active Directory compromises"). These matter to Australian readers, so map controls to the Essential Eight where they apply, e.g. "(Essential Eight: restrict administrative privileges)".
- **CISA:** the SCuBA secure configuration baselines for Microsoft 365, and CISA guidance on exploited Microsoft products.

Rules:
- Verify every control, setting name, licence requirement and date on a live page before you write it. If you can't verify it, leave it out.
- Today is 12 December 2026. Your built-in knowledge may be out of date: Microsoft renames products and settings often, so check current names (e.g. Microsoft Entra ID, not Azure AD; Microsoft Defender XDR; Microsoft Purview).
- Don't recommend third-party products.

## Licence requirements
Many Microsoft controls depend on licence tier. Say so in brackets after the product, e.g. **Require phishing-resistant MFA for admins (Microsoft Entra Conditional Access, Entra ID P1).** Use the current licence names.

## Control-first wording (Microsoft)
- Good: **Block legacy authentication for every user (Microsoft Entra Conditional Access, Entra ID P1).**
- Bad: **Use Conditional Access to block legacy auth.**

## Checklist groups for Microsoft pages
Keep the four-step structure. Use these group headings, adapting the wording where a step doesn't fit (e.g. cloud services: "Keep current and supported"):
1. Patch and lifecycle
2. Lock down administration
3. Harden the configuration
4. Monitor and detect

Five bullets per group is typical; go up to seven where the product needs it.

## Microsoft page format
Same as above, with:
- **"Security add-ons" section:** call it `## Licensing and add-ons {#add-ons}` and use a short table: Capability | Licence | What it does here. Link products to `add-ons-microsoft.html#<id>` only if that id is listed below; otherwise don't link.
- **Evergreen links:** link "the latest security update" or similar to `current-threats-microsoft.html#<practice>`, using `#cybersecurity`, `#hybrid-cloud`, `#collaboration` or `#end-user-computing`.

## Microsoft page slugs and anchors (use exactly these)
- cybersecurity-microsoft-identity.md: `#active-directory`, `#ad-cs`, `#ad-fs`, `#entra-connect`, `#entra-id`
- cybersecurity-microsoft-secops.md: `#defender-xdr`, `#defender-endpoint`, `#defender-office`, `#defender-identity`, `#sentinel`, `#purview`
- hybrid-cloud-microsoft.md: `#windows-server`, `#hyper-v`, `#sql-server`, `#azure`
- collaboration-microsoft.md: `#exchange-server`, `#exchange-online`, `#sharepoint-server`, `#sharepoint-online`, `#teams`
- end-user-computing-microsoft.md: `#windows-11`, `#intune`, `#virtual-desktops`
- add-ons-microsoft.md: `#licensing`, `#entra-id-p1-p2`, `#defender-plans`, `#sentinel`, `#purview`, `#secure-score`
- current-threats-microsoft.md: `#cybersecurity`, `#hybrid-cloud`, `#collaboration`, `#end-user-computing`

Each file starts with front matter: `title`, `short`, `order`, `description` and `eyebrow` (the practice name, e.g. `eyebrow: Cybersecurity · Microsoft`).

---

# Palo Alto Networks guides (added 2026-12-12)

All the general rules and the Microsoft "research-and-write" rules apply, with these differences.

## Sources
Use primary, current, public sources:
- **Palo Alto Networks:**
  - TechDocs (docs.paloaltonetworks.com): PAN-OS Administrator's Guide; "Best Practices for Securing Administrative Access"; the Day 1 configuration and best practices docs; Panorama, Strata Cloud Manager, GlobalProtect, Prisma Access, Prisma SD-WAN, Cortex XDR/XSIAM and Cortex Cloud admin guides.
  - Security advisories: security.paloaltonetworks.com.
  - End-of-life summary pages.
  - Knowledge base articles where TechDocs are thin.
- **Government:** CISA (KEV and advisories) and ASD (cyber.gov.au alerts, the Essential Eight).
- Verify every control, setting name, menu path, default, subscription requirement and date on a live page. Leave out anything you can't verify. Palo Alto renames products often (e.g. Prisma Cloud → Cortex Cloud; Prisma SD-WAN; Strata Cloud Manager; Advanced Threat Prevention), so use the current names and mention a former name once where it helps.

## Subscriptions and licences
Many PAN-OS controls need a subscription. Say so in brackets, e.g. **Block known command-and-control traffic (Advanced Threat Prevention subscription).** Use current subscription names.

## Control-first wording (Palo Alto)
- Good: **Keep the management interface off the internet and limit it to a management network (PAN-OS permitted IP addresses).**
- Bad: **Configure permitted IPs on the MGT interface.**

## Checklist groups
Use the same four groups as Microsoft: Patch and lifecycle · Lock down administration · Harden the configuration · Monitor and detect. Cloud services may use "Keep current and supported" for the first group.

## Page slugs and anchors (use exactly these)
- cybersecurity-paloalto.md: `#ngfw`, `#panorama`, `#globalprotect`
- networking-paloalto.md: `#prisma-access`, `#prisma-sdwan`
- cybersecurity-paloalto-cortex.md: `#cortex-xdr`, `#cortex-cloud`
- add-ons-paloalto.md: `#subscriptions`, `#strata-cloud-manager`, `#secure-the-tools`
- current-threats-paloalto.md: `#cybersecurity`, `#networking`

Use `## Subscriptions and licences {#add-ons}` as the add-ons section heading on checklist pages, and link products to `add-ons-paloalto.html#subscriptions`. For specific vulnerabilities and fixed releases, link to `current-threats-paloalto.html#cybersecurity` or `#networking`.
Front matter needs `eyebrow`, e.g. `eyebrow: Cybersecurity · Palo Alto Networks`.

## Page format (December 2026 redesign; pilot: products/cisco-catalyst-standalone.md)

**This section replaces the page-format, anchor and slug sections above.** Pages are now one product each.

- File: `content/products/<vendor>-<product>.md`, front matter `title`, `vendor`, `practice`, `order`. The breadcrumb (Home › Practice › Vendor › Product) is generated.
- Body: one-line scope paragraph, optional one-line `::: warning`, then the five framework groups (below), each a `::: checklist`. Finish with one `::: sources` block.
- Each control is one line: bold imperative action, then the command, menu path or key fact. No explanatory sentences.
- Link to other products by file: `[standalone checklist](cisco-catalyst-standalone.html)`. Link to controls only through search; their ids (`patch-c3`) change when items move.
- Add-ons and licensing live on the vendor reference pages (`add-ons-<vendor>.md`), not on product pages.

## Framework groups (December 2026; supersedes the group lists above)

Every product page uses exactly these `##` groups, in this order. The build stops if a group is missing from the order or misnamed:

1. `## Discover`: keep a live inventory of every instance, its release and its exposure, using the product's own tooling.
2. `## Prioritise`: the advisory feeds to subscribe to, and how each new advisory or CISA KEV entry is matched against the inventory.
3. `## Patch`: patching at scale: golden images, staged rollout, HA order, rollback, a pre-approved emergency change for the Essential Eight 48-hour path.
4. `## Harden`: configuration and admin access. Use `###` sub-headings when there's more than one set (e.g. `### Admin access`, `### Configuration`, `### Toll fraud`). End with drift detection.
5. `## Validate`: monitoring, plus proof the fix landed (every device on the fixed release; drift alerts).

Fixed items every product page must keep (December 2026):
- Cisco products whose devices Cisco Live Protect supports: `## Patch` item 1 is **Shield first, then patch (Cisco Live Protect).** It always comes first: the shield buys the time to patch in the planned window; retire it once the fixed release is in. Always ends "Check with Cisco for current device support." The items below then move down one.
- `## Patch`, item 1 (2 after Live Protect): **Patch from a central platform: deploy <vendor-recommended platform> (<licence>).** Customers need a platform to patch from, not just a patching task.
- `## Patch`, item 2 (3 after Live Protect): **Patch exploited flaws in hours, not weeks.** The product's rapid path (pre-staged images, expedite or hotpatch, interim mitigations, pre-approved emergency change), ending with the standard ISM sentence: "ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8))."
- `## Harden` ends with `### Drift and posture`; its first item is **Watch for drift from a central platform: deploy <tool>.**
- `## Validate` has one **Re-validate the security posture on a schedule (<tool>).** item.

These are ongoing processes, not one-off tasks: write the control as something the customer runs ("Match each new advisory to the inventory the same day"), not something they check once. Use timeframes only from the Essential Eight or another cited source; otherwise write "set and record a target". Link the matching capability page for the generic process.

## Capability pages (`content/topics/<pillar>-<id>.md`)

One page per framework topic (20 in all, 4 per pillar). Front matter:
```
---
title: Network firmware and appliance updates
pillar: patch            # discover, prioritise, patch, harden or validate
order: 3                 # within the pillar
practices: networking, security   # optional; empty = every practice
vendors: cisco, paloalto          # optional; empty = vendor-neutral
service: Network firmware and appliance updates   # rendered as "Data#3 can help: …"
---
```
Body: a one-line scope, then `## Own it`, `## Cadence and triggers`, `## Do it`, `## Prove it` (each a `::: checklist`), then `## Product checklists` (a plain list linking product pages at the pillar anchor, e.g. `cisco-catalyst-standalone.html#patch`), then `::: sources`.

- Don't repeat product controls; link to them.
- No CVE numbers. Link to the current-threats pages.
- Third-party products (Tenable, SecurityHQ, Backup Assure): name them in brackets, and make only claims their own sites support. Keep each control doable with any equivalent tool.
