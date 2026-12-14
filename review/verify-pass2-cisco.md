# Verification of pass 2 (patch platform + posture): Cisco product pages (2026-12-15)

Scope: every added or changed line in the 17 `guide/content/products/cisco-*.md` diffs (117 added items, 40 removed items), checked against the writers' logs `write-patch-platform-cisco.md` and `write-posture-cisco.md` and against live vendor pages. build.py was not run.

Totals: 117 added items checked; 29 edits in 17 files (17 for the ISM sentence, 11 fact corrections, 1 lost fact restored); 0 headings or group order changed.

## 1. ISM sentence (all 17 pages)

Before (10 pages): "ISM: mitigate within 1 hour, remediate within 24 hours when exploited."
Before (7 pages): the same, plus "; 4 and 24 hours when a working exploit exists for internet-facing devices."
After (all 17): "ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8))."

Evidence: https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management (fetched with curl).
- ISM-2183 applies "when exploitation of a vulnerability against an organisation is detected or reasonably suspected": 1 h / 24 h.
- ISM-2185 covers a working exploit for "online services, internet-facing servers, internet-facing network devices and high-risk applications": 4 h / 24 h.
- ISM-2186 covers a working exploit for other assets: 24 h / 48 h.

The old wording left out the condition "against you" and the other-assets tier. `framework.md` has the `{#e8}` anchor.

## 2. Fact corrections

| File | Before | After | Evidence |
|---|---|---|---|
| cisco-web-appliance.md (existing Drift line) | "managed appliances: push the Primary Configuration from Secure Email and Web Manager" | "managed appliances: publish the Configuration Master from Secure Email and Web Manager" | The SMA 16.5 user guide (16.5 GD, Aug 2026, is the current release) uses only "Configuration Master" (Web > Utilities > Configuration Masters) and never "Primary Configuration": https://www.cisco.com/c/en/us/td/docs/security/security_management/sma/sma16-5/user_guide/b_sma_admin_guide_16_5/b_SMA_Admin_Guide_12_0_chapter_010111.html |
| cisco-nexus-dashboard.md (Drift platform line) | "(DCN Essentials; configuration-based security advisories need Advantage; …) Analyze > Advisories: security advisories, field notices, EoL/EoS and best practices" | "(DCN Essentials; configuration-based security advisories and best-practice anomalies need Advantage; …) Analyze > Advisories: security advisories, field notices and EoL/EoS" | Advisories don't include best practices: https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/identifying-advisories.html. Best-practice advisories sit under advanced anomaly detection, which is Advantage or Premier only: https://cisco.com/c/en/us/products/collateral/software/guide-c07-743994.html |
| cisco-nexus-standalone.md (Drift platform line) | "…need Advantage). … Analyze > Advisories (security advisories, field notices, EoL/EoS, best practices)" | "…and best-practice anomalies need Advantage). … Analyze > Advisories (security advisories, field notices, EoL/EoS)" | same two pages |
| cisco-dedicated-instance.md (Drift platform line) | "use Control Hub admin activities." with no limit on scope | "use Control Hub admin activities for Control Hub changes." … adds "Cisco doesn't document changes made inside the Dedicated Instance applications appearing there: ask Cisco or your partner which audit logs you can get, and keep the comparison below." | The admin activities article doesn't mention Dedicated Instance or Unified CM: https://help.webex.com/en-us/article/2tc9yx. The Partner operations guide doesn't cover audit logging: https://help.webex.com/en-us/article/ntqlhe1/Partner-operations-guide. The writer had also flagged this as unconfirmed. |
| cisco-contact-center.md (Drift platform line) | "Admin activities: site configuration and recording management changes (Control Hub managed or linked sites)" | "Admin activities: each admin change, with a Contact Center audit trail for Contact Center events" | The article does use the site-configuration wording, but it refers to managed or linked sites (Webex Meetings). For Contact Center, it says a selected activity shows a "Contact Center audit trail": https://help.webex.com/en-us/article/hi3lqs |
| cisco-catalyst-meraki.md (hours item) | "Cloud Config Smart Switches: Live Protect shields as the interim mitigation" | "…Live Protect shields (beta) as the interim mitigation" | Live Protect in Dashboard is early access or beta, opted in under Organization > Early Access: https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide. "Check with Cisco for current device support." is kept. |
| cisco-catalyst-standalone.md (Patch item 1) | "Organization > Firmware upgrades > Schedule upgrades (Configuration Source: Device)" | "Organization > Monitor > Firmware upgrades > Schedule upgrades (Configuration Source: Device)" | Full path from https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades. This matches the catalyst-meraki page. |
| cisco-catalyst-standalone.md, cisco-catalyst-center.md, cisco-calling-edge.md (Drift platform lines) | "… EoX …" | "… EoX (needs the CX Cloud Consent to Connect agreement) …" | The compliance chapter says EoX needs "the CX Cloud Consent to Connect agreement": https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/m-compliance-audit-for-network-devices.html. CX Cloud stopped updating customer data on 14 Aug 2026 (below), so readers need the dependency. |
| cisco-firewall.md (Drift platform line) | "flags duplicate, shadowed, redundant, expired and overlapping rules in Management Center access control and NAT policies every 24 hours" | "flags duplicate, shadowed, redundant, expired, mergeable and overlapping rules in Management Center access control policies (NAT: fully shadowed and redundant only) every 24 hours" | NAT analysis covers fully shadowed and fully redundant rules only, with no NAT remediation: https://docs.manage.security.cisco.com/c-about-policy-analyzer-and-optimizer.html |

