# Patch platform and rapid-response review: Cisco product pages (2026-12-15)

Scope: `## Patch` and `::: sources` in all 17 `guide/content/products/cisco-*.md`. No other group was edited and build.py was not run.

Applied to every file:
- **Item 1** is now a platform control: "Patch from a central platform: …", ending with a link to `patch-automation.html`.
- **Item 2** is now "Patch exploited flaws in hours, not weeks.", which lists the product's mechanisms. It ends with "ISM: mitigate within 1 hour, remediate within 24 hours when exploited.", and products with internet-facing devices add "; 4 and 24 hours when a working exploit exists for internet-facing devices."
- **ISM wording.** Checked on 2026-12-15 against the live ISM page, fetched with curl because WebFetch got a 403:
  - ISM-2183: "When exploitation … is detected or reasonably suspected, temporary mitigation is applied within one hour, with permanent remediation applied within 24 hours."
  - ISM-2185: working exploit for "internet-facing network devices": mitigation within four hours, remediation within 24 hours.
- **Folded emergency-change lines.** Every "Pre-approve an emergency change …" line is folded into item 2, keeping its Essential Eight figures and the `framework.html#e8` link.
- **New source on every page:** [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management).

Evidence URLs used across several pages:
- SWIM: https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_0100.html. It confirms:
  - the menu path Provision > Software Image Management;
  - the standard image, and outdated images being flagged;
  - distribution, activation scheduled for later, prechecks and postchecks, ISSU and xFSU;
  - the Routers, Switches and Wireless Controllers device types;
  - that APs, Meraki devices and third-party devices aren't upgraded by SWIM.
- Webex App update controls: https://help.webex.com/en-us/article/wlgw73/Product-Update-Controls-for-Webex. It confirms:
  - the controls sit under Organization Settings;
  - the options "Automatic updates (Controlled by Cisco)" and "Custom scheduled updates with deferrals";
  - Latest can be deferred up to 4 weeks;
  - "we occasionally need to apply critical patches to all users with immediate effect", and these "cannot be controlled by your upgrade configuration".

---

## cisco-catalyst-standalone.md
- **Platform:** Catalyst Center SWIM, with Meraki Dashboard (Configuration Source: Device) for device-config switches. Evidence: SWIM chapter above, plus https://documentation.meraki.com/Switching/Cloud_Management_with_IOS_XE/Operate_and_Maintain/Schedule_and_Monitor_IOS_XE_Firmware_Upgrades_for_Device_Config_Mode_Switches (Organization-wide > Firmware upgrades > Schedule upgrades, Configuration Source: Device). No licence stated on the SWIM page, so none given.
- **Rapid:** SWIM distribute ahead and scheduled activation; ISSU/xFSU; Live Protect shield on Smart Switches or the advisory's workaround; emergency change.
- **Changes:**
  - "One standard image per platform, rolled out in waves (Catalyst Center SWIM). Provision > Software Image Management: Mark as standard; Update Devices …" → split. The platform part moves to item 1; the rest becomes "**Roll each standard image out in waves.** Provision > Software Image Management: Mark as standard; Update Devices with distribution and activation checks and a Device Activation Order."
  - "Pre-approve an emergency change for exploited flaws. Internet-facing network devices: 48 hours; other network devices: 1 month (48 hours at ML3)." → folded into item 2.
- **Sources added:** SWIM chapter, Meraki IOS XE device config upgrades, ISM.

## cisco-catalyst-center.md
- **Platform:** Catalyst Center keeps itself current through System > Software Management, then patches its inventory with SWIM. Evidence: Catalyst Center Upgrade Guide (updated 16 Nov 2026, covers 3.3.x), https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/dna-center/upgrade/b_cisco_catalyst_center_upgrade_guide.html (PDF text). It confirms:
  - "From the main menu, choose System > Software Management", showing the installed and available releases;
  - files come from "the Cisco connected catalog server";
  - "Create a backup of your Catalyst Center database";
  - "Allocate enough time for the upgrade. It can take more than 6 hours."
