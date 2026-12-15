# Cisco industrial switches: write log

Date: 2026-12-15. New page: `guide/content/products/cisco-industrial-switches.md`. Links added to five capability pages (below). build.py not run. All URLs fetched live on 2026-12-15 unless marked otherwise.

## Scope decision

**Scope line:** Catalyst IE3100, IE3200, IE3300, IE3400, IE3500, IE9300 and ESS embedded switches on IOS XE; legacy IE2000, IE4000, IE4010 and IE5000 on classic IOS. Not covered: IR industrial routers, IE1000. IT-side distribution and core: the Catalyst switches checklist.

Why:
- **Its own page, not a section of the Catalyst page.** Same OS (IOS XE) for current models, but the controls that matter differ: industrial protocols on the switch (PROFINET on by default), REP/PRP ring upgrade order, production-window and safety sign-off patching, zones and conduits, passive OT discovery (Cyber Vision), OT-side identity and backups, spares for remote sites. The guidance sources differ too (ASD OT principles, ASD secure connectivity principles, CISA OT mitigations).
- **Title kept as "Cisco industrial switches".** Cisco's own portfolio page calls them "Industrial switches"; there's precedent for "Cisco" in a title (Cisco video devices). Front matter as briefed (networking, order 2).
- **Legacy classic IOS models included.** They're still widely installed; security fixes end July 2027, so customers need both the patch path and the replacement warning.
- **IR routers excluded.** Different OS features (WAN, cellular, SD-WAN, IoT FND) and management (Catalyst SD-WAN Manager, IoT FND). The Resilient Infrastructure Playbook and IoT FND are router-centric. A separate IR page would be needed.
- **IE1000 excluded.** Still orderable, but runs its own "Software Release 1.x" firmware with a Device Manager web UI, not IOS/IOS XE, so none of the CLI controls apply. Worth a one-line mention or its own page later.
- **Live Protect: not supported on any IE model**, so there is no "Shield first" item. Coordinator's ordering rule (Live Protect first) doesn't apply. Evidence: add-ons-cisco.md lists only Catalyst C9350/C9550/C9610 Smart Switches, 9800, Secure Routers and Nexus; Trust Center lists only Nexus and "Coming soon across the Cisco portfolio" (https://www.cisco.com/site/us/en/about/trust-center/live-protect.html); Meraki Live Protect guide names only C9350/C9550 and C8200–C8500; IE9300 support page has no Live Protect mention.

## Product family table

| Family | OS | Status | Key dates | Source |
|---|---|---|---|---|
| Catalyst IE3100 Rugged / Heavy Duty | IOS XE | Current | none | https://www.cisco.com/site/us/en/products/networking/industrial-switches/index.html |
| Catalyst IE3200 Rugged | IOS XE (17.x, 26.1.x, 26.2.x) | Current ("Available") | none | https://www.cisco.com/c/en/us/support/switches/catalyst-ie3200-rugged-series/series.html |
| Catalyst IE3300 Rugged | IOS XE | Current | none | https://www.cisco.com/c/en/us/support/switches/catalyst-ie3300-rugged-series/series.html |
| Catalyst IE3400 Rugged / Heavy Duty | IOS XE | Current | none | https://www.cisco.com/c/en/us/support/switches/catalyst-ie3400-rugged-series/series.html |
| IE3500 Rugged / Heavy Duty | IOS XE (Cyber Vision min 17.18.x; Meraki 26.1.1+) | Current | none | portfolio page; https://documentation.meraki.com/Switching/Cloud_Management_with_IOS_XE/Product_Information/Overviews_and_Datasheets/Cloud_Management_with_IOS_XE_Overview/Getting_Started_with_Cisco_Rugged_Switches_on_Dashboard |
| Catalyst IE9300 Rugged | IOS XE (26.1.x, 26.2.x) | Current | none | https://www.cisco.com/c/en/us/support/switches/catalyst-ie9300-rugged-series/series.html |
| ESS3300, Catalyst ESS9300 (embedded) | IOS XE (ESS3300 shares IE3x00 release notes) | Current | none | https://www.cisco.com/c/en/us/support/switches/embedded-service-3000-series-switches/series.html |
| IE1000 | Own firmware 1.x (1.9.6, Aug 2026), Device Manager | Current | none (out of scope) | https://www.cisco.com/c/en/us/support/switches/industrial-ethernet-1000-series-switches/series.html |
| IE2000 / 2000U / IP67-PoE | Classic IOS 15.2(x)E | End of sale | EoS 26 Jul 2024; end SW maintenance 26 Jul 2025; end vuln/security 26 Jul 2027; LDoS 31 Jul 2029 | https://www.cisco.com/c/en/us/products/collateral/switches/industrial-ethernet-2000-series-switches/ind-ethernet-2000-2000u-ip67-poe-ser-switch-eol.html |
| IE4000 | Classic IOS 15.2(x)E | End of sale | Same dates as IE2000 | https://www.cisco.com/c/en/us/products/switches/industrial-ethernet-4000-series-switches/industrial-ethernet-4000-series-switches-eol.html |
| IE5000 | Classic IOS 15.2(x)E | End of sale | Same dates as IE2000 | https://www.cisco.com/c/en/us/products/collateral/switches/industrial-ethernet-5000-series-switches/indus-ethernet-5000-series-switch-eol.html |
| IE4010 | Classic IOS 15.2(x)E | End of sale (31 Jul 2026) | EoL announced 15 Sep 2025; end SW maintenance 31 Jul 2027; end vuln/security 30 Jul 2029; LDoS 31 Jul 2031 | https://www.cisco.com/c/en/us/products/collateral/switches/industrial-ethernet-4010-series-switches/industrial-ethernet-4010-series-eol.html |
| IOS 15.2(8)E for IE2000/2000U/4000/5000/CGS 2520 | — | End of sale | EoS 26 Jul 2024; end SW maintenance 26 Jul 2025; end vuln/security 31 Jul 2027; LDoS 31 Jul 2027; "no replacement" release | https://www.cisco.com/c/en/us/products/collateral/switches/industrial-ethernet-5000-series-switches/ios-release-15-2-8e-industrial-series-switches-eol.html |
| Catalyst Center DNA licences for IE2000/3000/4000/5000 | — | EoL | Announced 12 Jun 2026; EoS 11 Dec 2026; end SW maint 11 Dec 2027; LDoS 31 Dec 2029; no replacement | https://www.cisco.com/c/en/us/products/collateral/switches/industrial-ethernet-3000-series-switches/catalyst-center-dna-licenses-ie-series-eol.html |

Replacements per Cisco bulletins: IE2000 → IE3100/IE3105, IE3200, IE3400; IE4000 → IE3500/IE3505 (or IE3x00 with expansion modules); IE5000 → IE9310/IE9320; IE4010 → IE9310/IE9320.

## Management and patching platforms

| Platform | Status / role for IE | Evidence |
|---|---|---|
| Catalyst Center (SWIM, compliance, PnP, REP ring automation) | Cisco's recommended on-prem platform. Validated profile (updated 26 Oct 2026) on Catalyst Center 2.3.7.10/11 with IE3100, IE3105, IE3200, IE3300, IE3400, IE3400H on IOS XE 17.12.4, 17.15.4d, 17.18.3: golden image, separate distribution/activation, SWIM uses internal flash, compliance incl. EoX and critical security advisories, REP ring workflow (outage on STP→REP conversion; 18 devices default), Cyber Vision sensors, ISE TrustSec quarantine | https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/cisco-validated-solution-profiles/validated-profile-mfg-nonfabric.html ; https://www.cisco.com/content/en/us/solutions/internet-of-things/iot-management-automation.html |
| Cisco Cyber Vision | Current (5.4.x). Passive DPI + optional active discovery; inventory; vulnerability KB weekly; risk scoring (Advantage); sensors on IE3300 (4 GB, VID -06+), IE3300 10G, IE3400, IE3500 (17.18.x), IE9300 (17.12.x), Catalyst 9300/9350/9400; not IE3100/IE3200; ISE pxGrid, FMC, Splunk integrations; Advantage includes SEA Advantage | https://www.cisco.com/c/en/us/products/collateral/security/cyber-vision/cyber-vision-ds.html ; https://www.cisco.com/c/en/us/td/docs/security/cyber_vision/Release-Notes/Cisco-cyber-vision-release-notes-5-4-x.html |
| Industrial Network Director | End of support 28 Feb 2026 (EoS 29 Feb 2024, EoL notice 6 Oct 2023). No named replacement | https://www.cisco.com/c/en/us/support/cloud-systems-management/industrial-network-director/series.html |
| Meraki Dashboard | IE3500 (26.1.1+) and IE9300 (26.2.1+) only; Meraki mode; install mode; internet, DHCP, DNS required; console disabled; Meraki co-term or DNA Entitlement for Cloud; positioned for "non-carpeted, harsh, or outdoor environments such as parking lots" | Meraki rugged switches guide (above); https://blogs.cisco.com/networking/manage-cisco-rugged-switches-right-from-cisco-cloud-control (8 Sep 2026) |
| IoT Operations Dashboard | Used for IE3x00 with IOS XE 17.13.1+ to host the Secure Equipment Access agent (IOx, 4 GB SD card); outbound connection; not a patching platform | https://developer.cisco.com/docs/iotod/ie-device-configuration-and-initiating-connection-to-od-17-13-1 |
| Secure Equipment Access | ZTNA remote access hosted on IE3100, IE3300, IE3400, IE3500, IE9300 (not IE3200) | https://www.cisco.com/c/en/us/td/docs/solutions/Verticals/Solution_Briefs/IA_Networking_Solution_Brief.html (Aug 2025 PDF) |

Platform choice for Patch item 1 and Drift item 1: Catalyst Center (on-prem, works without internet, Cisco-validated for IE). Meraki is mentioned only as an option outside process control.

## Evidence per control

### Discover
| Control | Evidence |
|---|---|
| Inventory (Catalyst Center) | Validated profile; menu path reused from the Catalyst page |
| Passive inventory (Cyber Vision); active only with owner approval | Cyber Vision DS and 5.4.x RN; ASD Principles, Principle 1: "How to do asset discovery? Are active processes acceptable, or is passive the only way?" https://www.cyber.gov.au/publication/principles-of-operational-technology-cyber-security (2 Oct 2024) |
| Zone, criticality, protocols | ASD/CISA asset inventory guidance (14 Aug 2025), Table 1: Asset Criticality High; Active/Supported Communication Protocols High; zones and conduits defined https://www.cyber.gov.au/publication/foundations-for-ot-cybersecurity-asset-inventory-guidance-for-owners-and-operators |
| Support dates, classic IOS flag | EoL bulletins in the table; validated profile (EoX compliance) |
| No internet exposure | ASD Secure connectivity principles (15 Jan 2026), Principle 2: scan full public IPv4 and IPv6 ranges https://www.cyber.gov.au/publication/secure-connectivity-principles-for-operational-technology ; CISA primary mitigations (6 May 2025) https://www.cisa.gov/resources-tools/resources/primary-mitigations-reduce-cyber-threats-operational-technology |

### Prioritise
| Control | Evidence |
|---|---|
| Advisory feeds, Software Checker, Catalyst Center scan | Same as Catalyst page; validated profile (critical security advisories compliance) |
| Cyber Vision vulnerability + KEV matching | Cyber Vision DS (weekly KB); ASD/CISA asset inventory guidance: cross-reference with CISA KEV |
| Rank by criticality, not score alone | ISM-2173, ISM-2174, https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management |

### Patch
| Control | Evidence |
|---|---|
| Item 1: Catalyst Center SWIM, SD-card caveats | Validated profile: "SWIM uses internal flash memory for upgrades"; separate distribution and activation; images on SD card break SWIM on 17.9.x or earlier |
| Item 2: hours item, OT version | ISM: temporary mitigation may be "restricting access to or isolating affected services"; ISM-2183 to ISM-2186 wording checked. ASD Principles, Principle 1 (safety; "How to patch … roll-out strategies and roll-back strategies"); ASD Secure connectivity: "self-established obsolescence" when you choose not to update; compensating controls temporary; Principle 8 isolation plan |
| Test on staging switch | ASD Principles, Principle 1 (testing rigour) |
| Recommended release per family | IE3x00/ESS3300 26.1.x RN covers IE3100, IE3x00, IE3400H, IE3100H, ESS3300, not IE3500; separate IE9300 series page |
| Legacy 15.2(8)E; replacements | 15.2(8)E EoL bulletin; hardware EoL bulletins |
| REP one switch at a time | IE3x00 REP guide: "REP can manage only a single failed port within the segment"; `show rep topology` reports segment failure https://www.cisco.com/c/en/us/td/docs/switches/lan/cisco_ie3X00/software/17_4/b_redundancy_17-4_iot_switch_cg/m_1610-layer2-rep-cg.html |
| PRP one LAN at a time | IE3x00 PRP guide: two independent LANs; traffic continues on the other; SANs lose connectivity; `show prp channel` https://www.cisco.com/c/en/us/td/docs/switches/lan/cisco_ie3X00/software/17_4/b_redundancy_17-4_iot_switch_cg/m_prp_17-4.html |
| Verify image | ASD Principles, Principle 5: firmware "received from a trusted location, is cryptographically signed, and that the signature is checked"; `verify /md5` is standard IOS/IOS XE (not re-checked on an IE page) |
| Image repository in IDMZ; spares | IA solution brief: IDMZ supports "software upgrades"; "Fast replacement … using replaceable flash-memory"; IE3400 DS: SwapDrive zero-configuration replacement |
| OT-side config backups | ASD Principles, Principle 3: OT configuration files out of the corporate document management system |
| Rollback | IE3x00 26.1.x RN: `install add file`, `activate [auto-abort-timer]`, `commit`; flash at least twice the image size https://www.cisco.com/c/en/us/td/docs/switches/lan/cisco_ie3X00/software/26-x/release-notes/26-1-x-rn-ie3x00-ess3300.html |

### Harden
| Control | Evidence |
|---|---|
| OT-side AAA, not corporate AD forest | ASD Principles, Principle 4 (separate admin/management from IT; AD forest isn't a security boundary) |
| Fallback account; break-glass alarm | ASD Secure connectivity, Principle 7: break-glass use "triggers the highest criticality alarm" |
| SSH from OT management network, PAW | ASD Secure connectivity, Principle 2 (PAW) |
| Smart Install off on classic IOS | Smart Install supported devices lists IE 2000/3000/3010/4000/4010/5000 as clients https://www.cisco.com/c/en/us/td/docs/switches/lan/smart_install/configuration/guide/smart_install/supported_devices.html ; advisory update 20 Aug 2025: "continued exploitation activity" https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20180328-smi2 |
| Insecure features, `system mode insecure` | 26.1.x RN: "Do not use insecure mode"; auto-added on upgrade; `show system insecure configuration` from 17.18.2; Resilient Infrastructure Playbook https://www.cisco.com/c/en/us/td/docs/IIOT/routers/technical-reference/1101/resilient-infra-playbook/Cisco-IIoT-Resilient-Infrastructure.html |
| SNMPv3 ACL on group | SNMPv3 advisory (updated 10 Dec 2026) workaround: attach ACL to the group https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-snmpv3-qKEYvzsy |
| Brokered remote access, SEA | ASD Secure connectivity, Principle 2 (outbound-initiated; brokered via DMZ); IA brief (SEA platforms); IoT OD doc (switch opens the connection) |
| PROFINET off / read-only | "PROFINET is enabled by default on all switches"; `no profinet`; DCP can set IP, name, factory reset https://www.cisco.com/c/en/us/td/docs/switches/lan/cisco_ie3X00/software/17_4/b_profinet_17-4_iot_switch_cg/m_profinet_iot_switch_cg.html ; `profinet read-only` from 26.1.1 https://www.cisco.com/c/en/us/td/docs/switches/lan/cisco_ie3X00/software/17_4/b_profinet_17-4_iot_switch_cg/m-read-only-profinet.html |
| CIP with password | "By default, CIP is not enabled"; one VLAN; `cip security password`; type 8 (downgrade below 26.2.1 removes it) https://www.cisco.com/c/en/us/td/docs/switches/lan/cisco_ie3X00/software/17_3/b_cip-modbus_17-3_iot_switch_cg/m_1610_cip-cg.html |
| Modbus off | "The server is disabled by default"; `no scada modbus tcp server`; ACL/rate-limit advice https://www.cisco.com/c/en/us/td/docs/switches/lan/cisco_ie3X00/software/17_3/b_cip-modbus_17-3_iot_switch_cg/m_modbus.html |
| IOx only where needed | Reasoned from Cyber Vision/SEA being the IOx apps (IoT OD doc; IOx guide). Disable command not verified, so none given |
| Industrial protocols inside zone | ASD Secure connectivity, Principle 4: industrial protocols "restricted to isolated OT network segments"; data exchange via DMZ |
| Zones and conduits; ACL minimum; firewall | IA brief (IEC 62443 zones/conduits, cell/area zone = Purdue 0–2, Secure Firewall IACS inspection); ASD Secure connectivity, Principle 6: ACLs "the minimum level of control … between network zones" |
| TrustSec with Cyber Vision groups; quarantine SGT | IA brief; validated profile (pxGrid, CoA, quarantine SGT) |
| Management off IT networks | ASD Principles, Principle 4 |
| Meraki only outside process control | Meraki rugged guide (internet, console disabled, outdoor positioning); CISA mitigation 1; ASD Principles, Principle 5 (internet dependence counts negatively). This placement is our recommendation, not Cisco's wording |
| Cabinets, unused ports | ASD Principles, Principle 4 (padlocked pole-top example → lower trust) |
| 802.1X/MAB, port security, DHCP snooping/DAI | IE3400 DS security features; IA brief (802.1X and MAB). `violation restrict` is standard IOS port-security syntax; choosing restrict over shutdown on process ports is our reasoning |
| BPDU guard; REP drops BPDUs | REP guide: "All STP BPDUs are dropped at REP interfaces"; connect STP at segment edge |
| Drift: Catalyst Center compliance | Validated profile |
| Joint change with OT; SOC informed | ASD Principles, Principle 6 (mixed IT/OT teams); ASD Secure connectivity, Principle 7 (strict change controls; SOC informed of maintenance) |
| Cyber Vision baselines | Cyber Vision DS (Advantage behaviour baselines); IA brief ("alarms on unexpected process modifications such as variable changes or controller modifications") |
| Re-baseline per release | Resilient Infrastructure Playbook phases 17.18.2 / 26.1.1 / 26.2.1 |
| Exceptions, unsupported devices | ISM-1809; ASD Secure connectivity (obsolete products: segmentation, trusted boundary controls, monitoring, as temporary measures) |

### Validate
| Control | Evidence |
|---|---|
| NTP, syslog, accounting | Same as Catalyst page; Splunk forwarder in IDMZ per IA brief |
| Alerts incl. REP/PRP, maintenance windows | REP/PRP guides (show commands); ASD Secure connectivity, Principle 7 |
| Confirm fixed release and rings whole | Validated profile (Software Image compliance); REP/PRP guides |
| Isolation plan test | ASD Secure connectivity, Principle 8: "regularly tested". No frequency given, so "set and record a target" |
| Restore a switch from backup | ASD Principles, Principle 1 (can backups be trusted, recovery) |
| Re-validate posture (Catalyst Center, Cyber Vision) | Validated profile; Cyber Vision DS (risk scoring, security posture reports in Advantage) |

## Capability page links added

- `topics/harden-baselines.md` (Cisco group, after Catalyst switches) `#harden`: Industrial protocols, OT management access, zones and conduits
- `topics/patch-network-firmware.md` (after Catalyst switches) `#patch`: Production-window upgrades, REP and PRP order, legacy IOS
- `topics/harden-segmentation.md` (after Catalyst switches) `#harden`: IEC 62443 zones and conduits, OT management separation
- `topics/discover-attack-surface.md` (after Catalyst Center) `#discover`: Passive OT asset inventory with Cyber Vision sensors
- `topics/discover-end-of-life.md` (after Catalyst switches) `#discover`: IE2000, IE4000 and IE5000 security support end dates

These five files already had uncommitted edits before this pass; only one line was added to each.

## Current advisories (for the maintainer; no CVEs added to the site)

`current-threats-cisco.md` has no IE coverage. Cisco PSIRT RSS (last 50 advisories, 7 Oct to 10 Dec 2026) has no IE-specific advisory. Relevant:
- **IOS XE Security Hardening Release, Aug 2026** (Critical, CVSS 9.8, no workarounds, not known exploited): affects "IOS XE Software when it is running in autonomous or controller mode"; names only 3650/3850. IE IOS XE switches run autonomous mode, but the advisory doesn't list IE platforms. Check with Cisco Software Checker for IE3x00/IE3500/IE9300 releases. Fixed: 17.9.10, 17.12.8, 17.15.6, 17.18.4/4a, 26.1.2. https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-iosxe-V8NMuMZJ
- **Smart Install (2018, continued exploitation reported Aug 2025):** affects classic IOS IE2000/4000/4010/5000 with Smart Install on; workaround `no vstack`. In CISA KEV. Handled on the page as a control, without the CVE.
- **IOS/IOS XE SNMPv3 configuration restriction** (Medium, updated 10 Dec 2026): all IOS/IOS XE with SNMPv3; no fix planned; workaround used on the page.
- **Field Notice FN72510** (20 Jan 2026): weak IPsec algorithms in certain IOS XE releases, listed on IE3x00/IE9300/ESS3300 pages. Not used.

## Uncertain or not verified

- **Catalyst Center SWIM on IE3500 and IE9300:** the validated profile covers IE3100–IE3400 only. The IE3500 data sheet (search snippet) says "Manage the IE3500 via Catalyst Center". The compatibility matrix (JS/Excel) couldn't be read (Cisco blocks curl; WebFetch saw headers only). The page says "validated by Cisco on IE3100 to IE3400" only on the compliance item.
- **Catalyst Center support for legacy IE2000/4000/5000** after the DNA licence EoS (11 Dec 2026): the bulletin doesn't say whether device management continues. Not stated on the page.
- **IOS 15.2(8)E end of security support for IE4010:** the IOS release bulletin names IE2000, 2000U, 4000, 5000, CGS 2520, not IE4010; the IE4010 hardware bulletin gives security support to 30 Jul 2029. Which release IE4010 runs after Jul 2027 is unclear. The page says "IE2000, IE4000 and IE5000: … Security fixes end July 2027" and gives IE4010's hardware date only in the warning.
- **Meraki firmware upgrades for IE3500/IE9300:** not covered by the Meraki rugged guide. Not claimed.
- **ESS9300:** listed on the portfolio page; its support page wasn't fetched. Assumed IOS XE (Catalyst 9300-based naming), not verified.
- **IE3100/IE3200 Cyber Vision:** not in the sensor list; the page lists only supported models.
- **`no iox` command:** IOx enable page not reachable (404/TOC only); the page doesn't give a command.
- **`verify /md5` and type 9 / SSH / NTP / DHCP snooping commands:** reused from the Catalyst IOS XE page; not re-checked against an IE-specific guide. Standard IOS XE syntax.
- **IEC 62443-4-2 certification of all IE switches** (IA brief, Aug 2025) not used on the page, since Cisco didn't give a certificate list.
- **No Cisco IE-specific hardening guide exists.** The IE3x00 support pages list a Security Configuration Guide and the Resilient Infrastructure Playbook, not a hardening guide; the IOS XE Software Hardening Guide is cited as the general reference.
- **ASD OT principles page** returned 403 to WebFetch; fetched with curl (redirects to /publication/… URLs, which the page cites).
