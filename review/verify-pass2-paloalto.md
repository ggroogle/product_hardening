# Verification, pass 2 (patch platform and posture): Palo Alto pages

Date: 15 December 2026. Scope: every added or changed checklist line in the 7 `guide/content/products/paloalto-*.md` pages (48 lines, from the diffs in the session scratchpad `pass2-diffs/paloalto-*.diff`), plus the open questions in `write-patch-platform-paloalto.md` and `write-posture-paloalto.md`.

Method: each claim was checked against the live vendor page, fetched today with curl (docs.paloaltonetworks.com, cortex-docs.paloaltonetworks.com as `.md`, security.paloaltonetworks.com) and against the ISM (December 2026). I didn't run build.py. Group order is unchanged, and the sources block is still last on every page.

## Result

- 48 lines checked: 38 correct as written; 10 lines fixed (12 edits); 1 line added to restore a fact lost in a merge.
- The 12 edits:
  - 7 ISM sentences replaced.
  - NGFW: 3 fact fixes, across the platform and "hours" lines.
  - Panorama: 1 licence fix.
  - Cortex Cloud: 1 wording fix.
- Added: 1 restored line on GlobalProtect.
- Out of scope but wrong, not edited: NGFW Prioritise line 28 (see the end of this log).

## Fixes (before → after)

### ISM sentence (all 7 pages, "Patch exploited flaws in hours, not weeks")

- **Before (NGFW, Panorama, GlobalProtect, Prisma SD-WAN):** "ISM: mitigate within 1 hour, remediate within 24 hours when exploited; 4 hours and 24 hours when a working exploit exists for an internet-facing device."
- **Before (Prisma Access, Cortex XDR, Cortex Cloud):** "ISM: mitigate within 1 hour, remediate within 24 hours when exploited."
- **After (all 7):** "ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8))."
- **Why:** this is the site-wide wording. The old "when exploited" text didn't say the 1 h/24 h clock applies only to exploitation detected or suspected against the organisation (ISM-2183). It also left out ISM-2186 (24 h/48 h for other assets). ISM-2185 covers online services, internet-facing servers, network devices and high-risk applications, not only "devices".
- **Evidence:** https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management (ISM-2183, ISM-2185, ISM-2186, all "Updated: Dec-26"). The `framework.html#e8` anchor exists (`## Essential Eight timeframes {#e8}` in framework.md).

### paloalto-ngfw.md, Patch, platform item: licence

- **Before:** "deploy Panorama (device management licence) or Strata Cloud Manager (Essentials or Pro)."
- **After:** "deploy Panorama (device management and support licences) or Strata Cloud Manager (Essentials or Pro)."
- **Why:** both licences are required. Panorama "requires valid licenses that entitle you to manage firewalls and obtain support"; the device management licence only caps the number of managed firewalls. The support licence enables updates. The software patch procedure lists "Device management license" and "Support license" under What Do I Need.
- **Evidence:** https://docs.paloaltonetworks.com/panorama/getting-started/set-up-panorama/register-panorama-and-install-licenses ; https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/deploy-updates-to-firewalls-log-collectors-and-wildfire-appliances-using-panorama/install-a-pan-os-software-patch-panorama-managed-devices

### paloalto-ngfw.md, Patch, platform item: upgrade recommendations

- **Before:** "`Insights > PAN-OS CVEs` generates upgrade recommendations (also with AIOps for NGFW Premium)."
- **After:** "`Insights > PAN-OS CVEs` lists impacted firewalls; Generate Upgrade Recommendations there needs Strata Cloud Manager Pro."
- **Why:**
  - The item's licence bracket says Essentials or Pro, but Upgrade Recommendations is Pro-only. The SCM licence feature table has "Upgrade Recommendations: Essentials No / Essentials + SLS No / Pro Yes", and Software Upgrade Planner is listed as a Pro feature.
  - The PAN-OS CVEs dashboard itself works on Essentials.
  - AIOps for NGFW Premium went end of sale on 8 May 2025, and those licences are being migrated automatically to SCM Pro, so naming it here added nothing.
- **Evidence:** https://docs.paloaltonetworks.com/strata-cloud-manager/activation-and-onboarding/strata-cloud-manager-licenses-and-support (updated 11 Dec 2026) ; https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/pan-os-cve (updated 9 Dec 2026)

