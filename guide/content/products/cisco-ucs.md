---
title: UCS servers, UCS Manager and Intersight
vendor: cisco
practice: hybrid-cloud
order: 9
---

UCS servers and CIMC, UCS Manager and fabric interconnects, and Intersight: standalone C-Series, UCS Manager domains and Intersight Managed Mode. Skip items for tools you don't run.

## Patch

::: checklist
- **Patch CIMC first, to the fixed release in the latest hardening advisory.** Update CIMC, BIOS and firmware through Intersight. Critical CIMC flaws have given unauthenticated attackers admin access. Fixed releases: [Current threats](current-threats-cisco.html#hybrid-cloud).
- **Upgrade UCS Manager and fabric interconnects.** NX-OS hardening advisories can cover fabric interconnects; upgrade to the fixed UCS Manager or Intersight Managed Mode release in the latest advisory.
- **Replace servers and fabric interconnects past end of support.** No new firmware fixes.
- **UEFI Secure Boot on every server.**
- **Back up UCS Manager and Intersight policies off the system.** Enough to rebuild a domain or server profile.
:::

## Management access

::: checklist
- **Change every CIMC default password at first setup.** Before CIMC is reachable from a shared network.
- **CIMC and UCS Manager on an isolated management network.** Never reachable from user or internet networks.
- **Disable IPMI over LAN and Serial over LAN where unused.** If IPMI over LAN stays, disable cipher suite 0.
- **Disable vKVM, tunneled vKVM and virtual media where unused.** Each gives console-level control.
- **Disable HTTP, SNMPv1/v2c and other unused services.**
- **Replace self-signed CIMC and UCS Manager certificates with CA-signed ones.**
:::

## Admin access

::: checklist
- **Intersight: SAML SSO with MFA (Cisco Duo).** Duo can also be added through the Duo Authentication Proxy.
- **UCS Manager and CIMC: LDAP, RADIUS or TACACS+.** UCS Manager supports Duo MFA through the Duo Authentication Proxy.
- **A narrow Intersight role per team.** Intersight RBAC scoped to the servers they run.
- **Lock Intersight-claimed standalone servers to Intersight-only config.** Device Connector: `Configuration from Intersight only`; needs Access Mode `Allow Control`. Not for UCS Manager-managed servers; not needed in Intersight Managed Mode. Ends existing sessions and makes local admins effectively read-only.
- **One vaulted break-glass local admin.** With `Configuration from Intersight only` on, it is for recovery and viewing, not configuration.
:::

## Monitoring

::: checklist
- **CIMC, UCS Manager and Intersight logs to your SIEM (Splunk).** CIMC secure remote syslog. The Intersight syslog policy forwards only the SEL; collect the rest separately.
- **Alert on admin logins and policy changes.** Intersight audit logs plus CIMC and UCS Manager logs.
- **Track advisories and drift in Intersight.** Fix servers that drift from their policies.
- **Alert on every KVM and virtual media session.** From forwarded CIMC logs.
- **Quarterly: review accounts and roles.** Remove leavers and unneeded local accounts.
:::

::: sources
**Sources:** [Cisco Compute Security Hardening Guide for Standalone Systems](https://www.cisco.com/c/en/us/products/collateral/servers-unified-computing/compute-security-hardening-guide-standalone-wp.html) (V2.0) · [Cisco Compute Intersight Hardening Guide](https://www.cisco.com/c/en/us/products/collateral/cloud-systems-management/intersight/compute-intersight-hardening-guide-wp.html) (V2.2) · [Cisco Compute UCS Manager Hardening Guide](https://www.cisco.com/c/en/us/products/collateral/servers-unified-computing/compute-ucs-manager-hardening-guide.html) (V2.1) · [IPMI Security Vulnerabilities](https://sec.cloudapps.cisco.com/security/center/resources/ipmi_vulnerabilities.html)
:::