## 3. Lost-fact restoration

| File | Before | After | Reason |
|---|---|---|---|
| cisco-ucs.md (Patch item 1) | "Upgrade Firmware (similar servers only), reboot now or acknowledge later;" | "…reboot now or acknowledge later and reboot only in the window;" | The merged line "Upgrade servers in bulk from Intersight … reboot only in the window" lost the instruction to reboot only in the window. |

I compared every other removed (-) line with its replacement. Each fact is kept, or its removal is justified:
- Catalyst Center "Use Security Advisories to find exposed devices" duplicates Prioritise line 22.
- Video "every quarter" had no source; STYLE.md says to use "set and record a target".

## 4. Verified as correct (no change)

- **CX Cloud → Cisco IQ.** Verified.
  - https://www.cisco.com/c/en/us/support/cx/cx-cloud.html says: "CX Cloud will no longer be updating customer account data after August 14, 2026", and directs customers to Cisco IQ.
  - Tiers, from https://www.cisco.com/c/en/us/customer-success/video/demo/cisco-iq-fundamentals-how-cisco-support-tiers-unlock-cisco-iq-capabilities.html:
    - Basic: advisories and field notices only.
    - Standard: "insights around security hardening and configuration".
    - Signature: generates "the exact configuration that you need".
  - Hardening against "Cisco OS Hardening Guides", and Catalyst Center guidance on IOS/IOS XE Signature findings: https://www.cisco.com/c/en/us/support/docs/cx/cisco-iq/onboarding-guide/cx225783-cisco-iq-what-s-new.html.
  - No page recommends CX Cloud.
  - Not independently confirmed: the "Assessments > Overview" path. iq.cisco.com docs return 403 to automated fetches.
  - The NX-OS, ASA and threat defense lines rightly keep "Check with Cisco which of your devices it assesses".
- **Prime Collaboration Deployment EoL.** Verified at https://www.cisco.com/c/en/us/products/collateral/unified-communications/unified-communications-manager-callmanager/prime-collaboration-deployment-eol.html:
  - EoL announced and end of software maintenance on 30 Oct 2026; last date of support 11 Oct 2027;
  - "The last release of PCD will be 15 SU5";
  - its Upgrade, Switch Version and Restart tasks are replaced by the application-native cluster software location, upgrade, restart and switch-version features (PAWS API is also an option).
- **Unified CM cluster upgrade.** Verified: Cluster Software Location needs all nodes on 14SU2+; Install/Upgrade Cluster isn't available from releases before 12.5(1); Restart/Switch-Version Cluster. https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/upgrade/15/cucm_b_upgrade-and-migration-guide_15/cucm_m_upgrade-tasks.html
- **SWIM.** Verified at https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_0100.html:
  - Provision > Software Image Management and "Mark as standard";
  - prechecks, postchecks and Outdated;
  - ISSU on dual-supervisor chassis; xFSU on stackable switches (C9300 17.18.2+);
  - activation Now or Later and Device Activation Order.
  - Switching Essentials includes SWIM; routers need the on-premises Catalyst Center add-on to Routing Advantage.
- **Catalyst Center self-upgrade.** Verified from the upgrade guide PDF text: "System > Software Management", "Create a backup of your Catalyst Center database", "It can take more than 6 hours", and the Cisco connected catalog server.
- **Catalyst Center compliance.** Verified (compliance chapter above):
  - runs daily, with every device checked at least every 7 days;
  - Startup versus Running within 2 minutes;
  - Policy > Compliance Overview and Compliance Settings;
  - acknowledge under device Compliance > Summary;
  - network settings 6 h after upgrade, and a one-time scheduler about a day later.
  - Licence: Basic compliance (EOL, PSIRT) is in Switching Essentials and Advantage; Advanced compliance is Advantage only. https://www.cisco.com/c/m/en_us/products/software/switching-licensing-feature-matrix.html
  - The calling-edge licence statement is verified: the add-on to Routing Advantage. https://www.cisco.com/c/m/en_us/products/software/wan-routing-licensing-feature-matrix.html
