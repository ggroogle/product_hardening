# Cross-cutting product findings

Scope: the products in the "security add-on" tables (slides 2, 5, 13, 20, 28) and where they are recommended elsewhere. Checked against live sources on 2026-12-12.

## Findings

### [slides 4, 5, 7, 8, 12, 16, 19, 20, 22, 27, 28, 30] Backup Assure is a third-party product, not Cisco's
**Severity:** gap
**Deck says:** Backup Assure appears in every add-on table next to Duo, ISE, Splunk and Live Protect, with nothing to say it isn't Cisco's.
**Finding:** Backup Assure exists but isn't Cisco's. It is a virtual backup appliance from Backup Assure Pty Ltd of Melbourne (backupassure.io), sold only through partners. The vendor lists **Data#3** as a distribution partner, along with Aquion, IPTel, Truis, Outcomex and Ubiquity. A public Cisco hardening guide from a reseller of the product will read as Cisco guidance unless it says the product is third-party, and a reader could fairly see a conflict of interest.
**Suggested fix:** Label it on first use, e.g. "Backup Assure (third-party backup appliance from Backup Assure Pty Ltd, sold by Data#3)". Separate it from the Cisco add-ons. Where the deck only needs a backup, also give the native Cisco option (Catalyst Center/ISE/FMC/Nexus Dashboard scheduled backups, CUCM DRS). Have Data#3 marketing or legal approve the disclosure.
**Evidence:** https://backupassure.io/ ; https://backupassure.io/our-product ; https://backupassure.io/about/

### [slides 4, 5, 7] Backup Assure does not list IOS XE switch configuration backup
**Severity:** error
**Deck says:** Slide 5: "Backs up Catalyst Center, ISE and IOS XE switches." Slides 4 and 7: "Back up configs with Backup Assure; diff each change."
**Finding:** The vendor lists Catalyst Center, ISE, ACI (APIC), CUCM, Unity Connection, UCCX, FMC and Nexus Dashboard. IOS XE switches are not on the list. The Pro edition mentions multi-vendor network devices and "Cisco IOS-XE device discovery" but does not claim IOS XE config backup. No config-diff feature is documented.
**Suggested fix:** Get written vendor confirmation. Until then, drop "IOS XE switches" from slide 5. On slides 4 and 7, recommend native options: IOS XE `archive` (path + write-memory), the Catalyst Center config archive, or the customer's existing NCM tool.
**Evidence:** https://backupassure.io/ ; https://backupassure.io/our-product

### [slide 8] "Encrypt and protect backups with Backup Assure": encryption claim not documented
**Severity:** unverifiable
**Finding:** The vendor describes backup validation but never claims encryption at rest or in transit. Catalyst Center encrypts its own backups with a passphrase, so the encryption comes from Catalyst Center.
**Suggested fix:** "Set a backup encryption passphrase in Catalyst Center; send backups to Backup Assure or a secured remote server."
**Evidence:** https://backupassure.io/

### [slides 4, 7] Live Protect runs only on Catalyst Smart Switches with IOS XE 26.2.1+, not most standalone Catalyst switches
**Severity:** gap
**Deck says:** "Run the recommended IOS XE release. Apply Live Protect shields until patched."
**Finding:** On IOS XE switches, Live Protect is supported only on the C9350, C9550 and C9610 Smart Switches, on IOS XE 26.2.1+ with Network Essentials. Catalyst 9200, 9300, 9400, 9500 and 9600 are not supported. 26.2.1 is the first release of its train, so it is not a TAC-recommended release, which conflicts with "Run the recommended IOS XE release" in the same cell. Most standalone Catalyst estates can't use Live Protect at all today. On standalone switches, shields are installed by hand: download from software.cisco.com, then load through the CLI, like an SMU.
**Suggested fix:** "On C9350/C9550/C9610 Smart Switches running IOS XE 26.2.1 or later, apply Live Protect shields until patched." Add a note that other Catalyst 9000 models are not supported yet.
**Evidence:** https://www.ciscolive.com/c/dam/r/ciscolive/global-event/docs/2026/pdf/BRKENS-2615.pdf (slides 16, 20) ; https://blogs.cisco.com/cisco-devnet/vulnerability-management-for-the-ai-era-how-cisco-live-protect-helps-fsi-keep-critical-infrastructure-secure