- **Rapid:** SWIM pre-distribution and scheduled activation, ISSU/xFSU, Live Protect (3.3.1+), and the emergency change. Because a Catalyst Center upgrade can take more than 6 hours, the item says to apply the advisory workaround first.
- **Changes:**
  - "Keep the appliance on a supported release." → merged into item 1.
  - "Enforce golden images (SWIM). One golden image per platform." → merged into item 1 as "one standard (golden) image per device family".
  - "Use Security Advisories to find exposed devices. Matches Cisco advisories against your inventory." → removed. It duplicates the Prioritise control "Schedule Security Advisories scans and notifications" (Tools > Security Advisories).
  - "Pre-approve an emergency change for exploited flaws. Internet-facing network devices: 48 hours." → folded into item 2.
- **Sources added:** Catalyst Center Upgrade Guide, SWIM chapter, ISM.

## cisco-catalyst-meraki.md
- **Platform:** Meraki Dashboard firmware upgrades. Evidence: https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades, which confirms:
  - the menu path Organization > Monitor > Firmware upgrades;
  - the Good, Warning and Critical status;
  - filtering by Device type, Current version or Status;
  - "Perform the upgrade now".

  The device config IOS XE page above confirms Configuration Source: Device.
- **Rapid:** upgrade now across networks; Cloud Config Smart Switches Live Protect, otherwise the advisory's workaround; emergency change; ISM internet-facing clause.
- **Changes:**
  - "Cloud Config: schedule firmware upgrades on every network." → merged into item 1.
  - "Pre-approve an emergency change for exploited flaws. Internet-facing network devices: 48 hours." → folded into item 2.
- **Sources added:** Managing Firmware Upgrades, ISM.

## cisco-meraki.md
- **Platform:** Meraki Dashboard firmware upgrades (Organization > Monitor > Firmware upgrades). Evidence: Managing Firmware Upgrades (URL above). It confirms the status values, which are based on the End of Firmware Maintenance date, and that an upgrade can be rescheduled one month at a time.
- **Rapid:** "Perform the upgrade now" on every affected network; the advisory's workaround; emergency change for MX and other internet-facing devices; ISM internet-facing clause.
- **Changes:** "Pre-approve an emergency change for exploited flaws on MX and other internet-facing devices. 48 hours." → folded into item 2.
- **Sources added:** ISM.

## cisco-nexus-standalone.md
- **Platform:** Nexus Dashboard (Manage > Fabric Software). Evidence: https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-your-fabric-software.html, which covers:
  - the image repository and update groups;
  - stage and validate before the window, and ISSU;
  - N9K version status against the recommended release.

  No general licence is stated; the page names Premier only for fabric agent packages in monitor mode. Licence omitted.
- **Rapid:** stage and validate ahead, then install by update group with ISSU; Live Protect shields (no reboot); emergency change, keeping the E8 figures.
- **Changes:**
  - "Nexus Dashboard-managed: stage and upgrade in groups. Manage > Fabric Software: Images, Update groups …" → merged into item 1.
  - "Pre-approve an emergency change …" → folded into item 2.
  - The vPC item now carries the Network firmware link that used to sit on the merged item.
- **Sources added:** ISM.

## cisco-nexus-dashboard.md
- **Platform:** Nexus Dashboard itself, kept current through Admin > System Software, then used to patch the fabrics (Manage > Fabric Software). Evidence: https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/deployment/43x/cisco-nexus-dashboard-deployment-guide-43x/m-upgrading-411-nd-cluster-to-this-release.html. It confirms:
  - Admin > System Software, then Add Image (local, HTTP or SFTP/SCP);
  - the pre-upgrade validation script;
  - a backup is required: the upgrade won't proceed if the last backup failed;
  - the upgrade takes 60 minutes or more, with the GUI unavailable.
- **Rapid:** pre-add the image and run validation; stage and validate fabric images, with ISSU; Live Protect on managed-mode fabrics; emergency change.
- **Changes:** "Pre-approve an emergency change for exploited flaws." → folded into item 2.
- **Sources added:** ND 4.3.x upgrade chapter, ISM.

