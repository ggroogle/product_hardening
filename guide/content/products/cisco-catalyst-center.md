---
title: Catalyst Center
vendor: cisco
practice: networking
order: 3
---

Holds credentials for every managed device. Treat it as a tier 0 system.

## Discover

::: checklist
- **Discover every device Catalyst Center should manage, on a schedule.** Tools > Discovery: CDP, LLDP, IP address range or CIDR; Daily or Weekly recurrence.
- **Export the inventory with platform, release and reachability.** Provision > Inventory: add the Software Image column, then Export. Investigate Unreachable and Unmanaged devices.
- **Track end-of-life per device.** Compliance type EoX - End of Life. See [End-of-life hardware and software review](discover-end-of-life.html).
- **Confirm the appliance, cluster or DR site isn't reachable from the internet.** External scan of your public ranges. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Schedule Security Advisories scans and notifications.** Tools > Security Advisories > Scan Network: Later, Daily or Weekly; turn on security advisory notifications in My Profile and Settings.
- **Watch Critical Security (PSIRT) compliance.** Provision > Inventory, Compliance column; Policy > Compliance Overview.
- **Subscribe to advisories for Catalyst Center itself.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory.
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#networking). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Shield first, then patch (Cisco Live Protect).** 3.3.1+ (controlled availability) deploys shields to C9350, C9550 and C9610 Smart Switches and Catalyst 9800 controllers on IOS XE 26.2.1+; Tools > Security Advisories > Live Protect Shields, ••• > Deploy available, up to 100 devices per deployment; not in air-gap mode; Monitor then Enforce mode (Promote to Enforcing); no reboot; it buys time to patch in the planned window, not instead of patching; retire (deactivate) the shield once the fixed release is installed. Check with Cisco for current device support.
- **Patch from a central platform: keep Catalyst Center on a supported release from System > Software Management, then patch its inventory with SWIM.** Software Management shows the installed and available releases and downloads them from Cisco's connected catalog; back up the database first; an upgrade can take more than 6 hours. Then Provision > Software Image Management: one standard (golden) image per device family, outdated images flagged. See [Patch and config automation](patch-automation.html).
- **Patch exploited flaws in hours, not weeks.** Keep the fixed image distributed to devices ahead of the change and schedule activation (SWIM); ISSU or xFSU where supported; 3.3.1+: the Live Protect shield above as the interim mitigation; a pre-approved emergency change. Internet-facing network devices: 48 hours. [Essential Eight timeframes](framework.html#e8). Catalyst Center's own upgrade won't fit the hour: apply the advisory's workaround first. Check with Cisco for current device support. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Upgrade legacy devices.** They force weak management ciphers to stay enabled.
- **Encrypted backups, stored off the appliance.** Set a backup passphrase; send to a secured remote server, or a validated backup tool such as [Backup Assure](add-ons-cisco.html#backup-assure) (third-party).
- **Enable disaster recovery.**
- **Stage image updates: distribute first, activate in waves.** Provision > Software Image Management > Update Devices: distribution checks, activation checks, Device Activation Order, activation scheduled Later. See [Network firmware and appliance updates](patch-network-firmware.html).
- **Mark a new standard image only after a pilot group passes post-checks.** Image Update workflow: upgrade readiness prechecks and postchecks.
:::

## Harden

### Admin access

::: checklist
- **External auth via Cisco ISE (TACACS+ or RADIUS) with MFA (Cisco Duo).** Map ISE groups to Catalyst Center roles.
- **SUPER-ADMIN-ROLE for a named few only.**
- **One vaulted local break-glass admin.** Only when ISE is unreachable; alert on every use.
- **Rotate the device CLI and SNMP credentials it stores.**
- **Least-privilege roles for API and integration accounts.**
:::

### Appliance

::: checklist
- **Private network, behind a firewall.** Never internet-facing.
- **Separate management and enterprise interfaces.**
- **Replace the self-signed certificate with an internal CA certificate.**
- **Send outbound traffic through an HTTPS proxy.** Allow only the cloud destinations it needs.
- **Disable SFTP compatibility mode where possible.** It keeps weaker algorithms enabled.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Catalyst Center compliance (Switching Essentials; advanced compliance needs Switching Advantage).** Every managed device checked each day (at least weekly), out-of-band changes within 2 minutes; Critical Security (PSIRT), Software Image and EoX (needs Cisco IQ, the successor to CX Cloud, with Consent to Connect) alongside the configuration checks; turn checks on and set severity in Policy > Compliance Settings. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Keep compliance running and fix every failure.** Startup versus Running Configuration, Network Profile, Network Settings and Rule-based compliance; on demand: Actions > Compliance > Run Compliance. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Check managed devices against Cisco's hardening guides (Cisco IQ, Standard or Signature support tier).** Assessments > Overview: Security Hardening and Configuration findings by severity; rules update when Cisco updates its OS hardening guides; Signature adds generated fix configuration. Signature: IOS and IOS XE findings include Catalyst Center-specific guidance.
- **Re-baseline after each Catalyst Center upgrade.** Re-check Compliance Settings, templates and network profiles against the baseline; post-upgrade compliance data takes about a day.
- **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Acknowledge only recorded violations (device Compliance > Summary).
:::

## Validate

::: checklist
- **Audit logs and syslog to a central platform (Splunk).**
- **Alert on admin changes and template pushes.** One push can change many devices.
- **Review Security Advisories weekly.**
- **Treat shield hits as attack signals (Cisco Live Protect).** Tools > Security Advisories > Live Protect Shields, Events column (Monitoring and Enforcing events); investigate the source. Check with Cisco for current device support.
- **Re-validate the security posture on a schedule (Catalyst Center, Cisco IQ).** Report compliance and image check failures from Policy > Compliance Overview, plus Cisco IQ Security Hardening findings; compliance runs daily, set and record a review target; track the trend.
- **Quarterly: review roles, users and API access.**
- **After each patch window, confirm no device shows Outdated.** Provision > Software Image Management; Software Image compliance. See [Exposure validation](validate-exposure-tenable.html).
:::

::: sources
**Sources:** [Catalyst Center Security Best Practices Guide](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/dna-center/hardening_guide/b_cisco_catalyst_center_security_best_practices_guide.html) · [Catalyst Center Administrator Guide 3.3.x](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/admin-guide/cisco-catalyst-center-admin-guide-3-3-x.html) · [Catalyst Center 3.3.x: Security advisories](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_01011.html) · [Catalyst Center 3.3.x release notes](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/release-notes/cisco-catalyst-center-release-notes-3-3-x.html) · [Release Notes for Cisco C9350 Series Smart Switches, Release Cisco IOS XE 26.2.x](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/release-notes/c9350-series-smart-switches-release-notes-262x.html) · [Release Notes for Cisco C9610 Series Smart Switches, Release Cisco IOS XE 26.2.x](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/release-notes/c9610-series-smart-switches-release-notes-262x.html) · [Catalyst 9800 Wireless Controller release notes, IOS XE 26.2.x](https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/26-2/release-notes/rn-26-2-x-9800.html) · [Cisco Trust Center: Live Protect](https://www.cisco.com/site/us/en/about/trust-center/live-protect.html)
· [Catalyst Center User Guide 3.3.x](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x.html) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Catalyst Center Upgrade Guide](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/dna-center/upgrade/b_cisco_catalyst_center_upgrade_guide.html) · [Catalyst Center User Guide 3.3.x: Manage Software Images](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_0100.html) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Catalyst Center User Guide 3.3.x: Compliance Audit for Network Devices](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/m-compliance-audit-for-network-devices.html) · [Cisco Switching Licensing Feature Matrix](https://www.cisco.com/c/m/en_us/products/software/switching-licensing-feature-matrix.html) · [Cisco IQ What's New](https://www.cisco.com/c/en/us/support/docs/cx/cisco-iq/onboarding-guide/cx225783-cisco-iq-what-s-new.html) · [Cisco IQ: how Cisco Support tiers unlock Cisco IQ capabilities](https://www.cisco.com/c/en/us/customer-success/video/demo/cisco-iq-fundamentals-how-cisco-support-tiers-unlock-cisco-iq-capabilities.html)
:::