### paloalto-ngfw.md, Patch, "hours" item: software patches

- **Before:** "(PAN-OS 12.1.4+: software patches with Include Patch, revertible)"
- **After:** "(PAN-OS 12.1.4+ on Panorama and firewalls: software patches with Include Patch, revertible)"
- **Why:** the requirement is "PAN-OS 12.1.4 or later release (for both Panorama and firewalls)". Hotfix patching needs 12.1.4-h3 or later. Install and Revert, and `Panorama > Device Deployment > Software` > Include Patch, are confirmed.
- **Evidence:** the install-a-pan-os-software-patch-panorama-managed-devices page above.

### paloalto-panorama.md, Patch, platform item: licence

- **Before:** "(Panorama support licence; Strata Cloud Manager Essentials or Pro, or AIOps for NGFW Premium)"
- **After:** "(Panorama support licence; Strata Cloud Manager Essentials or Pro)"
- **Why:** AIOps for NGFW Premium is end of sale (8 May 2025) and is being migrated to SCM Pro. The PAN-OS CVEs dashboard works on Essentials. The support-licence claim is correct: "The support license enables Panorama software updates and dynamic content updates."
- **Evidence:** the licence and register-panorama pages above.

### paloalto-cortex-cloud.md, Validate, re-validate item

- **Before:** "Re-run the Essential Eight or ISM assessment profile and review the Compliance Overview dashboard;"
- **After:** "Review the Essential Eight or ISM assessment profile results and the Compliance Overview dashboard;"
- **Why:** the docs describe no "re-run". An assessment profile "evaluates the compliance posture and generates a report at the optionally defined cadence". The standards catalog includes ACSC Essential Eight (and Levels 1 to 3) and ISM (2026, Latest).
- **Evidence:**
  - https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/compliance/monitor-and-track-compliance-adherence/use-an-assessment-profile-to-run-compliance-checks-on-your-assets
  - https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/compliance/monitor-and-track-compliance-adherence/choose-compliance-standards-from-the-compliance-catalog/standards-catalog

### paloalto-globalprotect.md, Patch: fact lost in a merge, restored

- **Before (pre-pass):** "Patch critical or exploited GlobalProtect flaws within 48 hours. … (E8: patch operating systems)". It was merged into the "hours" item, which covers only exploited flaws, so the critical-flaw timeframe and the E8 tag were lost.
- **After (new line, after the "hours" item):** "Patch other portal and gateway flaws within two weeks, critical ones within 48 hours (E8: patch operating systems). The ISM is tighter: critical flaws within 48 hours (mitigate within 4 hours), others within 7 days. Fixed release from the latest advisory: [Current threats](current-threats-paloalto.html#cybersecurity)."
- **Why:** this mirrors the NGFW line.
  - The E8 timeframe for operating systems of internet-facing network devices is 48 hours when critical or a working exploit exists, otherwise 2 weeks (framework.md table).
  - ISM-2187: critical, no known working exploit, internet-facing → 4 h and 48 h.
  - ISM-2189: non-critical, internet-facing → 7 days.
- **Evidence:** the ISM page above; framework.md `#e8`.

## Verified correct (no change)

