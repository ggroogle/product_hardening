---
title: Cisco data centre
short: Cisco data centre
order: 20
eyebrow: Hybrid Cloud · Cisco
description: How to harden standalone Cisco Nexus switches, Nexus Dashboard and ACI fabrics, and UCS servers managed by UCS Manager or Intersight.
---

Your data centre holds the workloads and data an attacker most wants, and the switches, fabric controllers and server management controllers that run it are high-value targets in their own right. Anyone who controls a Nexus switch, an APIC or a CIMC can reroute traffic, change policy or take over servers below the operating system.

Review each environment by how it is run, and lock down management first. Nexus switches run standalone or from Nexus Dashboard; UCS servers run from UCS Manager or Intersight. Whichever applies, isolate mgmt0, the APIC and every CIMC from user and internet networks.

Start with the at-a-glance table, then work through the checklist for each product you run. Specific fixed releases and advisories change often, so they are listed on the [Current threats](current-threats-cisco.html#hybrid-cloud) page rather than here.

## At a glance {#at-a-glance}

| Environment | Start with |
|---|---|
| [Standalone Nexus switches](#nexus-standalone) | Keep management on mgmt0 in the management VRF<br>Authenticate admins with TACACS+ (Cisco ISE) and MFA (Cisco Duo); no shared logins<br>Disable NX-API, Bash and Guest Shell if unused; use SNMPv3 and keep CoPP on<br>Run the recommended NX-OS release<br>Where the model supports it, apply Live Protect shields until each fix is installed |
| [Nexus Dashboard and ACI](#nexus-dashboard) | Keep Nexus Dashboard and APIC management interfaces on an isolated out-of-band management network<br>Sign admins in through an OIDC IdP (Okta or Entra ID) with Duo MFA, or through TACACS+ (ISE) or LDAP over SSL; map roles by AV pair<br>Upgrade to the fixed release in the latest Cisco hardening advisory<br>Keep ACI VRFs in enforced mode (the default)<br>Back up Nexus Dashboard and APIC off the cluster and test a restore |
| [UCS servers](#ucs) | Change every CIMC default password<br>Disable IPMI over LAN<br>Isolate the management network<br>Keep firmware current through Intersight<br>Put Intersight admins on SSO with MFA (Cisco Duo) |

## Security add-ons {#add-ons}

These apply in every data centre, from one Nexus pair to a full fabric. Secure Workload and Hypershield protect the workloads; Duo, ISE and Splunk protect admin access.

| Add-on | What it does here |
|---|---|
| [Cisco Duo](add-ons-cisco.html#duo) | Enforces MFA on Nexus Dashboard, APIC, Intersight and UCS Manager admin logins. |
| [Cisco ISE](add-ons-cisco.html#ise) | Gives standalone Nexus switches and APIC one TACACS+ login and command log. |
| [Cisco Secure Workload](add-ons-cisco.html#secure-workload) | Microsegments workloads, so one compromised server cannot reach the rest. |
| [Cisco Hypershield](add-ons-cisco.html#hypershield) | Enforces stateful L3/L4 segmentation in N9300 Smart Switches to limit lateral movement between workloads. |
| [Cisco Live Protect](add-ons-cisco.html#live-protect) | Shields supported Nexus 9000 models (NX-OS 10.6(1)F or later, Essentials licence) from new CVEs without a reboot. Deploy from the switch CLI or API, or from Nexus Dashboard. Retire each shield once patched. NX-OS mode only. |
| [Splunk](add-ons-cisco.html#splunk) | Centralises NX-OS, Nexus Dashboard and Intersight logs, and alerts on admin and fabric changes. |
| [Backup Assure](add-ons-cisco.html#backup-assure) (third-party) | A backup appliance from Backup Assure Pty Ltd, not a Cisco product. Backs up Nexus Dashboard and APIC, and validates each backup so a rebuild works. |

::: note
**Live Protect is advancing quickly.** Check with Cisco for the latest supported devices and releases.
:::

## Standalone Nexus switches {#nexus-standalone}

This checklist covers Nexus switches running NX-OS that you manage one by one, rather than as part of an ACI fabric. It applies whether or not you also use Nexus Dashboard for visibility.

::: sources
**Sources:** [Cisco NX-OS Software Hardening Guide](https://sec.cloudapps.cisco.com/security/center/resources/securing_nx_os.html) · [Cisco Nexus 9000 Series NX-OS Security Configuration Guide, Release 10.6(x)](https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus9000/106x/configuration/security/cisco-nexus-9000-series-nx-os-security-configuration-guide-release-106x.html) · [Cisco Nexus 9000 Series release notes, including NX-OS Live Protect shield release notes](https://www.cisco.com/c/en/us/support/switches/nexus-9000-series-switches/products-release-notes-list.html)
:::

### Patch and lifecycle

::: checklist
- **Run the recommended NX-OS release for each model.** Pick the release Cisco recommends for each platform rather than the newest one available.
- **Check each switch in the Cisco Software Checker.** Upgrade to at least the fixed release in the latest Cisco hardening advisory ([Current threats](current-threats-cisco.html#hybrid-cloud)). Cisco's October 2026 NX-OS hardening release has no workarounds, so upgrading is the fix.
- **Where the model supports it, apply shields until patched (Cisco Live Protect).** Live Protect is built into NX-OS 10.6(1)F and later and needs an Essentials licence or higher. The 10.6(2)F platform list covers N9300 and N9200 fixed switches with at least 24 GB RAM, N9300 Smart Switches and N9400 switches. Each shield lists its own supported models. Deploy shields from the switch CLI or API (`nxsecure`) or from Nexus Dashboard; no reboot is needed, and each shield retires once the fix is installed.
- **Replace Nexus models past end of support.** Switches past end of support get no new fixes, and shields are no substitute.
- **Back up configurations off the switch and test a restore.** Keep copies on a secured server, not only in switch flash.
:::

::: note
**Live Protect is advancing quickly.** Check with Cisco for the latest supported devices and releases.
:::

### Lock down management

::: checklist
- **Keep management on mgmt0 in the management VRF.** Keep the management network separate from production traffic.
- **Authenticate admins with TACACS+ and MFA (Cisco ISE, Cisco Duo).** ISE 3.3 Patch 1 and later support Duo MFA natively for TACACS+ (push or phone only); earlier releases use the Duo Authentication Proxy over RADIUS.
- **Assign least-privilege roles and remove shared logins.** Every change should trace back to a named person.
- **Limit SSH and SNMP to the management subnet.** Allow only the hosts and subnets that need to reach the switch.
- **Keep one break-glass local account in a vault.** Use it only when TACACS+ is unreachable, and change its password after each use.
:::

### Harden the switch

::: checklist
- **Keep the default strict CoPP profile and watch for drops.** Strict is the default; a tested custom copy is fine. Investigate unexpected CoPP drops.
- **Disable NX-API, Bash, Guest Shell and Telnet where unused.** Guest Shell has been abused in real NX-OS intrusions, and CISA lists disabling it as [countermeasure CM0148](https://www.cisa.gov/eviction-strategies-tool/info-countermeasures/CM0148). Bash is a separate feature and is off by default; keep it off.
- **Bind NX-API to the management VRF with TLS 1.2.** If you need NX-API, keep it off production interfaces. NX-API restricts TLS to TLSv1.2 by default.
- **Use SNMPv3 only and turn off unused features.** Remove SNMPv1 and v2c communities, and disable any NX-OS feature you do not use.
- **Authenticate routing peers and NTP sources.** This stops an attacker injecting routes or shifting the switch clock.
:::

### Monitor and detect

::: checklist
- **Sync time with NTP and send syslog to your SIEM (Splunk).** Accurate, central logs are what make every other alert usable.
- **Log every command through TACACS+ accounting (Cisco ISE).** You get a record of who changed what, and when.
- **Alert on admin logins and configuration changes.** Look for logins at odd hours, from unexpected sources, or to the break-glass account.
- **Treat Live Protect shield hits as attack signals.** Each hit is logged (`show nxsecure log`); investigate the source rather than relying on the shield alone.
- **Review accounts and roles every quarter.** Remove leavers and roles that are no longer needed.
:::

## Nexus Dashboard and ACI {#nexus-dashboard}

This checklist covers the Nexus Dashboard cluster and the ACI fabrics and APIC controllers it manages. Nexus Dashboard and APIC hold the keys to the whole fabric, so treat them as tier-zero systems.

::: sources
**Sources:** [Configuring Users, Roles, and Security, Release 4.3.1](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/configuring-users-and-security.html) · [Managing Certificates in your Nexus Dashboard, Release 4.3.1](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-certificates.html) · [Cisco ACI Hardening](https://www.cisco.com/c/en/us/td/docs/dcn/whitepapers/cisco-aci-hardening.html)
:::

### Patch and lifecycle

::: checklist
- **Upgrade Nexus Dashboard to a fixed, supported release.** Use the fixed release in the latest Cisco hardening advisory ([Current threats](current-threats-cisco.html#hybrid-cloud)). Some older trains get no fix and need a migration to a newer train, so check the advisory early.
- **Keep APIC and fabric switch software in step.** NX-OS hardening advisories can also cover ACI-mode switches; upgrade them to the fixed ACI release in the latest advisory.
- **Push shields to eligible switches in Nexus Dashboard-managed NX-OS fabrics (Cisco Live Protect).** Nexus Dashboard supports Live Protect on fabrics deployed in managed mode only. It needs telemetry, and Intersight connectivity or an air-gapped upload of shields. Support for ACI-mode fabrics is not documented; confirm with Cisco.
- **Back up the cluster and APIC off-box and validate the backups.** Schedule Nexus Dashboard's encrypted remote backups and APIC configuration backups, or use a validated backup tool such as [Backup Assure](add-ons-cisco.html#backup-assure) (third-party).
- **Test a restore of the cluster every year.** A backup you have never restored is not a recovery plan.
:::

::: note
**Live Protect is advancing quickly.** Check with Cisco for the latest supported devices and releases.
:::

### Lock down the cluster

::: checklist
- **Keep management interfaces on an isolated out-of-band network.** Put Nexus Dashboard and APIC management interfaces on an isolated out-of-band management network, never the internet. The Nexus Dashboard data interface still has to reach the fabrics.
- **Replace the self-signed certificate with a CA-signed one.** This lets admins and integrations verify they are talking to the real cluster.
- **Turn on peer certificate checks for every fabric.** Enable `Verify Peer Certificate` when you onboard each fabric.
- **Keep minimum TLS at 1.2 and trim weak ciphers.** Nexus Dashboard sets the minimum TLS version (TLSv1.2 by default, with a TLSv1.3 option) separately from the SSL cipher list. Use 1.3 where clients allow, and trim weak TLS and SSH ciphers, MACs and key exchanges.
- **Set short idle and session timeouts.** The web session timeout defaults to 20 minutes; shorten it if your policy requires.
:::

### Control admin access

::: checklist
- **Sign admins in centrally with MFA (Cisco Duo, Cisco ISE).** Sign admins in through an OIDC IdP (Okta or Microsoft Entra ID) with Duo MFA, or through TACACS+ (ISE) or LDAP over SSL; map roles by AV pair. Duo is the only supported MFA client and works through the OIDC IdP. APIC supports Duo MFA from 5.0(1), alongside TACACS+, LDAP, RADIUS, SAML and OAuth 2.0.
- **Give each team a security domain and a narrow role.** Scope each admin to the fabrics and objects they run.
- **Limit full admin rights to a few named people.** Everyone else gets a role that matches their job.
- **Hold fabric credentials in a vault integration.** Nexus Dashboard can use an external credential store such as CyberArk, so switch credentials are not kept in the cluster.
- **Keep one break-glass local admin in a vault.** Use it only when the identity provider is unreachable.
:::

### Monitor and detect

::: checklist
- **Send audit and event logs to your SIEM (Splunk).** Send APIC TACACS+ accounting to Cisco ISE as well, for a command log.
- **Alert on admin logins and policy changes.** Pay most attention to changes to contracts, VRFs and admin roles.
- **Check fabric anomalies and compliance daily.** Use Nexus Dashboard to spot configuration drift and unexpected behaviour early.
- **Keep ACI VRFs in enforced mode (the default) and alert on any change.** An unenforced VRF lets every endpoint talk to every other endpoint.
- **Review users, roles and security domains every quarter.** Remove leavers and access that is no longer needed.
:::

## UCS servers, UCS Manager and Intersight {#ucs}

This checklist covers UCS servers and their CIMC controllers, UCS Manager and fabric interconnects, and Cisco Intersight. It applies to standalone C-Series servers, UCS Manager domains and Intersight Managed Mode alike; skip the items for the tools you do not run.

::: sources
**Sources:** [Cisco Compute Security Hardening Guide for Standalone Systems](https://www.cisco.com/c/en/us/products/collateral/servers-unified-computing/compute-security-hardening-guide-standalone-wp.html) (V2.0) · [Cisco Compute Intersight Hardening Guide](https://www.cisco.com/c/en/us/products/collateral/cloud-systems-management/intersight/compute-intersight-hardening-guide-wp.html) (V2.2) · [Cisco Compute UCS Manager Hardening Guide](https://www.cisco.com/c/en/us/products/collateral/servers-unified-computing/compute-ucs-manager-hardening-guide.html) (V2.1) · [IPMI Security Vulnerabilities](https://sec.cloudapps.cisco.com/security/center/resources/ipmi_vulnerabilities.html)
:::

### Patch and lifecycle

::: checklist
- **Update CIMC, BIOS and firmware through Intersight.** Patch CIMC to the fixed release in the latest Cisco hardening advisory ([Current threats](current-threats-cisco.html#hybrid-cloud)). Critical CIMC flaws have let unauthenticated attackers gain admin access, so patch CIMC first.
- **Upgrade UCS Manager and fabric interconnects.** NX-OS hardening advisories can also cover UCS fabric interconnects; upgrade to the fixed UCS Manager or Intersight Managed Mode release in the latest advisory.
- **Replace servers and fabric interconnects past end of support.** Hardware past end of support gets no new firmware fixes.
- **Enable UEFI Secure Boot on every server.** It stops unsigned boot loaders and operating systems from loading.
- **Back up UCS Manager and Intersight policies.** Keep copies off the system so you can rebuild a domain or server profile.
:::

### Lock down management

::: checklist
- **Change every CIMC default password.** Do this at first setup, before CIMC is reachable from a shared network.
- **Put CIMC and UCS Manager on an isolated management network.** Never expose CIMC to user or internet networks.
- **Disable IPMI over LAN and Serial over LAN where unused.** If you must keep IPMI over LAN, disable cipher suite 0, as Cisco recommends.
- **Disable vKVM, tunneled vKVM and virtual media where unused.** Each gives console-level control of the server.
- **Disable HTTP, SNMPv1 and v2c, and other unused services.** Every service you turn off is one less way in.
- **Replace self-signed CIMC and UCS Manager certificates.** Use CA-signed certificates so admins can verify the endpoint.
:::

### Control admin access

::: checklist
- **Sign Intersight admins in with SSO and MFA (Cisco Duo).** Use SAML SSO with MFA; Duo can also be added through the Duo Authentication Proxy.
- **Authenticate UCS Manager and CIMC admins centrally.** Use LDAP, RADIUS or TACACS+. UCS Manager supports Duo MFA through the Duo Authentication Proxy.
- **Give each team a narrow Intersight role.** Use Intersight role-based access control to scope admins to the servers they run.
- **Lock standalone servers claimed in Intersight to Intersight-only configuration.** On standalone C-Series servers claimed in Intersight, enable the Device Connector option `Configuration from Intersight only`. It needs Access Mode set to `Allow Control`, does not apply to UCS Manager-managed servers, and is not needed for servers already in Intersight Managed Mode. Turning it on ends existing sessions and makes local admins effectively read-only.
- **Keep one break-glass local admin in a vault.** Where `Configuration from Intersight only` is on, this account is for recovery and viewing, not configuration.
:::

### Monitor and detect

::: checklist
- **Send CIMC, UCS Manager and Intersight logs to your SIEM (Splunk).** Use CIMC's secure remote syslog option. The Intersight syslog policy forwards only the system event log (SEL), so collect the rest separately.
- **Alert on admin logins and policy changes.** Use the Intersight audit logs alongside CIMC and UCS Manager logs.
- **Track advisories and drift in Intersight.** Review the Cisco advisories that affect your servers, and fix servers whose settings have drifted from their policies.
- **Alert on KVM and virtual media use.** Forward CIMC logs and alert whenever a console or virtual media session starts.
- **Review accounts and roles every quarter.** Remove leavers and local accounts that are no longer needed.
:::