- **Meraki firmware and change log.** Verified.
  - Firmware, from the Managing Firmware Upgrades page above: Organization > Monitor > Firmware upgrades; Good/Warning/Critical status from the EFM date; filters by Device type, Current version and Status; "Perform the upgrade now"; rescheduling one month at a time.
  - Device config switches: Configuration Source: Device, 50 switches at a time, no ISSU, xFSU or automatic rollback. https://documentation.meraki.com/Switching/Cloud_Management_with_IOS_XE/Operate_and_Maintain/Schedule_and_Monitor_IOS_XE_Firmware_Upgrades_for_Device_Config_Mode_Switches
  - Change log: retained 2 years (12 months in the EU). https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Organizations_and_Networks/Organization_Change_Log
  - Alert: "Configuration settings are changed" under Network-wide > Configure > Alerts. https://documentation.meraki.com/General_Administration/Cross-Platform_Content/Alerts_and_Notifications
- **Nexus Dashboard.** Verified.
  - Admin > System Software: Add Image from local, HTTP or SFTP/SCP; pre-upgrade validation script; "will not proceed if the most recent backup had a failure"; "up to 60 minutes or more" with the GUI unavailable. https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/deployment/43x/cisco-nexus-dashboard-deployment-guide-43x/m-upgrading-411-nd-cluster-to-this-release.html
  - Manage > Fabric Software: Even odd groups keep vPC peers apart; Stage and validate; Install update; ISSU; N9K version status. https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-your-fabric-software.html
  - Licensing: compliance rules (ACI only) and delta analysis are Premier (licensing guide above).
- **Intersight drift.** Verified at https://www.cisco.com/c/en/us/td/docs/unified_computing/Intersight/b_Intersight_Managed_Mode_Configuration_Guide/m_server_profiles.html:
  - standalone and IMM servers, checked every 30 min;
  - status Inconsistent, with the reason Out of Sync;
  - View Changes; redeploy to fix; minimum CIMC firmware.
  - Essentials includes firmware updates and server profiles: https://www.cisco.com/c/en/us/products/collateral/computing/hybrid-cloud-operations/intersight-licensing-aag.html
  - Fabric interconnects reboot one at a time, each acknowledged, and every server needs Essentials+: https://www.cisco.com/c/en/us/support/docs/servers-unified-computing/unified-computing-system/217433-upgrade-infrastructure-and-server-firmwa.html
- **FMC and Security Cloud Control.** Verified.
  - Product Upgrades: the Administration > Upgrades & updates > Product Upgrades path, Prepare for upgrade, standby or data node first, Snort restart interrupting traffic even on HA, and the Content Updates path. https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/upgrade/management-center/100/upgrade-management-center-10-0/upgrade-threat-defense.html
  - Policy Analyzer and Optimizer:
    - "requires no additional licensing and is included as part of the base subscription": https://www.cisco.com/c/en/us/td/docs/security/cdo/security_cloud_control_firewall_management/g-analyzing-detecting-and-fixing-policy-anomalies-using-policy-analyzer-and-optimizer.html
    - analysis runs every 24 h (Policy Analyzer and Optimizer page above).
  - Conflict detection: ASA, FDM, IOS and on-premises FMC, every 10 minutes, Conflict Detected. https://docs.manage.security.cisco.com/c-out-of-band-changes-on-devices.html
  - Auto-accept sits in the Conflict Detection menu on the Security Devices page. https://docs.manage.security.cisco.com/c-automatically-accept-out-of-band-changes-from-your-device.html
  - Bulk ASA upgrade: up to 50 devices, now or scheduled. https://docs.manage.security.cisco.com/t_bulk-asa-and-asdm-upgrade.html
- **Secure Client update methods.** Verified (headend, Security Cloud Control, own device management): https://www.cisco.com/c/en/us/support/docs/security/umbrella/224874-how-to-keep-the-cisco-secure-client-up.html
- **Secure Email.** Verified.
  - Clusters: `clustercheck` ("No inconsistencies found" / "Inconsistency found!"); cluster, group and machine levels with lower-level overrides; all machines on the same AsyncOS. https://www.cisco.com/c/en/us/td/docs/security/esa/esa16-5_MD/user_guide/b_ESA_Admin_Guide_16-5_MD/b_ESA_Admin_Guide_12_1_chapter_0101000.html
  - Cloud Gateway upgrades: about 2 months after release, 4–6 weeks' notice, status.ces.cisco.com, TAC request for an earlier upgrade. https://docs.ces.cisco.com/docs/ces-upgrades
