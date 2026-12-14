# Patch platform and rapid-response controls on the Palo Alto pages (2026-12-15)

Scope: the `## Patch` checklist and the `::: sources` block in all 7 `guide/content/products/paloalto-*.md` files. I didn't touch any other group, and I didn't run build.py.

Each Patch group now opens with two items:
1. A platform control: "Patch from a central platform: …".
2. A rapid-response control: "Patch exploited flaws in hours, not weeks." The coordinator added this requirement mid-task.

The rest of each group is process controls.

Every page also gets the ISM in its sources: [ASD: ISM (December 2026), Guidelines for system management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management).

## Shared evidence

- **ISM timeframes:** I downloaded the page above and read ISM-2183 to ISM-2190 (all "Updated: Dec-26"):
  - ISM-2183: exploitation against the organisation detected or reasonably suspected → temporary mitigation within one hour, permanent remediation within 24 hours.
  - ISM-2185: a working exploit for online services, internet-facing servers, internet-facing network devices or high-risk applications → 4 hours and 24 hours.
  - ISM-2187: a critical flaw with no known working exploit on those assets → 4 hours and 48 hours.
  - ISM-2189: a non-critical flaw with no known working exploit on those assets → 7 days.
  - The item text "when exploited" means ISM-2183's "against an organisation, detected or reasonably suspected".
  - I added the 4 h/24 h clause only on pages for internet-facing devices: NGFW, Panorama, GlobalProtect and Prisma SD-WAN.
- **Threat IDs as interim mitigation:** https://security.paloaltonetworks.com/CVE-2024-3400 gives "Threat IDs 95187, 95189, and 95191 (available in Applications and Threats content version 8836-8695 and later)". https://security.paloaltonetworks.com/CVE-2024-0012 has the same pattern. Both advisories name the **Threat Prevention** subscription, not Advanced Threat Prevention, so the items say "Threat Prevention subscription".
- **Disabling telemetry is NOT used as an example.** CVE-2024-3400 now says: "Disabling device telemetry is no longer an effective mitigation." I used the 2026 GlobalProtect advisory's workaround style instead. https://security.paloaltonetworks.com/CVE-2026-0257 says to disable Authentication Override in the portal and gateway config. The item text reads "turning off the affected portal or gateway option".
- **Hotfix (-h) builds:** advisories list fixed versions as -h builds, e.g. "12.1.4-h6" in CVE-2026-0257 and "11.1.2-h3" in CVE-2024-3400.
- **Pre-staging software:** PAN-OS 11.0 removed "Upload Only to Device (Do Not Install)" from Panorama; "This functionality is now replaced by the Validate option". Source: https://docs.paloaltonetworks.com/pan-os/11-0/pan-os-release-notes/changes-to-default-behavior/changes-to-default-behavior-in-pan-os-11-0. Strata Cloud Manager schedules offer Download only.
- **Essential Eight left as is:** framework.md says the E8 (Nov 2023) is unchanged, so existing E8 tags stay on the non-emergency lines.

## paloalto-ngfw.md

**Platform item.**
- Text: "Patch from a central platform: deploy Panorama (device management licence) or Strata Cloud Manager (Essentials or Pro)."
- Evidence:
  - Panorama "can manage licenses, software updates, and content updates on firewalls and Dedicated Log Collectors": https://docs.paloaltonetworks.com/panorama/administration/manage-licenses-and-updates
  - "The firewall device management license enforces the maximum number of firewalls that Panorama can manage": https://docs.paloaltonetworks.com/panorama/getting-started/set-up-panorama/register-panorama-and-install-licenses
  - Strata Cloud Manager: Software Update Grouping Rules and Schedules, plus Dynamic Update schedules "at the snippet, folder, or firewall level"; products SCM Essentials and SCM Pro: https://docs.paloaltonetworks.com/ngfw/getting-started/manage-your-ngfws/upgrade-cloud-managed-ngfws
  - Generate Upgrade Recommendations (SCM Essentials, AIOps for NGFW Premium or SCM Pro): https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/pan-os-cve