| Claim | Evidence |
|---|---|
| SCM Software Update Grouping Rules: `Configuration > NGFW and Prisma Access > Setup`, scope All Firewalls, then Software Update > Software Update Grouping Rules. A firewall can belong to only one rule; schedules are one-time. Dynamic Update schedules work at snippet, folder or firewall level. Needs SCM Essentials or Pro. | https://docs.paloaltonetworks.com/ngfw/getting-started/manage-your-ngfws/upgrade-cloud-managed-ngfws |
| Panorama centrally manages licences, software and content updates on firewalls and Dedicated Log Collectors. Support subscriptions can't be deployed from Panorama. | https://docs.paloaltonetworks.com/panorama/administration/manage-licenses-and-updates |
| Validate and Deploy pre-staging: PAN-OS 11.0 removed "Upload Only to Device (Do Not Install)" and replaced it with Validate. The 11.1 procedure is `Panorama > Device Deployment > Software` > Action > Validate, select firewalls > Deploy > Download, then install. HA: passive or active-secondary peer first, Group HA Peers cleared. | https://docs.paloaltonetworks.com/pan-os/11-0/pan-os-release-notes/changes-to-default-behavior/changes-to-default-behavior-in-pan-os-11-0 ; https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/upgrade-the-firewall-pan-os-from-panorama/upgrade-firewalls-when-panorama-is-internet-connected |
| Panorama self-patching: 12.1.4+, revertible. | https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/install-content-and-software-updates-for-panorama/install-a-pan-os-software-patch-panorama |
| Panorama HA: same release and Applications database on both peers; upgrade the passive peer, then Suspend local Panorama on the active one. Content schedules don't sync across HA peers; Download And Install is best practice. Panorama must be on the target release or later; same content release recommended on all devices. | https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/install-content-and-software-updates-for-panorama/install-updates-for-panorama-with-ha-configuration ; https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/install-content-and-software-updates-for-panorama/install-updates-for-panorama-with-internet-connection |
| `Insights > PAN-OS CVEs` covers "all firewalls and Panorama onboarded to your tenant"; the dashboard needs SCM Essentials. | pan-os-cve page above |
| Threat IDs as a stopgap need the Threat Prevention subscription and an Applications and Threats content version. | https://security.paloaltonetworks.com/CVE-2024-3400 |
| PAN-OS EoL: 11.1 standard support to 3 May 2027 and 11.2 to 2 May 2027; both extended to 31 Aug 2027. 12.1 extended to 28 Aug 2029; 12.2 extended to 30 Jul 2030; 10.2 extended to 31 Mar 2027. | https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary |
| NGFW "other flaws" line: ISM critical 4 h/48 h (ISM-2187), non-critical 7 days (ISM-2189); E8 2 weeks. | ISM page above |
| Zero Trust Posture Center: `Insights > Posture > Zero Trust Posture Center`. Essentials gives best practices with exceptions; Current Impact & Recommendations needs Pro. Config arrives by telemetry daily, via CloudConnector on each Panorama commit, and every 3 minutes for SCM config; CloudConnector 3.0.0 is needed for Panorama. Has a Prisma Access/NGFW filter, five pillars and an industry average. Incidents carry a remediation playbook and the config path. | https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/zero-trust-posture-center (updated 9 Dec 2026) |
| SCM licence table: Best Practices in ZTPC and predefined check exceptions on all tiers; Compliance Center, Policy Optimizer, Config Cleanup, Custom Posture Checks and Custom Configuration Settings are Pro only. Essentials is free with NGFW and Prisma Access. AIOps for NGFW Premium end of sale 8 May 2025. | licence page above |
| Blocking non-compliant commits needs **Pro**: "You need a Strata Cloud Manager Pro tier license to use the block action." Block stops a commit or push in SCM; real-time checks stop the save; on Panorama it stops the commit (not the save to candidate) and needs CloudConnector; it has no effect on the PAN-OS web UI, API or CLI. This answers posture question 1: the Pro labels are right. | https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/manage-incidents/incident-settings-framework/custom-posture-check ; https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/configuration-scm/security-posture/security-posture-settings |
| Built-in checks include GlobalProtect Portal and Gateway, Authentication Profile, SSL/TLS Service Profile, Zone and Device Setup Management Interface. Daily Best Practices report, shareable as a scheduled PDF. Covers Panorama, NGFW and Panorama-managed Prisma Access. | https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/overview/built-in-best-practices |
| Exceptions take a name, a reason and conditions, plus an optional Ticket Number. Compliance Center shows total and expiring exceptions, and Essential Eight is available. Compliance Center needs Pro. | security-posture-settings page above ; https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/compliance-center |
| Posture assessments consider vsys1 only. | https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/security-posture |
| Force Template Values replaces locally overridden values; check overrides first to avoid outages. | https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-commit-operations |
| Config Cleanup and Policy Optimizer: SCM Pro (or AIOps Premium); NGFW and Prisma Access, SCM- or Panorama-managed; CloudConnector 3.0.0. | https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/configuration-scm/security-posture/config-cleanup ; https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/configuration-scm/security-posture/policy-optimizer |
| GlobalProtect app deployment methods: portal, web server ("reduce the load on the firewall"), Msiexec, AD group policy, MDM, App Store and Google Play. | https://docs.paloaltonetworks.com/globalprotect/administration/globalprotect-apps/deploy-the-globalprotect-app-software |
| Prisma Access: `Configuration > Prisma Access Upgrades` (Prisma Access licence). Active app version set via SCM scope Prisma Access > Mobile Users > Global App Settings, or Panorama Service Setup. Allow Transparently needs `pan-gp-client.s3.dualstack.us-west-2.amazonaws.com`. CVE/PSIRT fixes are urgent upgrades with "every effort" at 48 hours' notice; exceptions go via the account representative. | https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/use-the-prisma-access-app-to-get-upgrade-alerts-and-updates ; .../select-the-active-globalprotect-app-version-for-prisma-access ; .../allow-users-to-upgrade-the-globalprotect-app ; https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/upgrade-your-prisma-access-dataplane |
| Prisma SD-WAN: Palo Alto manages controller updates, with 48 hours' notice for urgent zero-day fixes; it doesn't upgrade IONs. Bulk Software Upgrades handles up to 50 devices, with a Download-only type. Retries (three attempts), abort, cancel and rollbacks to older versions. | https://docs.paloaltonetworks.com/prisma-sd-wan/administration/get-started-with-prisma-sd-wan/prisma-sd-wan-releases-and-upgrades ; .../upgrade-ion-device-software ; .../upgrade-ion-device-software/bulk-device-software-upgrade |
| SD-WAN `INC_SDWAN_DEVICESW_INTERFACE_CONFIG_OUTOFSYNC` (Device Toolkit local change; release 6.3.1). SCM notifications go by email, ServiceNow or webhook, immediately. Tenants with no existing incident config ask Support to enable SCM Incidents. Site templates are day-one only, with no FIPS or CloudBlades, ION 5.6.x+; path `Configuration > Prisma SD-WAN > Profiles and Templates > Site Templates`; an existing site as template is recommended. | https://docs.paloaltonetworks.com/prisma-sd-wan/incidents-and-alerts/incident-and-alert-event-codes/event-category-configuration ; .../migrate-to-unified-incidents ; .../uif-notifications ; .../sase-bulk-site-configuration-template ; .../create-a-site-template |
| Cortex XDR agent upgrades: Agent Auto-Upgrade off by default; scope "One release before the latest one"; Delayed rollout 7 to 45 days. Content Auto-Update on by default; content delay up to 30 days. Manual Upgrade Agent Version reaches up to 5,000 endpoints, tracked in the Action Center. Auto-upgrade isn't available for mobile, VDI or Terminal Server. | https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/endpoint-protection/guidelines-for-keeping-cortex-xdr-agents-and-content-updated ; https://cortex-docs.paloaltonetworks.com/cortex-xdr/insights-and-tips-cortex-xdr/endpoint-and-cortex-xdr-agent-management/cortex-xdr-agent-upgrade-and-rollout-control |
| Broker VM Auto Upgrade is on by default ("enabled at Any time for all 7 days"), at `Settings > Configurations > Data Broker > Broker VMs` > Configure. The same in Cortex XDR and Cortex Cloud. | https://cortex-docs.paloaltonetworks.com/cortex-xdr/configure-cortex-xdr/data-management/broker-vm/manage-broker-vm/edit-broker-vm-configuration ; https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/data-management/broker-vm/manage-broker-vm/edit-broker-vm-configuration |
| Cortex XDR risky-profile and agent-status checks: the "Risky Profile Status" wording; Report or Disabled may flag a profile Risky. Partially protected and Unprotected are defined. Audit log types include Policy & Profiles, Prevention Policy Rules and Agent Configuration. | https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/install-and-manage-endpoints/set-up-endpoint-protection/set-up-endpoint-profiles-and-exception-rules/set-up-malware-prevention-profiles ; .../monitor-agent-operational-status ; .../monitor-administrative-activity |
| Cortex Cloud: Kubernetes Connector Auto Upgrade strategies (Latest Available Version (GA), N-1; Advanced: immediately or delay by days); path `Data Sources & Integrations > Kubernetes > Kubernetes Connectors`. Agent auto-upgrade is off by default; not for VDI or Terminal Server. | https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/onboard-and-configure/deployment-steps-and-checklist/onboard-the-kubernetes-connector ; https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/insights-and-tips-cortex-cloud/endpoint-and-cortex-xdr-agent-management/cortex-xdr-agent-upgrade-and-rollout-control |
| Cortex Cloud CSPM: the Cloud Posture Management licence includes CSPM. Assets are periodically rescanned and findings updated. The Default Cloud Posture Security Policy is enabled by default (CIS benchmarks, Palo Alto research). Paths: `Posture Management > Rules & Policies > Policies > Cloud Security` and `… > Rules > Cloud Security`; a disabled rule is suspended. | https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/get-started/understand-license-plans ; .../case-concepts/issues-findings-and-events ; .../cloud-security-rules-and-policies/cloud-security-policies ; .../create-and-manage-cloud-security-policies/create-a-cloud-security-policy ; .../create-and-manage-cloud-security-rules/enable-or-disable-a-rule |