- **Secure Email and Web Manager centralised upgrade and configuration.** Verified (SMA 16.5 page above):
  - Centralized Upgrade Manager; Web > Utilities > Centralized Upgrade; feature key; config backup; "Each WSA will be restarted";
  - Configuration Masters and Publish History;
  - network, DNS, WCCP, certificates and proxy mode stay per appliance.
- **Unified CM Detailed Audit Logging.** Verified: Cisco Unified Serviceability > Tools > Audit Log Configuration, "disabled by default", records "items that were added, updated, and deleted, including the modified values". https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/admin/15/adminGd/cucm_b_administration-guide-15/cucm_b_test-adminguide_chapter_010100.html
  - Note: it is per-cluster logging, not a multi-cluster platform. It is acceptable as the nearest Cisco control.
- **Cloud-Connected UC Certificate Management.** Verified: Services > Connected UC; CUCM, IM and Presence, Unity Connection and Emergency Responder; notices 30–365 days ahead. https://help.webex.com/en-us/article/np48a3j/Certificate-Management-in-Webex-Cloud-Connected-UC
- **Control Hub admin activities.** Verified: Management > Security > Audit > Admin activities; admin name, email and IP; impacted resource; 1 year (3 in India); CSV export of 20,000 events; audit event APIs. https://help.webex.com/en-us/article/2tc9yx/Review-Your-Administrator-Activity-Logs-in-Control-Hub
  - It is correct for Webex Calling. It is hedged for Dedicated Instance (see above).
- **Local Gateway Config Validation.** Verified: path, sections, registration-based enrolled gateways only, on demand, results kept two years. https://help.webex.com/en-us/article/2zx7fg/Validate-Cisco-Local-Gateway-configuration-through-Control-Hub
  - Managed gateways: the article describes no IOS XE upgrade, which supports "doesn't upgrade IOS XE". https://help.webex.com/en-us/article/xftgfc
- **Webex App update controls.** Verified: Organization Settings, the two option names, Latest deferral up to 4 weeks, critical patches "with immediate effect". https://help.webex.com/en-us/article/wlgw73/Product-Update-Controls-for-Webex
  - Correction to the writer's log: "Recurring software updates for Webex app" still appears in the article as the group template name. Replacing it with the option names loses nothing.
- **MPP channels.** Verified: bulk changes on up to 1,000 devices; a single device updates "in a few minutes"; bulk changes apply in the "nightly maintenance period". https://help.webex.com/en-us/article/db4xxl/MPP-Software-upgrade-channels
- **RoomOS.** Verified.
  - Upgrades: Stable is the default; devices check every 15 min; Devices > Software; critical patches "without advance notice"; Advanced Software Upgrade "Install immediately" (online and idle). https://help.webex.com/en-us/article/idba5c/RoomOS-software-upgrades
  - Configuration defaults: device overrides location, which overrides organisation; values that differ are marked; Default follows software updates. https://help.webex.com/en-us/article/n5pqqcm
- **Dedicated Instance patching.** Verified: emergency changes "immediately, or at the next available maintenance window" and can't be moved; Maintenance and Outages alerts; COP files by service request, which Cisco uploads to SFTP. https://help.webex.com/en-us/article/ntqlhe1/Partner-operations-guide
- **Live Protect lines.** All five hours items that mention Live Protect keep "Check with Cisco for current device support.": catalyst-standalone, catalyst-center, catalyst-meraki, nexus-standalone and nexus-dashboard.

## 5. Style and structure

- All 17 pages pass the structure checks:
  - Patch items 1 and 2 are in place;
  - `### Drift and posture` is the last Harden sub-group, and its first item is "Watch for drift from a central platform";
  - Validate has exactly one "Re-validate the security posture on a schedule" item;
  - the sources block comes last;
  - no bold action is repeated on any page;
  - no CVE numbers.
- The only US spellings are Cisco UI labels (Centralized, Organization, Analyzer).

## 6. Left for a decision

- Items 1 and 2 still run to 400–650 characters on several pages. They could be shortened.
- EoX compliance in Catalyst Center depends on CX Cloud Consent to Connect. Cisco doesn't yet say whether EoX data continues through Cisco IQ, so check this at the next review.
- "Cisco sets a new minimum version every four months" (Webex Calling) wasn't in the changed text. The update-controls article now mentions four months only for the Slow cadence, so re-check it in the next content pass.

## Follow-up (15 Dec 2026)

The user confirmed that Cisco IQ takes over from CX Cloud in every way. The three EoX compliance lines (cisco-catalyst-standalone, cisco-catalyst-center, cisco-calling-edge) now read "EoX (needs Cisco IQ, the successor to CX Cloud, with Consent to Connect)". The open question above is closed.