### [slides 4, 8] Catalyst Center Live Protect needs Catalyst Center 3.3.1+; Cisco does not document the menu path
**Severity:** gap
**Finding:** Live Protect first appears in Catalyst Center 3.3.1, a **controlled availability** release from September 2026; 3.3.2 followed on 27 Oct 2026. Cisco's release notes confirm the monitor, enforce, disable and retire lifecycle but not the UI location. "Security Advisories" as the location comes only from a Cisco Live session and a partner blog. Catalyst Center can only deploy shields to supported devices: Smart Switches and 9800 controllers on 26.2.1+.
**Suggested fix:** "On Catalyst Center 3.3.1 or later, deploy Live Protect shields to supported devices (Smart Switches and 9800 controllers on IOS XE 26.2.1+)." Confirm the menu path before naming it.
**Evidence:** https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/release-notes/cisco-catalyst-center-release-notes-3-3-x.html

### [slides 4, 9] Meraki Dashboard Live Protect is early access and only works on Cloud Config switches, not monitored switches
**Severity:** error
**Deck says:** Slide 4: "Harden monitored switches one by one … Deploy Live Protect shields from Security Advisories." Slide 9: "Deploy Live Protect shields from Security Advisories."
**Finding:** Meraki calls Security Advisories and Live Protect an early access beta; you opt in under Organization > Early Access. It supports only switches and routers in Cloud Config mode: C9350/C9550 on IOS XE 26.2.1, and C8200–C8500 with 16 GB RAM on 26.2.2. Monitored Catalyst switches and MS switches are not supported. The menu path (Security > Security Advisories > Live Protect Shields) and the term "shield" are correct, and it is included in Essentials.
**Suggested fix:** "If you have opted into the Live Protect early access, deploy shields from Security > Security Advisories to Cloud Config C9350/C9550 switches on IOS XE 26.2.1+. Not available for monitored switches." Mark it as beta.
**Evidence:** https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide

### [slides 12, 13, 15, 16] Live Protect on Nexus is limited to specific N9000 models and NX-OS 10.6(x), and needs Essentials
**Severity:** gap
**Finding:** The description is otherwise correct: no reboot, managed from Nexus Dashboard, CLI or API, and auto-retired once the PSIRT bundle is installed. "Nexus 9000 switches" is too broad, though. Support starts with NX-OS 10.6(1)F, and the 10.6(2)F platform list covers only N9300 and N9200 fixed switches with ≥24 GB RAM, N9300 Smart Switches and N9400. N9500 and N9800 are reportedly not supported. It needs an NX-OS **Essentials licence or higher**. It is NX-OS only, not ACI mode, so "across the fabric" holds only for NX-OS fabrics.
**Suggested fix:** "Shields N9300/N9200 (≥24 GB RAM), N9300 Smart and N9400 switches on NX-OS 10.6(x) with an Essentials licence; manage from Nexus Dashboard or CLI. Not for ACI-mode fabrics." On slide 16, write "across NX-OS fabrics".
**Evidence:** https://www.cisco.com/c/en/us/products/collateral/ios-nx-os-software/nx-os-software/solution-overview-nx-os-live-protect.html ; https://blogs.cisco.com/news/shields-up-cisco-live-protect-closes-vulnerability-gap-with-compensating-controls

### [slide 13] Hypershield description is wrong: no host enforcement, no shielding of unpatched workloads
**Severity:** error
**Deck says:** "Enforces policy in smart switches and hosts to shield unpatched workloads until they are fixed."
**Finding:** Hypershield's first GA release, v10.0.0.0 (21 Aug 2026), provides stateful L3/L4 segmentation enforced in the DPU of N9300 Smart Switches (N9324C-SE1U, N9348Y2C6D-SE1U), managed from Cisco Cloud Control. It has no host agents and no exploit shielding for workloads. That came from the 2024 announcement and hasn't shipped. Shielding unpatched systems is what Live Protect does, and only for the switch OS.
**Suggested fix:** "Enforces stateful L3/L4 segmentation in N9300 Smart Switches to limit lateral movement between workloads."
**Evidence:** https://www.cisco.com/c/en/us/td/docs/security/hypershield/release-notes/Cisco-Hypershield-Release-notes.html ; https://www.cisco.com/site/us/en/products/security/hypershield/index.html

### [slide 2] "Cisco Splunk" is not a Cisco product name
**Severity:** wording
**Suggested fix:** Use "Splunk" or "Splunk (a Cisco company)". "Cisco Duo" and "Cisco ISE" are fine.
**Evidence:** https://www.splunk.com/en_us/blog/leadership/cisco-completes-acquisition-of-splunk