## Vendor recommendation

Each named platform is Palo Alto's own central tool for that job:

- Panorama or SCM for firewall software and content.
- Panorama's own console for Panorama.
- The GlobalProtect portal for the app.
- SCM for Prisma Access and Prisma SD-WAN upgrades.
- The Cortex consoles for agents, connectors and Broker VMs.
- Zero Trust Posture Center for NGFW, Panorama, GlobalProtect and Prisma Access posture. Built-In Best Practices names ZTPC as the best-practice home, and the old AIOps BPA URL redirects to it.
- SCM Incidents for SD-WAN.
- Cortex Cloud CSPM.

**Judgement call (not changed):** Cortex XDR has no dedicated posture product. The drift item names the console's Risky-profile and Operational Status indicators, which is the closest documented mechanism.

## Merges (no fact lost)

All `-` lines were compared with the `+` lines. Facts moved into the platform or "hours" items were kept: KEV first, named approver, pilot and window, HA one peer at a time, Include Patch, the Broker VM advisory, Delayed 7 to 45 days, ION never automatic, the release guidelines, and 48 hours' notice. Exceptions:

- **GlobalProtect:** the "critical within 48 hours" timeframe and the E8 tag were lost. Restored (above).
- **Dropped on purpose, acceptable:**
  - The Panorama "exploited 2026 management interface and SAML flaws" wording; current-threats carries it.
  - The NGFW advisory-subscription sentence; it duplicates Prioritise line 26.
  - The Cortex XDR "E8: security products, 2 weeks; 48 hours at ML3" tag. The `framework.html#e8` table carries it, and the agent line keeps an E8 tag.

