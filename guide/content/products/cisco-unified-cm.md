---
title: Unified Communications Manager
vendor: cisco
practice: collaboration
order: 34
---

On-premises Unified CM clusters, with Unity Connection and IM and Presence. Applies to every cluster, including those your managed service provider runs.

## Discover

::: checklist
- **Keep a live inventory of every cluster, node and release.** Webex Cloud-Connected UC: Services > Connected UC > UC Management > Inventory (product and version per node); on each node: `show version active`.
- **Include Engineering Special and COP files.** `show version active` lists them.
- **Track end of software maintenance per release.** See [End-of-life hardware and software review](discover-end-of-life.html).
- **Confirm admin pages and SIP ports aren't reachable from the internet.** External scan of your public ranges. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Subscribe to Unified CM, Unity Connection and IM and Presence advisories.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory.
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#collaboration). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: upgrade each cluster from its publisher, not Prime Collaboration Deployment.** Cisco Unified OS Administration > Software Upgrades: Cluster Software Location (Apply to All Nodes; every node 14SU2 or later), Install/Upgrade Cluster or `utils system upgrade cluster` (from 12.5(1)), Restart/Switch-Version Cluster for the reboot order. PCD is end of life: last release 15 SU5, support ends 11 October 2027. See [Patch and config automation](patch-automation.html).
- **Patch exploited flaws in hours, not weeks.** Install the fixed release to the inactive partition across the cluster ahead of time, then switch versions cluster-wide in the change; the advisory's workaround until then; a pre-approved emergency change. [Essential Eight timeframes](framework.html#e8). ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Keep Unified CM, Unity Connection and IM and Presence on a supported SU.** Every node on a release Cisco still patches; replace releases past end of software maintenance.
- **Upgrade every node to the fixed release in the latest hardening advisory.** Include Engineering Special (ES) builds in the check. Fixed releases: [Current threats](current-threats-cisco.html#collaboration).
- **Back up every node and test a restore.** Scheduled Disaster Recovery System (DRS) backups for Unified CM, Unity Connection and UCCX, or a validated backup tool such as [Backup Assure](add-ons-cisco.html#backup-assure) (third-party).
- **Install to the inactive partition; switch versions in the window.** Publisher first; `utils system switch-version`; revert on every server in the same order as the upgrade.
:::

## Harden

### Admin access

::: checklist
- **SSO with MFA for every admin login (Cisco Duo).** No shared or password-only admin accounts.
- **Named admin accounts with narrow roles.**
- **OS administration and CLI for named admins only.** Platform administrator account is break-glass only.
- **Lock accounts after failed logins.** Credential policies for application user passwords, end user passwords (not under LDAP authentication) and PINs: User Management > User Settings > Credential Policy.
- **Admin pages from management networks only.** Block them from user and guest networks.
:::

### Configuration

::: checklist
- **Encrypt signalling and media: mixed mode, or SIP OAuth for soft clients.** Mixed mode (`utils ctl set-cluster mixed-mode`) needs export-controlled functionality allowed in Smart Licensing, and doesn't encrypt calls alone: apply encrypted security profiles to phones and trunks (TLS, SRTP). SIP OAuth encrypts Jabber and Webex App without mixed mode or CAPF.
- **Disable the PC port on IP desk phones where unused.** Phone's product-specific configuration in Unified CM.
:::

### Toll fraud

::: checklist
- **Bar international and premium calls by default.** Block 0011 (international) and 19xx (premium); allow them only for users who need them.
- **Calling search spaces per device.** Each phone, line and trunk gets only the partitions it needs.
- **Block off-net to off-net transfers and conferences.** System > Service Parameters > Cisco CallManager: `Block OffNet to OffNet Transfer` = `True` (default False); `Drop Ad Hoc Conference` = `When No OnNet Parties Remain in the Conference`. The transfer block works only once gateways and trunks are marked on-net or off-net.
- **Disable auto-registration of new phones.** System > Cisco Unified CM: tick `Auto-registration Disabled on this Cisco Unified Communications Manager`. Register phones deliberately.
- **Rewrite Unity Connection restriction tables for Australian dialling.** Defaults assume North American dialling with access code 9 and block nothing here. Block 0011 and 19xx, set voicemail PIN rules, and restrict the rerouting and out-of-dialog REFER calling search spaces on the Unified CM trunk to Unity Connection.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: turn on Unified CM Detailed Audit Logging.** Cisco Unified Serviceability > Tools > Audit Log Configuration: Detailed Audit Logging (off by default) records added, updated and deleted items with the changed values. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Export the dial plan and service parameters on a schedule; compare with the baseline.** Bulk Administration > Import/Export > Export. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Watch certificate expiry across clusters (Webex Cloud-Connected UC).** Services > Connected UC > Certificate Management: expired and expiring certificates for Unified CM, IM and Presence, Unity Connection and Emergency Responder; email notices 30–365 days before expiry.
- **Re-baseline after each SU or major release.** Check the release notes and the security guide for new or changed defaults; re-export the dial plan and service parameters as the new baseline.
- **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes every user or device allowed international or premium calls.
:::

## Validate

::: checklist
- **CDRs, audit logs and syslog to your SIEM (Splunk).**
- **Alert on international calls outside business hours.** Toll fraud usually runs overnight and at weekends.
- **Alert on admin logins and dial plan changes.** Especially new route patterns and calling search space changes.
- **Investigate unknown or unregistered devices.** Any phone without a matching request.
- **Quarterly: review admins and the dial plan.** Remove stale accounts and permissions.
- **After each patch window, confirm every node runs the fixed release.** `show version active` on each node; Connected UC inventory.
- **Rescan every node after each fix.** See [Vulnerability management as a service](validate-vmaas.html).
- **Re-validate the security posture on a schedule (Bulk Administration, Cloud-Connected UC).** Re-export the dial plan and service parameters and compare with the baseline; clear Certificate Management alerts; set and record a target; track the trend.
:::

::: sources
**Sources:** [Security Guide for Cisco Unified Communications Manager, Release 15 and SUs](https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/security/15_0/cucm_b_security-guide-release-15.html) · [Preferred Architecture for Cisco Collaboration 15 On-Premises Deployments, Design Overview](https://www.cisco.com/c/dam/en/us/td/docs/solutions/PA/overview/15x/clbpa15x.pdf)
· [Set up Webex Cloud-Connected UC for on-premises devices](https://help.webex.com/en-us/nzt6c0b/Set-Up-Webex-Cloud-Connected-UC-for-On-Premises-Devices) · [Unified CM 15SU4a ReadMe](https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/sustaining/cucm_b_readme-15su4a.html) · [Unified CM command references (CLI Reference Guide, Release 15)](https://www.cisco.com/c/en/us/support/unified-communications/unified-communications-manager-callmanager/products-command-reference-list.html) · [Bulk Configure Changes with Import/Export](https://www.cisco.com/c/en/us/support/docs/unified-communications/bulk-administration-tool/200596-Bulk-Configure-Changes-with-Import-Expor.html) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Upgrade and Migration Guide for Unified CM and IM and Presence, Release 15: Upgrade Tasks](https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/upgrade/15/cucm_b_upgrade-and-migration-guide_15/cucm_m_upgrade-tasks.html) · [End-of-Life Announcement for Cisco Prime Collaboration Deployment](https://www.cisco.com/c/en/us/products/collateral/unified-communications/unified-communications-manager-callmanager/prime-collaboration-deployment-eol.html) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Administration Guide for Unified CM Release 15: Audit Logs](https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/admin/15/adminGd/cucm_b_administration-guide-15/cucm_b_test-adminguide_chapter_010100.html) · [Certificate Management in Webex Cloud-Connected UC](https://help.webex.com/en-us/article/np48a3j/Certificate-Management-in-Webex-Cloud-Connected-UC)
:::
