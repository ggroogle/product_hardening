---
title: Cisco networking
short: Cisco networking
order: 10
eyebrow: Networking · Cisco
description: Hardening checklists for standalone Catalyst switches, Catalyst Center, Catalyst switches in Meraki Dashboard and Meraki organisations.
---

Your switches and network management platforms carry every other system in your organisation. An attacker who controls a switch, or the platform that configures it, can read traffic, move between segments and change configuration across the estate. The controls on this page close the most common routes in: weak admin sign-in, exposed management services, unpatched software and unmonitored changes.

Review each environment by how it is managed, because the controls change with the management model. The same Catalyst switch needs a different approach when it runs standalone, under Catalyst Center, or in Meraki Dashboard. Start with the [at-a-glance](#at-a-glance) table, then work through the checklist for each environment you run. Standalone Catalyst 9800 wireless controllers don't have a checklist on this page.

The checklists name the Cisco product that delivers each control, but the control is what matters. If you already use another tool for MFA or logging, apply the same control with that tool.

## At a glance {#at-a-glance}

| Environment | Start with |
|---|---|
| [Standalone Catalyst switches](#catalyst-standalone) | Authenticate admins with TACACS+ (Cisco ISE) and MFA (Cisco Duo); remove shared local logins.<br>Disable the HTTP and HTTPS web UI, Telnet and Smart Install.<br>Enforce SNMPv3 and management ACLs.<br>Run the recommended IOS or IOS XE release; on Smart Switches, apply Live Protect shields until patched.<br>Back up every switch configuration automatically. |
| [Catalyst Center](#catalyst-center) | Authenticate admins through Cisco ISE with role-based access and MFA (Cisco Duo).<br>Keep the appliance on a current supported release.<br>Enforce golden images and compliance checks.<br>Rotate the device credentials it uses.<br>Encrypt backups with a passphrase and store them off the appliance. |
| [Catalyst switches in Meraki Dashboard](#catalyst-meraki) | Put Dashboard admins on SAML SSO with MFA (Cisco Duo).<br>Harden device-configured switches one by one; Dashboard management alone does not secure them.<br>Schedule IOS XE upgrades in Dashboard, or patch on the CLI.<br>Move any switch still on legacy Cloud Monitoring to device or cloud configuration.<br>For Smart Switches in Cloud Config, opt in to early access and deploy Live Protect shields. |
| [Meraki organisations](#meraki) | Enforce SAML SSO with MFA; restrict local admins and API access to login IP ranges.<br>Limit full organisation admins.<br>Issue API keys from service accounts, vault them and rotate them.<br>Disable local status pages or lock them with a strong password.<br>Schedule firmware upgrades on every network. |

## Security add-ons {#add-ons}

Deploy these on every network, however it is managed. Duo, ISE and Splunk also protect your data centre, security and collaboration environments, so one deployment covers all four areas.

| Add-on | What it does here |
|---|---|
| [Cisco Duo](add-ons-cisco.html#duo) | Enforces MFA on Catalyst Center and Meraki Dashboard admin logins, and on switch logins through ISE. |
| [Cisco ISE](add-ons-cisco.html#ise) | Gives standalone switches one TACACS+ login and command log. Enforces 802.1X on Catalyst and Meraki access ports. |
| [Cisco Secure Network Analytics](add-ons-cisco.html#secure-network-analytics) | Uses flow records from Catalyst switches and Meraki MX to detect scanning, data theft and unusual traffic. |
| [Cisco Live Protect](add-ons-cisco.html#live-protect) | Shields Cisco Smart Switches (C9350, C9550, C9610) and Catalyst 9800 controllers on IOS XE 26.2.1 or later from new vulnerabilities without a reboot. Retire each shield once you have patched. |
| [Splunk](add-ons-cisco.html#splunk) | Centralises switch, Catalyst Center and Meraki Dashboard logs, and alerts on admin changes. |

::: note
**Live Protect is advancing quickly.** Check with Cisco for the latest supported devices and releases.
:::

For platform backups, use the native Cisco backup first. [Backup Assure](add-ons-cisco.html#backup-assure) (third-party, from Backup Assure Pty Ltd) is a validated backup tool that backs up Catalyst Center and ISE and validates each backup. It does not back up switch configurations.

These tools end up controlling admin access to your whole network, so harden them too. See [Secure the security tools](add-ons-cisco.html#secure-the-tools).

## Standalone Catalyst switches {#catalyst-standalone}

This checklist covers Catalyst switches that you configure directly on the CLI, without Catalyst Center or Meraki Dashboard. Apply it as well to device-configured switches in Meraki Dashboard, which keep their local CLI configuration.

::: sources
**Sources:** [Cisco IOS XE Software Hardening Guide](https://sec.cloudapps.cisco.com/security/center/resources/IOS_XE_hardening) · [Cisco IOS XE Software Security Hardening Release: August 2026](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-iosxe-V8NMuMZJ) · [Cisco IOS XE Integrity Assurance](https://www.cisco.com/c/en/us/about/security-center/ios-xe-integrity-assurance.html)
:::

::: warning
**Catalyst 3650 and 3850 switches can no longer be secured.** The 3650 reached its last date of support on 31 October 2026 and the 3850 copper and PoE models on 31 October 2025. Cisco's August 2026 IOS XE hardening advisory says it will not release a hardened version of 16.12 for the 3650 or 3850, so the 3850 fibre models, supported until 30 April 2027, get no fix either.
:::

### Patch and lifecycle

::: checklist
- **Run the recommended IOS or IOS XE release on every switch.** The 2960-X runs classic IOS (15.x), so IOS XE release guidance and advisories don't apply to it. Check it against IOS guidance instead.
- **Upgrade every IOS XE switch to the fixed release in the latest Cisco hardening advisory.** See [Current threats](current-threats-cisco.html#networking) for the fixed releases. The August 2026 hardening release is rated Critical and has no workarounds.
- **Replace Catalyst 3650 and 3850 switches now.** They are past end of support or have no hardened release. Plan to replace the 2960-X before its support ends on 31 October 2027.
- **Verify image signatures and boot Catalyst 9000 switches in install mode.** Check images with `show software authenticity`. Install mode is Cisco's recommendation, bundle mode is discontinued after IOS XE 27.01, and Dashboard upgrades require install mode.
- **Run Cisco's IOS XE integrity and compromise checks.** Signature checks alone don't detect implants. Follow the [Cisco IOS XE Integrity Assurance](https://www.cisco.com/c/en/us/about/security-center/ios-xe-integrity-assurance.html) steps on every IOS XE switch.
- **On Smart Switches, apply shields until patched (Cisco Live Protect).** Shields run on C9350, C9550 and C9610 Smart Switches with IOS XE 26.2.1 or later and Network Essentials. Other Catalyst 9000 models are not supported yet. On standalone switches you download each shield from software.cisco.com and load it on the CLI, like an SMU. Retire each shield once the fix is in.
- **Back up every switch configuration automatically.** Use the `archive` feature with a `path` and `write-memory`, the Catalyst Center configuration archive, or your existing network configuration management tool.
:::

::: note
**Live Protect is advancing quickly.** Check with Cisco for the latest supported devices and releases.
:::

### Lock down management

::: checklist
- **Authenticate admins with TACACS+ (Cisco ISE) and MFA (Cisco Duo).** ISE gives every switch one login source and one command log. Remove shared local logins.
- **Keep one local fallback account with a type 9 secret.** Type 9 uses scrypt. Use this account only when TACACS+ is unreachable.
- **Allow SSH version 2 only, and only from the management subnet.** Restrict management access with an ACL so user networks can't reach the switch's management plane.
- **Disable the HTTP and HTTPS web UI, Telnet and Smart Install.** Use `no ip http server`, `no ip http secure-server` and `no vstack`. The web UI was the attack vector for the 2023 IOS XE web UI exploits. Where ISE needs HTTP redirects, set `ip http active-session-modules none` and `ip http secure-active-session-modules none`, and restrict access with an access-class ACL.
- **Use SNMPv3 with an ACL and remove default communities.** SNMPv1 and v2c send community strings in clear text.
:::

### Harden the switch

::: checklist
- **Confirm the default control plane policing (CoPP) policy is attached.** Catalyst 9000 switches attach `system-cpp-policy` by default. Check that nobody has removed it.
- **Enforce 802.1X or MAB on every access port (Cisco ISE).** Only authorised users and devices should get network access.
- **Turn on DHCP snooping and Dynamic ARP Inspection.** These stop rogue DHCP servers and ARP spoofing on user VLANs.
- **Enable BPDU guard and port security on access ports.** BPDU guard shuts a port that receives spanning tree frames from an unauthorised switch.
- **Shut unused ports and park them in a blackhole VLAN.** An unused port should give nothing to someone who plugs into it.
:::

### Monitor and detect

::: checklist
- **Sync time with authenticated NTP.** Accurate timestamps are essential to correlate logs during an investigation.
- **Send syslog and command accounting to a central log platform (Splunk).** Keep logs off the switch so an attacker can't erase them.
- **Alert on config changes, reloads and new admins.** Each one can be the first sign of a compromise.
- **Export flow records to network traffic analytics (Cisco Secure Network Analytics).** Catalyst switches export NetFlow or IPFIX for detecting scanning, data theft and unusual traffic.
- **Review local accounts and port configurations each quarter.** Remove accounts nobody uses and fix ports that have drifted from your standard.
:::

## Catalyst Center {#catalyst-center}

This checklist covers the Catalyst Center appliance and the access it holds to your network. Catalyst Center keeps credentials for every device it manages, so treat it as one of your most sensitive systems.

::: sources
**Sources:** [Cisco Catalyst Center Security Best Practices Guide](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/dna-center/hardening_guide/b_cisco_catalyst_center_security_best_practices_guide.html) · [Cisco Catalyst Center Administrator Guide (3.3.x)](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/admin-guide/cisco-catalyst-center-admin-guide-3-3-x.html)
:::

### Patch and lifecycle

::: checklist
- **Keep Catalyst Center on a current supported release.** The appliance itself needs patching, not just the devices it manages.
- **Find and fix exposed devices with Security Advisories.** Catalyst Center matches Cisco security advisories against your inventory.
- **Push golden images to every switch (SWIM).** Mark a golden image per platform and use Software Image Management to bring every device to it.
- **On Catalyst Center 3.3.1 or later, deploy shields to supported devices (Cisco Live Protect).** Supported devices are Smart Switches and Catalyst 9800 controllers on IOS XE 26.2.1 or later. Catalyst Center 3.3.1 is a controlled availability release.
- **Upgrade legacy devices.** Older devices force Catalyst Center to keep weak ciphers enabled for management.
- **Encrypt backups and store them off the appliance.** Set a backup encryption passphrase in Catalyst Center and send backups to a secured remote server, or a validated backup tool such as [Backup Assure](add-ons-cisco.html#backup-assure) (third-party).
- **Enable Catalyst Center disaster recovery.** Cisco's own security guide recommends it, so you can keep managing the network if the primary cluster fails.
:::

::: note
**Live Protect is advancing quickly.** Check with Cisco for the latest supported devices and releases.
:::

### Lock down the appliance

::: checklist
- **Keep Catalyst Center on a private network behind a firewall.** Never expose it to the internet.
- **Separate the management and enterprise interfaces.** Admin access and device traffic shouldn't share an interface.
- **Replace the self-signed certificate with one from your internal CA.** This lets browsers and integrations verify they are talking to the real appliance.
- **Restrict outbound access through an HTTPS proxy.** Allow only the cloud destinations Catalyst Center needs.
- **Disable SFTP compatibility mode where possible.** Cisco's guide says "If possible, disable SFTP Compatibility Mode", which otherwise keeps older, weaker algorithms available.
:::

### Control admin access

::: checklist
- **Authenticate admins through Cisco ISE with MFA (Cisco Duo).** Use external authentication over TACACS+ or RADIUS and map ISE groups to Catalyst Center roles.
- **Limit SUPER-ADMIN-ROLE to a named few.** Give everyone else a narrower role that matches their job.
- **Keep one local break-glass admin in a vault.** Use it only when ISE is unreachable, and alert when it is used.
- **Rotate the device CLI and SNMP credentials Catalyst Center uses.** These credentials open every managed device.
- **Scope API and integration accounts to the minimum roles they need.** A compromised integration should not have full admin rights.
:::

### Monitor and detect

::: checklist
- **Send audit logs and syslog to a central log platform (Splunk).** Keep a record of every admin action off the appliance.
- **Alert on admin changes and template pushes.** A template push can change configuration on many devices at once.
- **Review Security Advisories in Catalyst Center weekly.** New advisories appear between your patch cycles.
- **Report switches that fail compliance or image checks.** Drift from the golden image or configuration standard needs a fix or an explanation.
- **Review roles, users and API access each quarter.** Remove anyone who no longer needs access.
:::

## Catalyst switches in Meraki Dashboard {#catalyst-meraki}

This checklist covers Catalyst 9000 switches managed in Meraki Dashboard. Dashboard supports two modes. In cloud configuration (Cloud Config) mode, Dashboard holds the switch configuration. In device configuration mode, the switch keeps its local CLI configuration, so you must still harden it locally.

::: sources
**Sources:** [Meraki Organization Settings](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Menu/Organization_Settings) · [Cisco Live Protect Configuration Guide (Meraki)](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide) · [cisco-sa-iosxe_infodis-6J847uEB](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-iosxe_infodis-6J847uEB) · [Schedule IOS XE Upgrades for Device Config Mode Switches](https://documentation.meraki.com/Switching/Cloud_Management_with_IOS_XE/Operate_and_Maintain/Schedule_and_Monitor_IOS_XE_Firmware_Upgrades_for_Device_Config_Mode_Switches) · [Cloud Monitoring for Catalyst end of service](https://documentation.meraki.com/Cloud_Monitoring_for_Catalyst/End-of-Service_for_cloud_monitoring_and_onboarding_application)
:::

::: warning
**Cloud Monitoring for Catalyst ended on 31 March 2026.** Move any switch still on legacy Cloud Monitoring to device or cloud configuration.
:::

### Patch and lifecycle

::: checklist
- **Schedule firmware upgrades for cloud-configured switches in Dashboard.** Set an upgrade window for every network so switches don't fall behind.
- **Schedule IOS XE upgrades in Dashboard for device-configured switches, or patch on the CLI.** The switch must be in install mode. Dashboard upgrades up to 50 switches at a time, with no ISSU, xFSU or automatic rollback.
- **Move any switch still on legacy Cloud Monitoring to device or cloud configuration.** Cloud Monitoring for Catalyst ended on 31 March 2026.
- **Check Security Advisories for affected switches.** Security Advisories is an early access feature; opt in under Organization > Early Access.
- **For Smart Switches in Cloud Config, opt in to early access and deploy shields (Cisco Live Protect).** Deploy from Security > Security Advisories > Live Protect Shields to C9350 and C9550 switches on IOS XE 26.2.1 or later. It is a beta, included in Essentials, and not available for device-configured switches.
- **Patch the Meraki tunnel information disclosure on Dashboard-connected devices.** It affects Catalyst 9200, 9300, MS390 and CW9800H1 connected to Dashboard, and has no workarounds. An attacker on the network path can read configuration sent over the insecure tunnel. Check with `show meraki connect brief` and see [Current threats](current-threats-cisco.html#networking) for the fixed releases.
:::

::: note
**Live Protect is advancing quickly.** Check with Cisco for the latest supported devices and releases.
:::

### Secure Dashboard access

::: checklist
- **Sign admins in with SAML SSO and MFA (Cisco Duo).** Your identity provider then controls who can reach Dashboard.
- **Keep at least two full organisation admins on a domain you control.** You keep control of the organisation if one account is lost or someone leaves.
- **Enforce 2FA and login IP ranges on local accounts.** These Dashboard security settings apply to local admins, not SAML admins.
- **Scope admins to the networks they run.** Use network-level access instead of organisation-wide rights where you can.
- **Keep one local emergency admin in a vault.** Use it only if SAML sign-in fails.
:::

### Harden the switches

::: checklist
- **Move device-configured switches to Cloud Config where the feature set fits.** Cloud Config is required for Live Protect in Dashboard. Conversion removes the local CLI configuration, and reverting needs Meraki Support.
- **Apply the standalone checklist to device-configured switches.** They keep local CLI configuration, so follow the [standalone Catalyst checklist](#catalyst-standalone).
- **Enforce 802.1X access policies (Cisco ISE).** Only authorised users and devices should get network access.
- **Block rogue DHCP servers and enable DAI; set STP guard to BPDU guard on access ports.** DHCP Guard and Dynamic ARP Inspection are network-wide settings on the "DHCP servers & ARP" page; DAI needs trusted uplinks. STP guard is set per port.
- **Shut unused ports and isolate guest and IoT ports.** Keep untrusted devices off your corporate VLANs.
:::

### Monitor and detect

::: checklist
- **Review the Dashboard change log for unexpected changes.** Every admin change is recorded there.
- **Send switch event logs and syslog to a central log platform (Splunk).** Keep logs outside Dashboard for correlation and retention.
- **Alert on config changes and switches going offline.** Both can be the first sign of a problem or an attack.
- **Review API keys and integrations every quarter.** Revoke keys and integrations that are no longer used.
- **Review admins and their scope every quarter.** Remove admins who have left or changed roles.
:::

## Meraki organisations {#meraki}

This checklist covers your Meraki Dashboard organisation as a whole: admin sign-in, the Dashboard API, and the MX, MR and MS devices in your networks. Apply it to every organisation you run.

::: sources
**Sources:** [Meraki Organization Settings](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Menu/Organization_Settings) · [Managing Dashboard Administrators and Permissions](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Managing_Dashboard_Access/Managing_Dashboard_Administrators_and_Permissions) · [Cisco Meraki Large Scale Design Best Practice](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/Cisco_Meraki_Large_Scale_Design_Best_Practice)
:::

### Secure Dashboard access

::: checklist
- **Sign admins in with SAML SSO and MFA (Cisco Duo).** Your identity provider then controls who can reach Dashboard.
- **Force 2FA, account lockout and idle timeout for local admins.** Except for idle timeout, these settings don't apply to SAML admins, so enforce MFA in your identity provider too.
- **Limit local admin logins to your organisation's IP ranges.** Login IP ranges don't apply to SAML admins.
- **Keep at least two full organisation admins on a domain you control.** You keep control of the organisation if one account is lost or someone leaves.
- **Give partners scoped access and remove it when the work ends.** Grant only the networks and rights they need.
:::

### Protect the API

::: checklist
- **Where the Dashboard API is not used, issue no keys and revoke any that exist.** The API is enabled by default on every organisation and there is no documented way to turn it off.
- **Issue API keys from service accounts, not personal accounts.** A key tied to a person stops working, or stays live, when they leave.
- **Limit Dashboard API access to known IP ranges.** Set "Limit Dashboard API access to these IP ranges" in the organisation settings. It applies to the whole organisation, and OAuth integrations bypass it.
- **Store API keys in a vault and rotate them on a schedule.** Keys never expire and each admin can hold at most two, so rotation is a manual task.
- **Review OAuth integrations and webhooks every quarter.** Grant each integration the minimum OAuth scopes it needs.
:::

### Harden the network

::: checklist
- **Schedule firmware upgrades on every network.** Set upgrade windows so every device stays on a current release.
- **Turn on intrusion prevention and malware protection on every MX.** Threat Protection needs the Advanced Security or Secure SD-WAN Plus licence.
- **Use WPA3-Enterprise (802.1X with Cisco ISE) on corporate SSIDs.** A shared passphrase is not enough for corporate access.
- **Enforce 802.1X access policies on MS switch ports (Cisco ISE).** Only authorised users and devices should get network access.
- **Disable local status pages or lock them with a strong password.** Set this under Network-wide > General. Networks created after 1 August 2025 require a password.
:::

### Monitor and detect

::: checklist
- **Review the Dashboard change log for unexpected changes.** Every admin change is recorded there.
- **Send event logs and syslog to a central log platform (Splunk).** Keep logs outside Dashboard for correlation and retention.
- **Alert on new admins and changes to SAML or login settings.** An attacker who gains access often adds an admin or weakens sign-in first.
- **Alert on rogue access points and offline devices.** Either can signal an attack on your wireless or physical network.
- **Review admins, roles and scope every quarter.** Remove admins who have left or no longer need their access.
:::