## Style

- Every changed line is one line with a bold imperative.
- No CVE numbers appear in item text (CVE IDs appear only in source link titles, as before).
- Australian spelling: "Center" appears only in product names (Zero Trust Posture Center, Compliance Center, Action Center).
- No duplicate items were found within any page.

## Writer questions, answered

**Patch log:**

| # | Question | Answer |
|---|---|---|
| 4 | Panorama licence | Now "device management and support licences" on NGFW. |
| 7 | Validate and Deploy | Confirmed on the 11.1 procedure and the 11.0 release note. |
| 8 | "Passive peer first" | Acceptable. The active peer keeps managing until it is suspended. |
| 1–3, 5, 6, 9 | Other questions | No change needed. |

**Posture log:**

| # | Question | Answer |
|---|---|---|
| 1 | Licence for Block | Pro is confirmed (custom-posture-check page). |
| 2 | Menu path | Posture settings have moved to `Incidents > Settings`; the lines rightly give no path. |
| 3 | Exception expiry | There's no expiry field; the wording is a process control, which is acceptable. |
| 4 | SD-WAN release "6.3.1" | Still ambiguous whether this is the ION or controller release; "release 6.3.1+" left as is. |
| 5 | "Risky" | "may" is in the doc; the manual re-check is appropriate. |
| 6 | Prisma Access licence wording | Essentials is confirmed. |
| 7 | Cortex docs domain | cortex-docs is correct. |

## Out of scope, needs a follow-up (not edited)

**`paloalto-ngfw.md` Prioritise, line 28.** The line reads: "See which firewalls each PAN-OS advisory affects (Strata Cloud Manager Essentials or Pro, or AIOps for NGFW Premium). … select them, Generate Upgrade Recommendations."

Generate Upgrade Recommendations is Pro-only, per the SCM licence table, and AIOps for NGFW Premium is end of sale. Suggested fix: "… (Strata Cloud Manager Essentials or Pro) … select them, Generate Upgrade Recommendations (Pro)."