## cisco-ucs.md
- **Platform:** Cisco Intersight (Essentials tier or higher).
  - https://www.cisco.com/c/en/us/products/collateral/computing/hybrid-cloud-operations/intersight-licensing-aag.html shows "Automate firmware updates and BIOS settings" ticked for both Essentials and Advantage.
  - https://www.cisco.com/c/en/us/support/docs/servers-unified-computing/unified-computing-system/217433-upgrade-infrastructure-and-server-firmwa.html covers:
    - Actions > Upgrade Firmware, with reboot now or acknowledge later;
    - tracking under Requests;
    - for a fabric interconnect upgrade, every server must be at Essentials or higher.
  - The alternative, UCS Manager Firmware Auto Install, comes from the existing verified item.
- **Rapid:** one-action push from Intersight; reboots acknowledged in the change; fabric interconnects reboot one at a time; the advisory's workaround; emergency change.
- **Changes:**
  - "Patch CIMC first … Update CIMC, BIOS and firmware through Intersight. Critical CIMC flaws …" → the sentence "Update CIMC, BIOS and firmware through Intersight." moved to item 1.
  - "Upgrade servers in bulk from Intersight. Operate > Servers > select > Upgrade Firmware (similar servers only); reboot only in the window." → merged into item 1. It duplicated the platform item.
  - The Network firmware link moved to the "UCS Manager: upgrade the subordinate fabric interconnect first" item.
  - "Pre-approve an emergency change for exploited flaws." → folded into item 2.
- **Sources added:** Intersight Licensing At a Glance, Cisco doc 217433, ISM.

## cisco-firewall.md
- **Platform:** Firewall Management Center, or Security Cloud Control (cloud-delivered FMC).
  - FTD upgrades go through Administration > Upgrades & updates > Product Upgrades, with packages downloaded from Cisco. Source: the existing Upgrade Guide 10.0 Planning and Upgrade Threat Defense pages.
  - "the Security Cloud Control Firewall Management operations team deploys and maintains" and updates the cloud-delivered FMC: https://docs.manage.security.cisco.com/cdfmc/c-introduction-to-cloud-delivered-firewall-management-center.html
  - ASA bulk upgrade through Security Cloud Control (up to 50 per job, now or scheduled): https://docs.manage.security.cisco.com/t_bulk-asa-and-asdm-upgrade.html
- **Rapid:**
  - "Prepare for upgrade" copies packages and checks readiness outside the window. Source: the Upgrade Threat Defense page.
  - Upgrades always run on a standby or data node.
  - The advisory's workaround.
  - Daily intrusion rule updates under Administration > Upgrades & updates > Content Updates > Rule Updates. Source: https://docs.manage.security.cisco.com/cdfmc/t_schedule-intrusion-rule-updates.html, which says initial configuration creates a daily schedule.
  - Emergency change, plus the ISM internet-facing clause.
- **Changes:**
  - "**HA pairs and clusters: keep traffic flowing.** The wizard upgrades the standby first; clusters always upgrade a standby or data node." → "**HA pairs and clusters: upgrade one unit at a time.** … Snort restarts on the first deploy after an upgrade, briefly interrupting traffic." The Upgrade Threat Defense page says "Devices can stop passing traffic during the upgrade" and that the Snort restart interrupts traffic even on HA and clustered devices, so "keep traffic flowing" overstated it.
  - "Pre-approve an emergency change for exploited flaws on internet-facing firewalls. 48 hours." → folded into item 2.
- **Sources added:** cdFMC overview, SCC bulk ASA upgrade, Schedule Intrusion Rule Updates, ISM.

## cisco-remote-access-vpn.md
- **Platform:** headends on FMC (FTD) or Security Cloud Control (ASA bulk upgrade), plus one Secure Client deployment method. Evidence: https://www.cisco.com/c/en/us/support/docs/security/umbrella/224874-how-to-keep-the-cisco-secure-client-up.html lists:
  - the headend Web Deployment method: clients update at their next VPN connection;
  - "Cloud deployment of the CSC can also be managed by using Cisco Security Cloud Control";
  - "Most companies prefer to manage updates … through their own device management platform."

  https://www.cisco.com/c/en/us/td/docs/security/scc-platform/security-cloud-control-plat-svc/platform_svcs.html confirms that Secure Client Cloud Management can "centrally monitor, deploy, and configure Cisco Secure Client".
