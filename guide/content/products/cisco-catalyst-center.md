---
title: Catalyst Center
vendor: cisco
practice: networking
order: 2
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
- **Keep the appliance on a supported release.**
- **Use Security Advisories to find exposed devices.** Matches Cisco advisories against your inventory.
- **Enforce golden images (SWIM).** One golden image per platform.
- **3.3.1+: deploy shields (Cisco Live Protect).** Smart Switches and Catalyst 9800 on IOS XE 26.2.1+. 3.3.1 is controlled availability. Check with Cisco for current device support.
- **Upgrade legacy devices.** They force weak management ciphers to stay enabled.
- **Encrypted backups, stored off the appliance.** Set a backup passphrase; send to a secured remote server, or a validated backup tool such as [Backup Assure](add-ons-cisco.html#backup-assure) (third-party).
- **Enable disaster recovery.**
- **Stage image updates: distribute first, activate in waves.** Provision > Software Image Management > Update Devices: distribution checks, activation checks, Device Activation Order, activation scheduled Later. See [Network firmware and appliance updates](patch-network-firmware.html).
- **Mark a new standard image only after a pilot group passes post-checks.** Image Update workflow: upgrade readiness prechecks and postchecks.
- **Pre-approve an emergency change for exploited flaws.** Internet-facing network devices: 48 hours. [Essential Eight timeframes](framework.html#e8).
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

### Drift

::: checklist
- **Keep compliance running and fix every failure.** Startup versus Running Configuration, Network Profile, Network Settings and Rule-based compliance; on demand: Actions > Compliance > Run Compliance. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
:::

## Validate

::: checklist
- **Audit logs and syslog to a central platform (Splunk).**
- **Alert on admin changes and template pushes.** One push can change many devices.
- **Review Security Advisories weekly.**
- **Report compliance and image check failures.**
- **Quarterly: review roles, users and API access.**
- **After each patch window, confirm no device shows Outdated.** Provision > Software Image Management; Software Image compliance. See [Exposure validation](validate-exposure-tenable.html).
:::

::: sources
**Sources:** [Catalyst Center Security Best Practices Guide](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/dna-center/hardening_guide/b_cisco_catalyst_center_security_best_practices_guide.html) · [Catalyst Center Administrator Guide 3.3.x](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/admin-guide/cisco-catalyst-center-admin-guide-3-3-x.html)
· [Catalyst Center User Guide 3.3.x](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x.html) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model)
:::
