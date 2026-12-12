---
title: Catalyst Center
vendor: cisco
practice: networking
order: 2
---

Holds credentials for every managed device. Treat it as a tier 0 system.

## Patch

::: checklist
- **Keep the appliance on a supported release.**
- **Use Security Advisories to find exposed devices.** Matches Cisco advisories against your inventory.
- **Enforce golden images (SWIM).** One golden image per platform.
- **3.3.1+: deploy shields (Cisco Live Protect).** Smart Switches and Catalyst 9800 on IOS XE 26.2.1+. 3.3.1 is controlled availability. Check with Cisco for current device support.
- **Upgrade legacy devices.** They force weak management ciphers to stay enabled.
- **Encrypted backups, stored off the appliance.** Set a backup passphrase; send to a secured remote server, or a validated backup tool such as [Backup Assure](add-ons-cisco.html#backup-assure) (third-party).
- **Enable disaster recovery.**
:::

## Appliance

::: checklist
- **Private network, behind a firewall.** Never internet-facing.
- **Separate management and enterprise interfaces.**
- **Replace the self-signed certificate with an internal CA certificate.**
- **Send outbound traffic through an HTTPS proxy.** Allow only the cloud destinations it needs.
- **Disable SFTP compatibility mode where possible.** It keeps weaker algorithms enabled.
:::

## Admin access

::: checklist
- **External auth via Cisco ISE (TACACS+ or RADIUS) with MFA (Cisco Duo).** Map ISE groups to Catalyst Center roles.
- **SUPER-ADMIN-ROLE for a named few only.**
- **One vaulted local break-glass admin.** Only when ISE is unreachable; alert on every use.
- **Rotate the device CLI and SNMP credentials it stores.**
- **Least-privilege roles for API and integration accounts.**
:::

## Monitoring

::: checklist
- **Audit logs and syslog to a central platform (Splunk).**
- **Alert on admin changes and template pushes.** One push can change many devices.
- **Review Security Advisories weekly.**
- **Report compliance and image check failures.**
- **Quarterly: review roles, users and API access.**
:::

::: sources
**Sources:** [Catalyst Center Security Best Practices Guide](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/dna-center/hardening_guide/b_cisco_catalyst_center_security_best_practices_guide.html) · [Catalyst Center Administrator Guide 3.3.x](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/admin-guide/cisco-catalyst-center-admin-guide-3-3-x.html)
:::