- **Rapid:** Prepare for upgrade; HA standby first; the advisory's workaround, the control-plane ACL and unused VPN services disabled; emergency change; ISM internet-facing clause.
- **Changes:**
  - "Keep Cisco Secure Client current on every endpoint. Update it with the headend." → merged into item 1.
  - "Pre-approve an emergency change: headends are internet-facing. 48 hours." → folded into item 2.
- **Sources added:** doc 224874, SCC platform services, SCC bulk ASA upgrade, ISM.

## cisco-email-gateway.md
- **Platform:** Secure Email Cloud Gateway, or clustered on-premises gateways.
  - From https://docs.ces.cisco.com/docs/ces-upgrades:
    - automatic upgrades about 2 months after an AsyncOS release;
    - customers notified 4–6 weeks prior, with status.ces.cisco.com for alerts;
    - an ad-hoc upgrade can be requested through a TAC case.
  - On-premises: clustered gateways "must all use the exact same AsyncOS version and build", and each one is upgraded individually (Cisco doc 118266, already a source).
  - The SMA 16.5 Introduction says "The Secure Email and Web Manager appliance is not involved in centralized email management", and its centralised upgrade covers only web appliances.
- **Rapid:** the advisory's workaround and compromise checks, then a per-machine cluster upgrade; a TAC case for the Cloud Gateway fixed release; emergency change; ISM internet-facing clause.
- **Changes:** "Pre-approve an emergency change: gateways are internet-facing. 48 hours." → folded into item 2.
- **Sources added:** CES upgrades, CES notification types, SMA 16.5 Introduction, ISM.

## cisco-web-appliance.md
- **Platform:** Secure Email and Web Manager Centralized Upgrade. Evidence: https://www.cisco.com/c/en/us/td/docs/security/security_management/sma/sma16-5/user_guide/b_sma_admin_guide_16_5/b_SMA_Admin_Guide_12_0_chapter_010111.html. It confirms:
  - Management Appliance > Centralized Services > Centralized Upgrade Manager;
  - the per-appliance Centralized Upgrades setting;
  - Web > Utilities > Centralized Upgrade, with the Download, Download and Install, and Install wizards and a config backup;
  - "The correct feature key must be installed";
  - "Each WSA will be restarted upon completion of the installation."
- **Rapid:** download ahead (Download Wizard, or Download only on the appliance), then install in the change; the advisory's workaround; emergency change.
- **Changes:** "Pre-approve an emergency change for exploited flaws." → folded into item 2.
- **Sources added:** SMA 16.5 "Managing Web Security Appliances", ISM.

## cisco-unified-cm.md
- **Platform:** the application-native cluster upgrade, run from the publisher, instead of Prime Collaboration Deployment.
  - https://www.cisco.com/c/en/us/td/docs/voice_ip_comm/cucm/upgrade/15/cucm_b_upgrade-and-migration-guide_15/cucm_m_upgrade-tasks.html covers:
    - Software Upgrades > Cluster Software Location, with "Apply to All Nodes", which needs all nodes on 14SU2 or later;
    - Software Upgrades > Install/Upgrade Cluster, or `utils system upgrade cluster`, from a minimum pre-upgrade release of 12.5(1);
    - Restart/Switch-Version Cluster for the reboot order.
  - The PCD end-of-life notice, https://www.cisco.com/c/en/us/products/collateral/unified-communications/unified-communications-manager-callmanager/prime-collaboration-deployment-eol.html, says:
    - EoL announced 30 Oct 2026, and end of software maintenance is 30 Oct 2026;
    - last date of support is 11 Oct 2027;
    - "The last release of PCD will be 15 SU5";
    - "PCD Upgrade / Switch Version / Restart tasks are replaced by application-native features … cluster software location, cluster upgrade, cluster restart and cluster switch version."
- **Rapid:** install to the inactive partition ahead, then switch versions cluster-wide in the change; the advisory's workaround; emergency change.
- **Changes:**
  - "Install to the inactive partition; switch versions in the window. … See [Patch and config automation](patch-automation.html)." → the link was dropped from this line because item 1 now carries it. The rest is unchanged.
  - "Pre-approve an emergency change for exploited flaws." → folded into item 2.