**Rapid item.** It folds in two existing lines:
- "Patch exploited flaws on internet-facing firewalls within 48 hours…" (its KEV clause)
- "Pre-approve an emergency change for exploited flaws on internet-facing firewalls (E8: 48 hours)…" (including the 12.1.4+ Include Patch detail)

**Other changes:**
1. **Remaining timeframes.**
   - Before: "Patch exploited flaws on internet-facing firewalls within 48 hours; other flaws on them within two weeks."
   - After: "Patch other flaws on internet-facing firewalls within two weeks (E8: patch operating systems). The ISM is tighter: critical flaws within 48 hours (mitigate within 4 hours), others within 7 days." (ISM-2187, ISM-2189)
2. **EoL line made precise.**
   - Before: "11.1 and 11.2 on 31 Aug 2027. 12.1 supported to 28 Aug 2029"
   - After: "11.1 and 11.2 standard support ends May 2027, extended support 31 Aug 2027. 12.1 extended support to 28 Aug 2029"
   - Evidence: the EoL Summary (11.1 standard 3 May 2027 and 11.2 standard 2 May 2027; 12.1 standard 28 Aug 2028, extended 28 Aug 2029). The other dates and the hardware line were re-checked and are correct.
3. **Content updates line: duplicate removed.**
   - Before: "Schedule content updates and subscribe to advisories. … Subscribe to advisory and software update emails on the Customer Support Portal."
   - After: "Schedule content updates and check they install. `Device > Dynamic Updates` per firewall, or `Panorama > Device Deployment > Dynamic Updates > Schedules`…"
   - Reason: the subscription is already in Prioritise (prior human check 2).
4. **SCM path fixed (resolves prior human check 3).**
   - Before: `Configuration > NGFW and Prisma Access Setup > Software Update`
   - After: `Configuration > NGFW and Prisma Access > Setup` > Software Update, with one grouping rule and schedule per stage.
   - Evidence: the raw HTML of the cloud-managed upgrade page has three separate `uicontrol` spans (Configuration / NGFW and Prisma Access / Setup), then the cascades "Software Update > Software Update Grouping Rules" and "Software Update > Schedules".
5. **Sources added:**
   - ISM
   - Panorama: Manage Licenses and Updates
   - Register Panorama and Install Licenses
   - Changes to Default Behavior in PAN-OS 11.0
   - CVE-2024-3400

## paloalto-panorama.md

**Platform item.**
- Text: "Patch from a central platform: update Panorama from its own console and track it in Strata Cloud Manager (Panorama support licence; Strata Cloud Manager Essentials or Pro, or AIOps for NGFW Premium)."
- Evidence:
  - "The support license enables Panorama software updates and dynamic content updates": the register-panorama page above.
  - `Panorama > Dynamic Updates`, then `Panorama > Software`; Schedule with Download And Install (Best Practice); "Panorama does not synchronize content update schedules across HA peers": https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/install-content-and-software-updates-for-panorama/install-updates-for-panorama-with-internet-connection
  - HA: passive peer first, suspend the active peer, same release and Applications database: https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/install-content-and-software-updates-for-panorama/install-updates-for-panorama-with-ha-configuration
  - PAN-OS CVEs covers "all firewalls and Panorama onboarded to your tenant": the pan-os-cve page.

**Rapid item.**
- It folds in "Patch Panorama as fast as the firewalls" ("same fixes on the same clock as the firewalls").
- I dropped the "exploited 2026 management interface and SAML flaws" wording: it's a dated claim, and current-threats carries it.
- "Install a PAN-OS Software Patch" (Install/Revert) is listed as a child of the Panorama updates page.

**Other changes:**
1. **Upgrade-order line.**
   - Before: "Upgrade Panorama first, then Log Collectors, then firewalls. Panorama HA: upgrade the passive peer, suspend the primary… Firewalls in stages by device group…"
   - After: "Upgrade Panorama first, then Log Collectors, then firewalls in stages by device group. Panorama must be on the target release (or later) before the devices it manages. Keep Panorama, Log Collectors and firewalls on the same content release…"
   - Reason: the HA detail moved to the platform item.
   - Evidence: "you must first upgrade Panorama to that (or a later) release" and "highly recommends that Panorama, Log Collectors, and all managed firewalls run the same content release version" (internet-connection page).
