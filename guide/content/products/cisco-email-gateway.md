---
title: Email gateway
vendor: cisco
practice: security
order: 16
---

Secure Email Gateway (formerly ESA) and Secure Email and Web Manager (formerly SMA), hardware or virtual. Microsoft 365 mail: add or replace with [Secure Email Threat Defense](add-ons-cisco.html#email-threat-defense).

::: warning
**Actively exploited.** Three gateway flaws exploited Sep–Dec 2026, all on CISA KEV: two give unauthenticated root and need an AsyncOS upgrade, the third needs an Anti-Spam engine update; apply both. Dec 2025: a flaw exploited through internet-exposed spam quarantine also hit Secure Email and Web Manager. Fixed releases: [Current threats](current-threats-cisco.html#cybersecurity).
:::

## Discover

::: checklist
- **Keep a live inventory of every gateway, model and AsyncOS release.** `version` on each gateway and on Secure Email and Web Manager.
- **Confirm the admin portal or spam quarantine isn't reachable from the internet.** External scan of your public ranges. See [Attack surface and asset discovery](discover-attack-surface.html).
- **Track end of support per appliance.** See [End-of-life hardware and software review](discover-end-of-life.html).
:::

## Prioritise

::: checklist
- **Subscribe to Secure Email Gateway and Secure Email and Web Manager advisories.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory.
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#cybersecurity). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Upgrade AsyncOS to the fixed release on every gateway.** No fixed release on your train: move to one that has it. [Current threats](current-threats-cisco.html#cybersecurity).
- **Update the Anti-Spam engine to the fixed release.** `antispamupdate ironport force` (Intelligent Multi-Scan: `antispamupdate multiscan force`); no reboot. Separate from the AsyncOS fix; you need both.
- **Run Cisco's compromise checks on every gateway.** Each exploited-flaw advisory lists the log searches.
- **Patch Secure Email and Web Manager too.** It has its own fixes in Cisco's hardening releases.
- **Replace x90 hardware (C190, C390, C690, M190, M390, M690).** Support ended 30 September 2025; no fixes for the 2026 flaws. [End-of-life notice](https://www.cisco.com/c/en/us/products/collateral/security/email-security-appliance/eos-eol-notice-c51-742450.html).
- **Back up the config off the appliance after every change.** `System Administration > Configuration File`.
- **Pre-approve an emergency change: gateways are internet-facing.** 48 hours. [Essential Eight timeframes](framework.html#e8).
- **Clustered gateways: every machine on the same build.** `upgrade` offers to disconnect the cluster (answer Y); upgrade every machine, then reconnect them with `clusterconfig`. See [Network firmware and appliance updates](patch-network-firmware.html).
- **Before each upgrade: check health and save the config.** `status`, `displayalerts`, `saveconfig`.
:::

## Harden

### Management access

::: checklist
- **Separate mail and management interfaces.** Management on its own interface and network.
- **Keep the admin portal and spam quarantine off the internet.**
- **HTTPS and SSH only for management; disable HTTP and FTP.** Check every interface, not just management.
- **SAML 2.0 SSO with MFA (Cisco Duo).** Duo as the identity provider.
- **Change the default admin password; one named account per admin.**
:::

### Configuration

::: checklist
- **Put the gateway behind a filtering firewall.** Only trusted hosts reach anything other than mail delivery.
- **Verify SPF, DKIM and DMARC on inbound mail.**
- **Restrict relaying to your own domains and hosts.**
- **Enable file analysis and outbreak filters.**
- **Throttle low- and no-reputation senders.** `Mail Policies > HAT Overview`: `SUSPECTLIST` sender group to the `THROTTLED` policy. Default `UNKNOWNLIST` uses `ACCEPTED`, not `THROTTLED`.
:::

### Drift

::: checklist
- **Compare the saved config with the approved baseline on a schedule.** `saveconfig` or `showconfig` output diffed against the baseline file. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
:::

## Validate

::: checklist
- **Mail and audit logs to an external SIEM (Splunk).** On-box logs can be altered by an attacker with root.
- **Alert on admin logins and config changes.** Investigate any change not matched to a planned task.
- **Alert on quarantine releases and new content filters.** Attackers use both to pass malicious mail.
- **Retain logs long enough to investigate.** Attacks are often found weeks later.
- **Quarterly: review admin accounts and mail policy exceptions.**
- **After each patch window, confirm every gateway reports the fixed release.** `version`; `status` shows Online; `tail mail_logs` for mail flow.
- **Rescan the gateway's internet-facing addresses after each fix.** See [Exposure validation](validate-exposure-tenable.html).
:::

::: sources
**Sources:** [Cisco advisory cisco-sa-esa-inj-2bLVGmhX](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-inj-2bLVGmhX) · [Cisco advisory cisco-sa-esa-afw-zqYJkjxp](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-afw-zqYJkjxp) · [Cisco advisory cisco-sa-esa-code-inj-8zUTerfW](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW) · [Secure Email Gateway and Secure Email and Web Manager Security Hardening Release (cisco-sa-hardening-esa-dfCrfXkm)](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-hardening-esa-dfCrfXkm.html) · Hardening recommendations in [Cisco advisory cisco-sa-sma-attack-N9bf4](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sma-attack-N9bf4) · [Configure Cloud Gateway Gold Configuration (TechNote 210890)](https://cisco.com/c/en/us/support/docs/security/cloud-email-security/210890-Configuration-Best-Practices-for-CES-ESA.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
· [CLI Reference Guide for AsyncOS 16.0.2 for Secure Email Gateway](https://www.cisco.com/c/en/us/td/docs/security/esa/esa16-0-2/cli_reference_guide/b_CLI_Reference_Guide_16-0-2/b_CLI_Reference_Guide_chapter_01.html) · [ESA FAQ: How do you upgrade an ESA that is in a cluster?](https://www.cisco.com/c/en/us/support/docs/security/email-security-appliance/118266-technote-esa-00.html) · [Validate and Troubleshoot an AsyncOS Upgrade on ESA](https://cisco.com/c/en/us/support/docs/security/email-security-appliance/118547-technote-esa-00.html) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model)
:::