- **Sources added:** Upgrade and Migration Guide 15 (Upgrade Tasks), PCD EoL notice, ISM.

## cisco-dedicated-instance.md
- **Platform:** Webex Control Hub for what Cisco patches, and the customer's own tooling for what they own. Evidence: https://help.webex.com/en-us/article/ntqlhe1/Partner-operations-guide. It confirms:
  - Cisco initiates the UC application upgrades;
  - maintenance notices come through the Control Hub "Maintenance and Outages" alert type;
  - device firmware COPs are requested by Control Hub service request: "Cisco will only upload the file to the SFTP sever", and the partner installs them.

  Webex App update controls (URL above) cover the app. Linked IOS XE gateways use Catalyst Center SWIM (SWIM chapter).
- **Rapid:** from the same guide, Cisco "can undertake emergency changes immediately, or at the next available maintenance window", and in a "severe security vulnerability fix" scenario the window can't be changed. Linked on-premises gateways and Expressways: stage the fix, then the emergency change.
- **Changes:** "Patch linked on-premises gateways and Expressways on the Essential Eight clock. Internet-facing: 48 hours. … See [Network firmware and appliance updates]" → folded into item 2, keeping the E8 figure and both links. I re-checked "Respond to Cisco upgrade notices within 2–3 days" and the reschedule-once rule on the live page; both are still correct.
- **Sources added:** Webex App update controls, SWIM chapter, ISM.

## cisco-video-devices.md
- **Platform:** Webex Control Hub software channels. Evidence: https://help.webex.com/en-us/article/idba5c/RoomOS-software-upgrades. It confirms:
  - automatic upgrades by default, on the Stable channel;
  - devices check every 15 minutes;
  - Devices > Software shows the channels, device counts and schedule;
  - "Cisco may … apply critical patches without advance notice";
  - with Advanced Software Upgrade, a pinned release can install immediately when the device is online and idle.

  https://help.webex.com/en-us/cy2l2z/Webex-Edge-for-Devices confirms `Webex CloudUpgrades Mode` On, which is off by default.
- **Rapid:** Cisco's critical patches; pin and install immediately; emergency change for on-premises devices without cloud upgrades.
- **Changes:**
  - "Register devices to Control Hub for automatic updates." → merged into item 1.
  - "On-premises devices: turn on cloud upgrades. Webex Edge for Devices: `Webex CloudUpgrades Mode: On`. See [Network firmware …]" → merged into item 1. It was an exact overlap.
  - "**Upgrade on-premises-registered devices every quarter.** They don't update themselves." → "**Upgrade on-premises devices without cloud upgrades on a set schedule.** They don't update themselves; set and record a target. See [Network firmware and appliance updates](patch-network-firmware.html)." There were two reasons. No cited source sets "quarterly" (STYLE.md: use timeframes only from a source; otherwise "set and record a target"). And with cloud upgrades turned on, on-premises devices do update themselves.
- **Sources added:** ISM.