2. **Hardware line re-checked:** correct (M-500 EoL 28 Feb 2025; M-200 and M-600 15 Feb 2029, last 11.2).
3. **Sources added:**
   - ISM
   - Register Panorama and Install Licenses
   - Install Content and Software Updates for Panorama
   - Upgrade Panorama with an Internet Connection
   - Install a PAN-OS Software Patch

## paloalto-globalprotect.md

**Platform item.**
- Text: "Patch from a central platform: deploy app upgrades from the GlobalProtect portal, and portal and gateway upgrades from Panorama or Strata Cloud Manager."
- Evidence:
  - Methods, per the page: direct portal download, web server hosting ("to reduce the load on the firewall"), Msiexec, Active Directory group policy, MDM, App Store and Google Play: https://docs.paloaltonetworks.com/globalprotect/administration/globalprotect-apps/deploy-the-globalprotect-app-software
  - `Device > GlobalProtect Client` and the Allow User to Upgrade GlobalProtect App options were verified earlier today; see verify-framework-paloalto.md.

**Rapid item.** It folds in three lines:
- "Patch critical or exploited GlobalProtect flaws within 48 hours." (E8 tag dropped)
- "Can't patch yet? Apply the advisory's workarounds and Threat IDs. Threat Prevention signatures are a stopgap, not a fix."
- "Pre-approve an emergency change for portal and gateway firewalls (E8: 48 hours)…" (HA one peer at a time)

**Other changes:**
1. **Duplicates merged.** "Auto-upgrade the app after a pilot (Allow Transparently)" and "Pilot app upgrades by user group" became one line:
   - "Pilot app upgrades by user group, then upgrade everyone transparently. … DEFAULT = Disallow until the pilot passes, then Allow Transparently."
2. **App EoL line re-checked:** correct (6.0/6.1 31 Dec 2025, with exceptions to 31 Dec 2026; 6.2 30 Jun 2027).
3. **Sources added:**
   - ISM
   - Deploy the GlobalProtect App Software
   - Upgrade Firewalls When Panorama Is Internet-Connected

## paloalto-prisma-access.md

**Platform item.**
- Text: "Patch from a central platform: deploy Strata Cloud Manager to manage Prisma Access upgrades (Prisma Access licence)."
- Evidence:
  - `Configuration > Prisma Access Upgrades`, Preferred Prisma Access Locations and Preferred time; "What Do I Need?" lists the Prisma Access license: https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/use-the-prisma-access-app-to-get-upgrade-alerts-and-updates
  - Active app version: SCM `Configuration > NGFW and Prisma Access`, scope Prisma Access > Mobile Users, then GlobalProtect Setup > GlobalProtect App > Global App Settings > General. Panorama: `Panorama > Cloud Services > Configuration > Service Setup` > Activate new GlobalProtect App version. Source: https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-mobile-users/mobile-users-globalprotect/globalprotect-app-upgrades/select-the-active-globalprotect-app-version-for-prisma-access
  - Upgrade GlobalProtect App options, and the `pan-gp-client.s3.dualstack.us-west-2.amazonaws.com` custom URL category needed for Allow Transparently: https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-mobile-users/mobile-users-globalprotect/globalprotect-app-upgrades/allow-users-to-upgrade-the-globalprotect-app

**Rapid item.**
- It folds in "Let urgent security upgrades go ahead. CVE/PSIRT fixes: aim of 48 hours' notice, sometimes less. Exceptions via your account representative leave you exposed."
- Evidence: the dataplane page says "If the fix is for a CVE or PSIRT issue, it's considered an urgent scheduled upgrade"; "every effort to give you 48 hours' notice"; exceptions are requested via the account representative up to 48 hours before the window. https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/upgrade-your-prisma-access-dataplane

