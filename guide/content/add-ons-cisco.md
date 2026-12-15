---
title: Cisco security add-ons
short: Cisco security add-ons
order: 6
description: What each Cisco security product adds to the hardening checklists, where it applies, and how to secure the tools themselves.
---

The checklists in this guide are written control-first: "require MFA for every admin login", then the product that delivers it in brackets. This page explains those products in one place. Most of them protect more than one architecture: a single Duo, ISE or Splunk deployment covers your network, data centre, security appliances and collaboration services together.

| Add-on | What it does | Applies to |
|---|---|---|
| [Cisco Duo](#duo) | Multi-factor authentication for admins and users | All four architectures |
| [Cisco ISE](#ise) | Central device admin login with command logging (TACACS+), network access control (802.1X), posture | All four architectures |
| [Splunk](#splunk) | Central logging, correlation and alerting | All four architectures |
| [Cisco Live Protect](#live-protect) | Temporary shields against new vulnerabilities, without a reboot, until you can patch | Catalyst Smart Switches, Catalyst 9800 controllers, Cloud Config Secure Routers and supported Nexus switches |
| [Backup Assure (third-party)](#backup-assure) | Validated backups of Cisco management platforms | Network, data centre, security, collaboration |
| [Cisco Secure Network Analytics](#secure-network-analytics) | Detects scanning, data theft and unusual traffic from flow records | Network |
| [Cisco Secure Workload](#secure-workload) | Workload microsegmentation | Data centre |
| [Cisco Hypershield](#hypershield) | Segmentation enforced in Nexus Smart Switches | Data centre |
| [Cisco Secure Access](#secure-access) | Zero trust access that replaces internet-facing VPN | Security |
| [Cisco Secure Email Threat Defense](#email-threat-defense) | Cloud email protection for Microsoft 365 and other mail platforms | Security |
| [Cisco XDR](#xdr) | Correlates alerts across firewall, email, endpoint and network | Security |
| [Webex Pro Pack for Control Hub](#pro-pack) | Advanced Webex security and data controls | Collaboration |
| [Webex Extended Security Pack](#extended-security-pack) | Malware scanning and data loss prevention for Webex | Collaboration |

## Cisco Duo {#duo}

Duo adds multi-factor authentication to admin logins across the guide:
- **Catalyst Center, Meraki Dashboard, Nexus Dashboard, APIC, Intersight and UCS Manager:** directly or through your identity provider.
- **VPN connections, firewall and gateway admin logins.**
- **Webex users, and Unified CM and Control Hub admins.**
- **Switch and router logins:** through Cisco ISE. ISE 3.3 Patch 1 and later integrates Duo natively for TACACS+ device administration (push and phone call); earlier releases use the Duo Authentication Proxy.

**Learn more:** [Duo for Cisco ISE](https://duo.com/docs/ciscoise-api) · [ISE 3.3 native multi-factor authentication](https://www.cisco.com/c/en/us/support/docs/security/identity-services-engine-33/221232-configure-ise-3-3-native-multi-factor-au.html)

## Cisco ISE {#ise}

Identity Services Engine is used in three ways throughout the checklists:

- **Device administration (TACACS+):** one central login for standalone Catalyst and Nexus switches, APIC and ASA firewalls, with per-command authorisation and a log of every command an admin runs. Secure Firewall Management Center and Threat Defense authenticate admins against ISE over RADIUS (or LDAP) instead.
- **Network access control:** 802.1X or MAB on Catalyst and Meraki access ports, profiling of phones and video devices onto their own segments, and WPA3-Enterprise on wireless.
- **Posture:** checks that VPN users' devices meet policy before granting access.

## Splunk {#splunk}

Splunk (a Cisco company) collects logs from switches, Catalyst Center, Meraki, Nexus Dashboard, Intersight, firewalls, VPN headends, email and web appliances, Unified CM and Webex. Each checklist ends with the alerts worth building: new admins, configuration changes, unexpected reloads, failed-login bursts and unusual overseas calling.

Add-ons on Splunkbase from Cisco and Splunk cover most of these sources, including the [Cisco Enterprise Networking Add-on for Splunk](https://splunkbase.splunk.com/app/7538) and the [Webex Add-on for Splunk](https://splunkbase.splunk.com/app/8365).

## Cisco Live Protect {#live-protect}

Live Protect applies a temporary **shield** that blocks exploitation of a specific vulnerability on a running device, without a reboot. Shields run in Monitor or Enforce mode. You retire a shield once the device runs a fixed release (Nexus Dashboard removes it for you). A shield is a stop-gap that buys time to patch; it doesn't replace patching. On supported devices, shield first, then patch in the planned window. Shield hits are logged, so treat them as attack signals.

Documented support, as at December 2026:

| Platform | Requirements | Deploy from |
|---|---|---|
| Catalyst C9350, C9550 and C9610 Smart Switches | IOS XE 26.2.1 or later; no separate licence (included from the Essentials tier) | Catalyst Center 3.3.1 or later (controlled availability); Meraki Dashboard: C9350 and C9550 in cloud configuration only (beta, early access, included in Essentials); switch CLI (shield from software.cisco.com, loaded like an SMU) presented by Cisco but not yet documented |
| Catalyst 9800 wireless controllers | IOS XE 26.2.1 or later | Catalyst Center 3.3.1 or later |
| Cisco 8000 Series Secure Routers: C8200, C8300, C8400, C8500 with 16 GB memory | IOS XE 26.2.2 or later, cloud configuration, Essentials in the Cisco Secure Router subscription | Meraki Dashboard (beta, early access) |
| Nexus N9300 and N9200 (≥24 GB RAM), N9300 Smart Switches, N9400 | NX-OS 10.6(1)F or later (Monitor only; Enforce from 10.6(2)F), Essentials licence or higher from 10.6(2)F | Switch CLI or API (`nxsecure`); Nexus Dashboard 4.3.1 (NX-OS fabrics in managed mode) |

Not supported: other Catalyst 9000 models (9200, 9300, 9400, 9500, 9600), older switches, Nexus 9500 and 9800. No documented support for routers managed outside Meraki cloud configuration (including CUBE and Local Gateway), Secure Firewall, ASA, or UCS. Cisco also documents Live Protect for Cisco 8000 Series Routers (IOS XR) and shields for Catalyst SD-WAN Manager itself; neither is covered by these checklists.

::: note
**Live Protect is advancing quickly.** Check with Cisco for the latest supported devices and releases, including support for ACI-mode fabrics.
:::

**Learn more:** [Cisco Trust Center: Live Protect](https://www.cisco.com/site/us/en/about/trust-center/live-protect.html) · [Live Protect for NX-OS](https://www.cisco.com/c/en/us/products/collateral/ios-nx-os-software/nx-os-software/solution-overview-nx-os-live-protect.html) · [NX-OS 10.6(x): Secure NX-OS with Live Protect](https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus9000/106x/configuration/security/cisco-nexus-9000-series-nx-os-security-configuration-guide-release-106x/m-secure-nx-os-with-live-protect.html) · [Nexus Dashboard 4.3.1: Device security advisories](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/device-security-advisories.html) · [Live Protect in Meraki Dashboard](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide) · [Catalyst Center 3.3.x: Security advisories](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_01011.html) · [Catalyst Center 3.3.x release notes](https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/release-notes/cisco-catalyst-center-release-notes-3-3-x.html) · [C9350 Smart Switches IOS XE 26.2.x release notes](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/release-notes/c9350-series-smart-switches-release-notes-262x.html) · [C9610 Smart Switches IOS XE 26.2.x release notes](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/release-notes/c9610-series-smart-switches-release-notes-262x.html) · [Catalyst 9800 IOS XE 26.2.x release notes](https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/26-2/release-notes/rn-26-2-x-9800.html) · [Cisco Live 2026 BRKENS-2615: Live Protect on IOS-XE](https://www.ciscolive.com/c/dam/r/ciscolive/global-event/docs/2026/pdf/BRKENS-2615.pdf) · [Live Protect in IOS XR data sheet](https://www.cisco.com/c/en/us/products/collateral/ios-nx-os-software/ios-xr-software/live-protect-ds.html) · [SD-WAN Live Protect Shield Release Notes](https://www.cisco.com/c/en/us/td/docs/routers/sdwan/live-protect-rn/cisco-sd-wan-live-protect-shield-release-notes.html)

## Backup Assure (third-party) {#backup-assure}

::: note
**Backup Assure is not a Cisco product.** It is made by Backup Assure Pty Ltd, an Australian company, and is sold through partners, including Data#3. It is included here because it backs up several Cisco platforms covered by this guide.
:::

Backup Assure is a virtual backup appliance. Its vendor says it backs up these Cisco platforms:
- Catalyst Center
- Cisco ISE
- Cisco ACI (APIC)
- Nexus Dashboard
- Secure Firewall Management Center
- Unified CM
- Unity Connection
- Unified Contact Center Express (UCCX)

It also validates each backup with application-aware checks, so you know a restore will work. Every checklist gives the native Cisco backup method first; Backup Assure is an option for organisations that want those backups collected and validated in one place.

**Learn more:** [backupassure.io](https://backupassure.io/)

## Cisco Secure Network Analytics {#secure-network-analytics}

Secure Network Analytics (formerly Stealthwatch) analyses flow records to detect scanning, data exfiltration and unusual traffic. It can take NetFlow from Meraki MX appliances, and NetFlow, IPFIX and Encrypted Traffic Analytics records from Catalyst switches. In Meraki Dashboard, only the MS390 and Catalyst switches export flows, and only the MS390 and Catalyst 9300 export Encrypted Traffic Analytics.

**Learn more:** [Secure Network Analytics](https://www.cisco.com/c/en/us/support/security/stealthwatch/series.html)

## Cisco Secure Workload {#secure-workload}

Secure Workload microsegments application workloads, so one compromised server can't reach the rest.

**Learn more:** [Secure Workload](https://www.cisco.com/site/us/en/products/security/secure-workload/index.html)

## Cisco Hypershield {#hypershield}

Hypershield enforces stateful L3/L4 segmentation in the DPU of Nexus N9300 Smart Switches, managed from Cisco Cloud Control. It limits lateral movement between workloads at the switch. It needs Smart Switch models.

**Learn more:** [Hypershield](https://www.cisco.com/site/us/en/products/security/hypershield/index.html) · [Release notes](https://www.cisco.com/c/en/us/td/docs/security/hypershield/release-notes/Cisco-Hypershield-Release-notes.html)

## Cisco Secure Access {#secure-access}

Secure Access is Cisco's cloud security service edge. Zero trust network access (ZTNA) gives users access to specific applications instead of the whole network. VPN-as-a-Service covers applications ZTNA can't. Moving remote access to Secure Access takes the VPN off your internet-facing firewall, which is the most-attacked Cisco service of recent years.

**Learn more:** [Secure Access](https://www.cisco.com/site/us/en/products/security/secure-access/index.html)

## Cisco Secure Email Threat Defense {#email-threat-defense}

Secure Email Threat Defense protects cloud mailboxes. Its Essentials tier uses journaling and Microsoft APIs to detect threats in inbound and internal Microsoft 365 mail (outbound for visibility only) and remediate them, alongside or instead of an email gateway. Its Advantage tier sits in the mail flow, inspects mail before delivery, and supports any mail server, including Microsoft 365, Google Workspace and on-premises Exchange.

**Learn more:** [Secure Email Threat Defense data sheet](https://www.cisco.com/c/en/us/products/collateral/security/cloud-email-security/secure-email-threat-defense-ds.html)

## Cisco XDR {#xdr}

XDR correlates alerts from firewalls, email, endpoints, network, identity and DNS into one incident, so related activity is investigated together.

**Learn more:** [Cisco XDR](https://www.cisco.com/c/en/us/products/collateral/security/xdr/xdr-ds.html)

## Webex Pro Pack for Control Hub {#pro-pack}

Pro Pack adds collaboration restrictions (custom security settings), Hybrid Data Security and Bring Your Own Main Key for Webex.

**Learn more:** [Pro Pack for Control Hub](https://help.webex.com/en-us/article/np3c1rm/Pro-Pack-For-Control-Hub)

## Webex Extended Security Pack {#extended-security-pack}

Extended Security Pack scans files shared in the Webex App for malware (Cisco Talos) and adds Cisco Cloudlock data loss prevention for Webex content.

**Learn more:** [Anti-malware scanning in Webex App](https://help.webex.com/en-us/article/yr6g4bb)

## Secure the security tools {#secure-the-tools}

Once you route admin sign-in through ISE and Duo, logs through Splunk and backups through a central tool, those systems hold the keys to everything else. Harden them at least as carefully as the devices they protect.

::: checklist
- **Require MFA for every admin of ISE, Duo, Splunk and your backup platform.** An attacker who controls these can grant themselves access anywhere.
- **Keep their admin interfaces on the management network only.** Never expose them to user networks or the internet.
- **Patch them as quickly as the devices they manage.** Subscribe their owners to Cisco security advisories.
- **Keep one break-glass account for each, with credentials in a vault.** Test it, so an ISE or identity provider outage doesn't lock you out of your network.
- **Back up their configuration and test a restore.** A lost ISE policy set or Duo configuration can stop every admin login.
- **Alert on changes to admin accounts, policies and integrations.** Review them every quarter.
:::
