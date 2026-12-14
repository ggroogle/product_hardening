---
title: Calling edge: Expressway, CUBE and Local Gateway
vendor: cisco
practice: collaboration
order: 39
---

Expressway (including Mobile and Remote Access), Cisco Unified Border Element (CUBE) and Webex Calling Local Gateway routers: where calling meets the internet and the PSTN. Internet-facing, so check them first.

## Discover

::: checklist
- **Keep a live inventory of every Expressway, CUBE and Local Gateway with its release.** Expressway: Overview page; routers: `show version`; Webex Calling: Services > Calling > Call Routing > Trunk (certificate-based trunks: Services > PSTN & Routing > Gateway configurations > Trunk).
- **Record which Expressway-E and CUBE ports face the internet.** External scan compared with the ports you opened. See [Attack surface and asset discovery](discover-attack-surface.html).
- **Track end of support per platform.** See [End-of-life hardware and software review](discover-end-of-life.html).
:::

## Prioritise

::: checklist
- **Subscribe to Expressway and IOS XE advisories.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory. Cisco Software Checker for CUBE and Local Gateway IOS XE.
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#collaboration). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Upgrade Expressway to a supported, fixed release.** Fixed release in the latest hardening advisory: [Current threats](current-threats-cisco.html#collaboration).
- **Keep IOS XE on CUBE and Local Gateway routers on a release Cisco still patches.**
- **Check every Expressway-C, Expressway-E and router against Cisco security advisories.**
- **Renew CA-signed certificates before they expire.** Expired certificates break TLS and tempt people to weaken settings.
- **Back up every Expressway and router config off the box; test a restore.**
- **Pre-approve an emergency change: Expressway-E, CUBE and Local Gateways are internet-facing.** 48 hours. [Essential Eight timeframes](framework.html#e8).
- **Upgrade Expressway clusters primary first, then subordinates one at a time.** Expressway-E cluster before Expressway-C; per peer: back up, Maintenance > Maintenance mode On, Maintenance > Upgrade; continue only when the peer is healthy. See [Network firmware and appliance updates](patch-network-firmware.html).
:::

## Harden

### Admin access

::: checklist
- **Replace the default admin with named accounts.**
- **Admin pages from management networks only.** Never exposed to the internet.
:::

### Configuration

::: checklist
- **Open only the firewall ports Expressway needs.** Close everything else on both sides of Expressway-E.
- **Turn on automated intrusion protection.** Blocks addresses that repeatedly fail authentication.
- **Harden Mobile and Remote Access (MRA).** OAuth or SSO token authorisation, minimal HTTP allow list, automated protection covering MRA ("Automated Protection in MRA Deployments", X15.5 guide).
- **TLS 1.2 minimum; disable unused protocols.** X15.5 defaults to TLS 1.2; check older settings weren't carried over.
:::

### Toll fraud

::: checklist
- **Stop unauthenticated callers reaching PSTN or internal numbers (Expressway call policy).** Call policy and search rules so calls arriving from the internet through Expressway-E can't reach PSTN or internal number patterns.
- **Trusted list on CUBE and Local Gateway: known SIP peers only.** Your carrier, Unified CM (and CVP if used) and the current Webex Calling signalling ranges.
- **Route known number ranges, not catch-all dial peers.** Catch-all peers can send any call to the PSTN.
- **Keep silent-discard and IP address trust checking on.** `silent-discard untrusted` and `ip address trusted authenticate` are on by default; add extra SIP peers with `ip address trusted list`.
- **TLS and SRTP on every SIP trunk leg.** Disable SIP on port 5060 once TLS is in use.
:::

### Drift

::: checklist
- **Compare CUBE and Local Gateway config with the baseline on a schedule.** `show archive config differences <baseline-file> system:running-config`. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
:::

## Validate

::: checklist
- **Expressway and CUBE logs to your SIEM (Splunk).**
- **Alert on blocked addresses and failed logins.**
- **Alert on call spikes to international numbers.** Toll fraud usually runs overnight and at weekends.
- **Alert on configuration and admin changes.** Especially call policy and dial peers.
- **Quarterly: review call policy and dial peers.** Remove rules and peers no longer needed.
- **After each patch window, confirm every peer and router runs the fixed release.** Expressway Overview and Maintenance > Upgrade pages; System > Clustering shows the database Active; routers: `show version`.
- **Rescan Expressway-E, CUBE and Local Gateways from the internet.** See [Exposure validation](validate-exposure-tenable.html).
:::

::: sources
**Sources:** [Cisco Guide to Harden Cisco Unified Border Element (CUBE) Enterprise Devices](https://www.cisco.com/c/en/us/support/docs/unified-communications/unified-border-element/220380-cisco-guide-to-harden-cisco-unified-bord.html) · [Cisco Expressway Administrator Guide (X15.5)](https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/expressway/admin_guide/X15-5/exwy_b_cisco-expressway-administrator-guide-x155.html) · [Configure Local Gateway on IOS XE for Webex Calling](https://help.webex.com/en-us/article/jr1i3r)
· [Expressway Administrator Guide X15.5: Maintenance](https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/expressway/admin_guide/X15-5/exwy_b_cisco-expressway-administrator-guide-x155/exwy_m_maintenance.html) · [Upgrade checklist for Expressway](https://www.cisco.com/c/en/us/support/docs/unified-communications/expressway/226432-upgrade-checklist-for-expressway.html) · [Configure trunks, route groups and dial plans for Webex Calling](https://help.webex.com/n0xb944/Configure-trunks,-route-groups,-and-dial-plans-for-Webex-Calling) · [IOS XE Configuration Replace and Configuration Rollback: config diff](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/config-mgmt/configuration/xe-16/config-mgmt-xe-16-book/cm-config-diff.html) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model)
:::