**Other changes:** none. The other lines were re-checked against the dataplane page and the EoL summary (GlobalProtect 6.2 Linux end of engineering 30 Dec 2026).

**Sources added:**
- ISM
- Select the Active GlobalProtect App Version for Prisma Access
- Allow Users to Upgrade the GlobalProtect App

## paloalto-prisma-sdwan.md

**Platform item.**
- Text: "Patch from a central platform: deploy ION software upgrades from Strata Cloud Manager (Prisma SD-WAN)."
- Evidence:
  - "Palo Alto Networks manages controller updates"; "Palo Alto Networks does not upgrade your ION devices automatically"; ION Software Release Guidelines on Live Community; product "Prisma SD-WAN (Managed by Strata Cloud Manager)": https://docs.paloaltonetworks.com/prisma-sd-wan/administration/get-started-with-prisma-sd-wan/prisma-sd-wan-releases-and-upgrades
  - Scheduled download and upgrade jobs, retry, abort and roll back to an older version; "If you provide only the download time, the upgrade does not immediately follow the download": https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/upgrade-ion-device-software
  - Bulk Software Upgrades (up to 50) was verified earlier today.

**Rapid item.** It folds in "Apply urgent fixes quickly. Urgent controller upgrades can carry zero-day fixes…". The page wording confirms "hot fixes or emergency bug fixes for zero-day vulnerabilities" and 48 hours' notice.

**Other changes:**
1. "Upgrade ION software yourself. Never automatic. Follow the ION Software Release Guidelines…" was merged into the platform item.
2. **Batch line trimmed.**
   - Before: "`Configuration > Prisma SD-WAN > ION Devices > Claimed` > Bulk Software Upgrades: up to 50 devices per batch; Configure Schedule to download ahead and upgrade in the window."
   - After: "Bulk Software Upgrades > Configure Schedule: download ahead, upgrade in the window."
   - Reason: the path and the 50-device limit are now in the platform item.
3. **EoL and hardware lines re-checked:** correct (5.6/6.1 30 Jun 2026; 6.4 28 Feb 2027; 6.3 31 Aug 2027; 6.5 15 Feb 2028; ION 7000 1 Feb 2027; ION 1000/2000 1 Feb 2029; ION 3000/9000 1 Aug 2029).
4. **Sources added:** ISM; Upgrade ION Device Software.

## paloalto-cortex-xdr.md

**Platform item.**
- Text: "Patch from a central platform: deploy agent, content and Broker VM upgrades from the Cortex XDR console."
- No licence bracket: nothing beyond the Cortex XDR tenant is needed.
- It rewrites and moves the existing "Turn on Agent Auto-Upgrade…" line, and merges "Keep automatic Broker VM upgrades on".
- Evidence:
  - Agent Auto-Upgrade "disabled by default", scope options, delayed rollout 7 to 45 days, "Content Auto-Update is enabled by default": https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/endpoint-protection/guidelines-for-keeping-cortex-xdr-agents-and-content-updated
  - Auto-upgrade "isn't available for mobile, VDI, or Terminal Server installations"; Android and iOS via Google Play, the App Store or MDM: the Cortex XDR agent upgrade and rollout control page (already in sources).
  - Broker VM Auto Upgrade is on by default ("enabled at Any time for all 7 days of the week"), at `Settings > Configurations > Data Broker > Broker VMs` > right-click > Configure: https://cortex-docs.paloaltonetworks.com/cortex-xdr/configure-cortex-xdr/data-management/broker-vm/manage-broker-vm/edit-broker-vm-configuration
  - This resolves prior human check 6.

**Rapid item.** It folds in two lines:
- "Apply fixed agent releases and content updates from advisories promptly. Some agent fixes ship as content updates."
- "Push emergency agent upgrades from the console (E8: security products, 2 weeks; 48 hours at ML3)…"

The E8 tag was dropped; "Keep every agent on a supported release" keeps its E8 tag.