### [slide 20] Email Threat Defense: use the full product name
**Severity:** wording
**Finding:** The product is "Cisco Secure Email Threat Defense". The description is accurate (Microsoft Graph API, inbound/outbound/internal M365 mail), but the short name could be confused with Microsoft Defender for Office 365.
**Suggested fix:** "Secure Email Threat Defense".
**Evidence:** https://docs.ces.cisco.com/docs/email-threat-defense

## Verified claims
- "Shield" is Cisco's term. Shields run in Monitor/Enforce modes, apply without a reboot and retire after patching.
- Live Protect on 9800 controllers: new in IOS XE 26.2.1 for Catalyst 9800/CW9800. https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/26-2/release-notes/rn-26-2-x-9800.html
- Live Protect on Smart Switches: C9350/C9550/C9610, IOS XE 26.2.1, Network Essentials.
- Live Protect has no separate licence: Essentials on IOS XE and Meraki, Essentials or higher on NX-OS.
- Live Protect is deployable from Nexus Dashboard.
- Backup Assure backs up Catalyst Center, ISE, APIC, Nexus Dashboard, FMC, CUCM (DRS), Unity Connection and UCCX, and validates backups (vendor claims).
- Secure Network Analytics (formerly Stealthwatch) is still sold: v7.6.1 patches Nov 2026; only the UCS M6 appliances reached end of sale. It ingests Meraki MX NetFlow v9 (generic NetFlow; Cisco documents XDR as its own MX flow path). https://www.cisco.com/c/en/us/support/security/stealthwatch/series.html ; https://documentation.meraki.com/MX/Operate_and_Maintain/Monitoring_and_Reporting/NetFlow_Overview
- Duo with ISE TACACS+: native in ISE 3.3 Patch 1+ (push/phone only); earlier releases use Duo Authentication Proxy over RADIUS. https://www.cisco.com/c/en/us/support/docs/security/identity-services-engine-33/221232-configure-ise-3-3-native-multi-factor-au.html
- Secure Access is Cisco's SSE, with ZTNA replacing VPN and VPNaaS as a fallback. https://www.cisco.com/c/en/us/products/collateral/security/secure-access/secure-access-ds.html
- XDR correlates endpoint, network, firewall, email, identity and DNS telemetry. https://www.cisco.com/c/en/us/products/collateral/security/xdr/xdr-ds.html
- Secure Workload provides workload microsegmentation. https://www.cisco.com/site/us/en/products/security/secure-workload/index.html
- Splunk ingests Catalyst Center, ISE, Meraki, Nexus Dashboard and Intersight data through Splunkbase add-ons. https://splunkbase.splunk.com/app/7538

## Product URLs
| Product | URL |
|---|---|
| Live Protect (NX-OS) | https://www.cisco.com/c/en/us/products/collateral/ios-nx-os-software/nx-os-software/solution-overview-nx-os-live-protect.html |
| Live Protect (Meraki) | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide |
| Live Protect (IOS XE, Cisco Live BRKENS-2615) | https://www.ciscolive.com/c/dam/r/ciscolive/global-event/docs/2026/pdf/BRKENS-2615.pdf |
| Catalyst Center 3.3.x release notes | https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/release-notes/cisco-catalyst-center-release-notes-3-3-x.html |
| Backup Assure (third-party) | https://backupassure.io/ |
| Hypershield | https://www.cisco.com/site/us/en/products/security/hypershield/index.html |
| Hypershield release notes | https://www.cisco.com/c/en/us/td/docs/security/hypershield/release-notes/Cisco-Hypershield-Release-notes.html |
| Secure Network Analytics | https://www.cisco.com/c/en/us/support/security/stealthwatch/series.html |
| Secure Workload | https://www.cisco.com/site/us/en/products/security/secure-workload/index.html |
| Secure Access | https://www.cisco.com/site/us/en/products/security/secure-access/index.html |
| Secure Email Threat Defense | https://www.cisco.com/c/en/us/products/collateral/security/cloud-email-security/secure-email-threat-defense-ds.html |
| XDR | https://www.cisco.com/c/en/us/products/collateral/security/xdr/xdr-ds.html |
| Duo (ISE integration) | https://duo.com/docs/ciscoise-api |
| ISE native Duo MFA | https://www.cisco.com/c/en/us/support/docs/security/identity-services-engine-33/221232-configure-ise-3-3-native-multi-factor-au.html |
| Splunk (Cisco Catalyst Add-on) | https://splunkbase.splunk.com/app/7538 |
