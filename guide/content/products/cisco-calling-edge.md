---
title: Calling edge: Expressway, CUBE and Local Gateway
vendor: cisco
practice: collaboration
order: 39
---

Expressway (including Mobile and Remote Access), Cisco Unified Border Element (CUBE) and Webex Calling Local Gateway routers: where calling meets the internet and the PSTN. Internet-facing, so check them first.

## Patch

::: checklist
- **Upgrade Expressway to a supported, fixed release.** Fixed release in the latest hardening advisory: [Current threats](current-threats-cisco.html#collaboration).
- **Keep IOS XE on CUBE and Local Gateway routers on a release Cisco still patches.**
- **Check every Expressway-C, Expressway-E and router against Cisco security advisories.**
- **Renew CA-signed certificates before they expire.** Expired certificates break TLS and tempt people to weaken settings.
- **Back up every Expressway and router config off the box; test a restore.**
:::

## Admin access

::: checklist
- **Replace the default admin with named accounts.**
- **Admin pages from management networks only.** Never exposed to the internet.
:::

## Hardening

::: checklist
- **Open only the firewall ports Expressway needs.** Close everything else on both sides of Expressway-E.
- **Turn on automated intrusion protection.** Blocks addresses that repeatedly fail authentication.
- **Harden Mobile and Remote Access (MRA).** OAuth or SSO token authorisation, minimal HTTP allow list, automated protection covering MRA ("Automated Protection in MRA Deployments", X15.5 guide).
- **TLS 1.2 minimum; disable unused protocols.** X15.5 defaults to TLS 1.2; check older settings weren't carried over.
:::

## Toll fraud

::: checklist
- **Stop unauthenticated callers reaching PSTN or internal numbers (Expressway call policy).** Call policy and search rules so calls arriving from the internet through Expressway-E can't reach PSTN or internal number patterns.
- **Trusted list on CUBE and Local Gateway: known SIP peers only.** Your carrier, Unified CM (and CVP if used) and the current Webex Calling signalling ranges.
- **Route known number ranges, not catch-all dial peers.** Catch-all peers can send any call to the PSTN.
- **Keep silent-discard and IP address trust checking on.** `silent-discard untrusted` and `ip address trusted authenticate` are on by default; add extra SIP peers with `ip address trusted list`.
- **TLS and SRTP on every SIP trunk leg.** Disable SIP on port 5060 once TLS is in use.
:::

## Monitoring

::: checklist
- **Expressway and CUBE logs to your SIEM (Splunk).**
- **Alert on blocked addresses and failed logins.**
- **Alert on call spikes to international numbers.** Toll fraud usually runs overnight and at weekends.
- **Alert on configuration and admin changes.** Especially call policy and dial peers.
- **Quarterly: review call policy and dial peers.** Remove rules and peers no longer needed.
:::

::: sources
**Sources:** [Cisco Guide to Harden Cisco Unified Border Element (CUBE) Enterprise Devices](https://www.cisco.com/c/en/us/support/docs/unified-communications/unified-border-element/220380-cisco-guide-to-harden-cisco-unified-bord.html) · [Cisco Expressway Administrator Guide (X15.5)](https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/expressway/admin_guide/X15-5/exwy_b_cisco-expressway-administrator-guide-x155.html) · [Configure Local Gateway on IOS XE for Webex Calling](https://help.webex.com/en-us/article/jr1i3r)
:::