**Other changes:**
1. **Column name.**
   - Before: "Check the Version column"
   - After: "Check the Agent Version column"
   - Evidence: field name on the manage-endpoints page (prior human check 2).
2. **VDI caveat corrected.**
   - Before: "Not supported for non-persistent VDI and temporary sessions"
   - After: "Not for VDI, Terminal Server or mobile"
   - Evidence: the rollout control page wording.
3. **Sources added:** ISM; Edit Broker VM Configuration.

## paloalto-cortex-cloud.md

**Platform item.**
- Text: "Patch from a central platform: deploy the Cortex Cloud console's upgrade controls for agents, Kubernetes Connectors and Broker VMs."
- It rewrites and moves "Turn on Auto Upgrade for the Kubernetes Connector… Keep Cortex XDR agents on cloud VMs supported…".
- Evidence:
  - Agent auto-upgrade, Upgrade Agent Version (5,000 per action, Action Center), and no VDI or Terminal Server: https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/insights-and-tips-cortex-cloud/endpoint-and-cortex-xdr-agent-management/cortex-xdr-agent-upgrade-and-rollout-control
  - Kubernetes Connector Auto Upgrade and `Data Sources & Integrations > Kubernetes > Kubernetes Connectors`: https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/onboard-and-configure/deployment-steps-and-checklist/onboard-the-kubernetes-connector
  - Broker VM Auto Upgrade (on by default; `Settings > Configurations > Data Broker > Broker VMs`): https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/data-management/broker-vm/manage-broker-vm/edit-broker-vm-configuration

**Rapid item.** New; no existing line covered it. Mechanisms:
- Upgrade Agent Version.
- Kubernetes Connector Latest Available Version (GA), upgraded immediately (Advanced allows "upgraded immediately or … delay").
- Broker VM Auto Upgrade at Any time.

**Other changes:**
1. **Kubernetes Connector staging.**
   - Before: "Advanced for a schedule."
   - After: "Advanced to upgrade immediately or after a set number of days."
   - Evidence: "Define whether to be upgraded immediately or to delay the upgrade by a specified number of days" (onboarding page).
2. **Sources added:** ISM; Edit Broker VM Configuration (Cortex Cloud).

## Uncertain, or left out

1. **Capability link on the Cortex pages.**
   - The template's link is "See [Network firmware and appliance updates](patch-network-firmware.html)". I used it on the five network products.
   - Cortex XDR and Cortex Cloud link to [Patch and config automation](patch-automation.html) instead. The firmware page's front matter is network-oriented, and its product list doesn't include Cortex, so it isn't relevant there.
   - Switch them back if you want the template exactly.
2. **Cortex Cloud outposts.** No live page I fetched describes outpost upgrades, so they're omitted.
3. **Cortex Cloud licence.** The agent, Kubernetes Connector and Broker VM docs sit under "Cortex Cloud Runtime Security", but no page says a licence is required for the upgrade controls. No licence is named.
4. **Panorama licence for pushing firewall updates.**
   - The NGFW item names the device management licence (verified).
   - Firewall-side support licences are needed for updates too, but Panorama "cannot … deploy support subscriptions". I didn't add that detail.
5. **Advanced Threat Prevention.** Advisories name only "Threat Prevention" for Threat IDs, so I didn't claim the items need Advanced Threat Prevention.
6. **"Emergency content update."** No live page uses this term, so the items say "install the Applications and Threats content version it names".
7. **Software pre-staging.** The PAN-OS 11.0 note says Validate replaces "Upload Only to Device", and the 11.1 upgrade page has Validate > Deploy > Download before Install. I didn't confirm that "Deploy" in the Validate dialog copies the image onto each firewall in the 12.x UI.
8. **The Panorama item's "passive peer first so the active one keeps managing".** The doc says the upgraded passive peer is "non-functional" until its peer is upgraded. The active peer keeps managing during that step, but there is a failover when you suspend it.
9. **Not touched.** The Cortex Cloud Prisma Cloud migration, licensed-capacity and automation-rules lines sit in Patch but aren't patching controls. I left them, because moving them would mean editing other groups.
