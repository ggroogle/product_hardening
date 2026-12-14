---
title: UCS servers, UCS Manager and Intersight
vendor: cisco
practice: hybrid-cloud
order: 9
---

UCS servers and CIMC, UCS Manager and fabric interconnects, and Intersight: standalone C-Series, UCS Manager domains and Intersight Managed Mode. Skip items for tools you don't run.

## Discover

::: checklist
- **Keep a live inventory of every server and fabric interconnect (Intersight).** Claim every standalone server and UCS Manager domain; Operate > Servers.
- **Rediscover servers after hardware changes.** Server > Actions > System > Rediscover rebuilds the inventory.
- **Track end of support per server and fabric interconnect.** Intersight EOL advisories. See [End-of-life hardware and software review](discover-end-of-life.html).
- **Confirm CIMC, IPMI (UDP 623) or UCS Manager isn't reachable from the internet.** External scan of your public ranges. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Triage Intersight advisories.** Bullhorn icon: security advisories (PSIRT), field notices and EOL; Acknowledge once triaged.
- **Subscribe to CIMC, UCS Manager and fabric interconnect advisories.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory.
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#hybrid-cloud). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch CIMC first, to the fixed release in the latest hardening advisory.** Update CIMC, BIOS and firmware through Intersight. Critical CIMC flaws have given unauthenticated attackers admin access. Fixed releases: [Current threats](current-threats-cisco.html#hybrid-cloud).
- **Upgrade UCS Manager and fabric interconnects.** NX-OS hardening advisories can cover fabric interconnects; upgrade to the fixed UCS Manager or Intersight Managed Mode release in the latest advisory.
- **Replace servers and fabric interconnects past end of support.** No new firmware fixes.
- **UEFI Secure Boot on every server.**
- **Back up UCS Manager and Intersight policies off the system.** Enough to rebuild a domain or server profile.
- **Upgrade servers in bulk from Intersight.** Operate > Servers > select > Upgrade Firmware (similar servers only); reboot only in the window. See [Network firmware and appliance updates](patch-network-firmware.html).
- **UCS Manager: upgrade the subordinate fabric interconnect first.** Evacuate it; Firmware Auto Install > Install Infrastructure Firmware; turn evacuation off and check all paths are up before acknowledging the primary reboot in Pending Activities.
- **Intersight Managed Mode: upgrade fabric interconnects from Intersight.** Infrastructure Service > fabric interconnect > Upgrade Firmware.
- **Pre-approve an emergency change for exploited flaws.** [Essential Eight timeframes](framework.html#e8).
:::

## Harden

### Management access

::: checklist
- **Change every CIMC default password at first setup.** Before CIMC is reachable from a shared network.
- **CIMC and UCS Manager on an isolated management network.** Never reachable from user or internet networks.
- **Disable IPMI over LAN and Serial over LAN where unused.** If IPMI over LAN stays, disable cipher suite 0.
- **Disable vKVM, tunneled vKVM and virtual media where unused.** Each gives console-level control.
- **Disable HTTP, SNMPv1/v2c and other unused services.**
- **Replace self-signed CIMC and UCS Manager certificates with CA-signed ones.**
:::

### Admin access

::: checklist
- **Intersight: SAML SSO with MFA (Cisco Duo).** Duo can also be added through the Duo Authentication Proxy.
- **UCS Manager and CIMC: LDAP, RADIUS or TACACS+.** UCS Manager supports Duo MFA through the Duo Authentication Proxy.
- **A narrow Intersight role per team.** Intersight RBAC scoped to the servers they run.
- **Lock Intersight-claimed standalone servers to Intersight-only config.** Device Connector: `Configuration from Intersight only`; needs Access Mode `Allow Control`. Not for UCS Manager-managed servers; not needed in Intersight Managed Mode. Ends existing sessions and makes local admins effectively read-only.
- **One vaulted break-glass local admin.** With `Configuration from Intersight only` on, it is for recovery and viewing, not configuration.
:::

### Drift

::: checklist
- **Apply settings through server profiles and policies, not locally.** Infrastructure Service > Policies > Create Policy; Configure > Profiles. Local changes are blocked once a policy applies. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Investigate any profile not in Deployed state.** Configure > Profiles > UCS Server Profiles; deploy from the ellipsis menu.
:::

## Validate

::: checklist
- **CIMC, UCS Manager and Intersight logs to your SIEM (Splunk).** CIMC secure remote syslog. The Intersight syslog policy forwards only the SEL; collect the rest separately.
- **Alert on admin logins and policy changes.** Intersight audit logs plus CIMC and UCS Manager logs.
- **Track advisories and drift in Intersight.** Fix servers that drift from their policies.
- **Alert on every KVM and virtual media session.** From forwarded CIMC logs.
- **Quarterly: review accounts and roles.** Remove leavers and unneeded local accounts.
- **After each patch window, confirm every server and fabric interconnect reports the fixed firmware.** Intersight inventory; recheck the advisory. See [Exposure validation](validate-exposure-tenable.html).
:::

::: sources
**Sources:** [Cisco Compute Security Hardening Guide for Standalone Systems](https://www.cisco.com/c/en/us/products/collateral/servers-unified-computing/compute-security-hardening-guide-standalone-wp.html) (V2.0) · [Cisco Compute Intersight Hardening Guide](https://www.cisco.com/c/en/us/products/collateral/cloud-systems-management/intersight/compute-intersight-hardening-guide-wp.html) (V2.2) · [Cisco Compute UCS Manager Hardening Guide](https://www.cisco.com/c/en/us/products/collateral/servers-unified-computing/compute-ucs-manager-hardening-guide.html) (V2.1) · [IPMI Security Vulnerabilities](https://sec.cloudapps.cisco.com/security/center/resources/ipmi_vulnerabilities.html)
· [Acknowledge advisories in Intersight](https://www.cisco.com/c/en/us/customer-success/intersight/getting-started/acknowledge-advisories.html) · [Upgrade UCS Manager](https://www.cisco.com/c/en/us/support/docs/servers-unified-computing/unified-computing-system/223062-video-how-to-upgrade-ucs-manager.html) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model)
:::