## cisco-calling-edge.md
- **Platform:** Catalyst Center SWIM for CUBE and Local Gateway routers (SWIM supports Routers; SWIM chapter). Control Hub Managed gateways is at Services > PSTN & Routing > Gateway configurations > Manage Gateways (https://help.webex.com/en-us/article/xftgfc). It monitors and manages enrolled gateways, but the article describes no IOS XE image upgrade; its image steps are manual on bootflash. For Expressway, the item points to the existing per-peer cluster upgrade.
- **Rapid:** SWIM pre-distribution to CUBE and Local Gateways; Expressway peer-by-peer upgrade in maintenance mode; the advisory's workaround; emergency change; ISM internet-facing clause.
- **Changes:** "Pre-approve an emergency change: Expressway-E, CUBE and Local Gateways are internet-facing. 48 hours." → folded into item 2.
- **Sources added:** SWIM chapter, Managed gateways, ISM.

## cisco-webex-calling.md
- **Platform:** Webex Control Hub update controls.
  - Webex App options per the Webex App update controls page above.
  - Phones: per-device channel, or bulk through Devices > select up to 1,000 > Edit (https://help.webex.com/en-us/article/db4xxl/MPP-Software-upgrade-channels).
  - Local Gateway routers: Catalyst Center SWIM.
- **Rapid:**
  - Cisco's critical Webex App patches override deferrals.
  - A single phone moved to a channel updates "in a few minutes", while bulk changes install "in nightly maintenance period" (MPP channels page).
  - VDI and Local Gateway: emergency change.
- **Changes:**
  - "**Control Webex App desktop updates; never fall past end of life.** Organization Settings: Recurring software updates for Webex app (Latest: defer up to 4 weeks). Cisco sets a new minimum version every four months." → the control part merged into item 1 with the current option names ("Automatic updates (Controlled by Cisco)" / "Custom scheduled updates with deferrals"). The rest became "**Never let Webex App desktop fall past end of life.** Cisco sets a new minimum version every four months."
  - "Patch Local Gateway IOS XE on the Essential Eight clock. Internet-facing: 48 hours. …" → folded into item 2, keeping both links.
- **Sources added:** SWIM chapter, ISM.

## cisco-contact-center.md
- **Platform:** Webex Control Hub update controls for Webex App, plus the customer's endpoint management tool for agent browsers (Webex App update controls page). Agent Desktop runs in a browser, and Cisco offers no browser-patching platform.
- **Rapid:** Cisco's immediate critical Webex App patches; browser fixes pushed through endpoint management with a forced restart; emergency change, keeping the E8 browser figures.
- **Changes:**
  - "**Agent Desktop: latest stable Chrome, Edge or Firefox only.** Manage browser updates centrally. See [Patch and config automation](patch-automation.html)." → the central-management part moved to item 1, leaving "**Agent Desktop: latest stable Chrome, Edge or Firefox only.**"
  - "**Webex App for agents: recurring updates.** Organization Settings: Recurring software updates for Webex app." → merged into item 1 with the current option names.
  - "Pre-approve an emergency change for exploited browser flaws. Web browsers: 2 weeks (48 hours at ML3)." → folded into item 2.
- **Sources added:** ISM.

---

## Uncertain or left for a decision
1. **Expressway has no documented central upgrade platform.** Control Hub's Hybrid Services automatic upgrades (https://help.webex.com/en-us/nhhoxf6) apply to "hybrid resources". The page doesn't say whether that includes Expressway software or only connectors, so I didn't claim it. Expressway stays per-peer.
2. **Cluster upgrade for Unity Connection.** The Release 15 upgrade guide covers Unified CM and IM and Presence. I didn't confirm that Unity Connection has the same Install/Upgrade Cluster feature, so item 1 doesn't name it.
3. **The Content Updates > Rule Updates menu path** was confirmed on the cloud-delivered FMC docs. The on-premises FMC 10.0 path wasn't fetched, though Product Upgrades uses the same "Administration > Upgrades & updates" root in the 10.0 upgrade guide.
4. **Snort rules as an interim mitigation for Cisco flaws:** not claimed. The Cisco Security Vulnerability Policy doesn't mention them; only daily intrusion rule updates (a documented default) are cited.
5. **Licences.**
   - Catalyst Center SWIM: none stated on the SWIM page, so omitted.
   - Nexus Dashboard Fabric Software: none stated, so omitted.
   - Meraki: none needed.
   - Intersight: Essentials or higher, which is confirmed.
6. **Old Webex App label.** "Recurring software updates for Webex app" (the old label on the Contact Center and Webex Calling pages) doesn't appear in the current update-controls article, so I replaced it with the current option names.
7. **Controls in Patch that belong in other groups.** These stay where they are because only Patch was in scope. Consider moving them later:
   - Firewall: "Subscribe the firewall team to Cisco PSIRT alerts" (Prioritise).
   - Web: "Subscribe … PSIRT alerts" and "Turn on AsyncOS upgrade notifications" (Prioritise).
   - Remote access VPN: "Hide the connection profile list" and "ASA 9.17+; disable VPN services" (Harden).
   - Video: "Remove unknown macros …" and "Factory reset …" (Harden).
8. **Item length.** Items 1 and 2 run to about 400–650 characters. Trim if the page layout suffers.
9. **Build not run, per instructions.** New links use existing pages only (patch-automation.html, patch-network-firmware.html, framework.html#e8, cisco-*.html).
