# Live Protect first in Cisco Patch checklists: write log

Date: 2026-12-15. Request: where Cisco Live Protect can shield a product's devices, make it Patch item 2 ("Shield first, then patch"), ahead of the hours item. build.py not run.

## Support matrix verified (live pages, fetched 2026-12-15)

| Platform | Release | Licence | Deploy from | Status | Source |
|---|---|---|---|---|---|
| C9350, C9550, C9610 Smart Switches | IOS XE 26.2.1+ (new feature in 26.2.1 RN) | Network Essentials | CLI (shield downloaded from CCO, "similar to SMU"); Catalyst Center; Meraki Dashboard | GA in IOS XE 26.2.1 | C9350 26.2.x RN https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/release-notes/c9350-series-smart-switches-release-notes-262x.html ; C9610 26.2.x RN https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/release-notes/c9610-series-smart-switches-release-notes-262x.html ; licence table, CLI delivery: Cisco Live BRKENS-2615 https://www.ciscolive.com/c/dam/r/ciscolive/global-event/docs/2026/pdf/BRKENS-2615.pdf |
| Catalyst 9800 wireless controllers | IOS XE 26.2.1 (listed as new feature) | not stated | Catalyst Center 3.3.1+ (9800 family listed) | — | 9800 26.2.x RN https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/26-2/release-notes/rn-26-2-x-9800.html ; CC user guide below |
| Catalyst Center | 3.3.1 (controlled availability, released 2026-09-09; RN covers only 3.3.1) | no separate Live Protect licence; accept licence + run advisory scan first | Tools > Security Advisories > Live Protect Shields (also homepage tile); ••• > Deploy available; Promote to Enforcing / Revert to Monitoring; Events column (Monitoring/Enforcing events); max 100 devices per deployment; not in air-gap mode; device families C9350, C9550, C9610, 9800 | CA | RN https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/release-notes/cisco-catalyst-center-release-notes-3-3-x.html ; UG https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-3-x/user-guide/cisco-catalyst-center-user-guide-3-3-x/b_cisco_catalyst_center_ug_3_1_x_chapter_01011.html |
| Meraki Dashboard: C9350, C9550 (C9610 not listed) | IOS XE 26.2.1 | included in Essentials (CNS and Meraki co-term) | Cloud Config only; Security > Security Advisories > Live Protect Shields; ••• > Deploy available; Promote to Enforcing; hit counters (up to 15 min); CLI `show platform software live-protect shield` | "this beta"; "released in early access" (Organization > Early Access) | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Live_Protect_Configuration_Guide |
| Meraki Dashboard: Cisco 8000 Series Secure Routers C8200, C8300, C8400, C8500, 16 GB memory | IOS XE 26.2.2 | Essentials in Cisco Secure Router subscription | Cloud Config only | beta / early access | same Meraki guide (NEW since last check) |
| Nexus 9300-FX/FX2/FX3/GX/GX2/H1/H2R (≥24 GB RAM) | NX-OS 10.6(1)F (Monitor only) | NXOS_ESSENTIALS from 10.6(2)F | CLI `feature nxsecure`, `nxsecure policy add/remove`, `nxsecure policy-id <id> enforce|monitor|disable`; API; Nexus Dashboard | GA | Config guide https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus9000/106x/configuration/security/cisco-nexus-9000-series-nx-os-security-configuration-guide-release-106x/m-secure-nx-os-with-live-protect.html |
| N9300 Smart Switches (9324C-SE1U, 9348Y2C6D-SE1U, 9336C-SE1, 9364E-SG2-Q, 9396T12C-SE1, 9396Y12C-SE1), N9408 | 10.6(2)F (Enforce from 10.6(2)F); 9164E-NS4-O 10.6(2n)F; 9348Y12C-SE1 10.6(3)F | Essentials | as above | GA | same config guide; solution overview (N9300/N9200 ≥24 GB, Smart Switches, N9400; Essentials or higher; shields removed after PSIRT-bundle upgrade) https://www.cisco.com/c/en/us/products/collateral/ios-nx-os-software/nx-os-software/solution-overview-nx-os-live-protect.html |
| Nexus 9500, 9800 | — | — | — | **not supported** | config guide |
| Nexus Dashboard 4.3.1 | managed-mode NX-OS fabrics only; ACI not mentioned | not stated | Manage > Device Security > Security advisories (Devices > Actions > Enable Live Protect; Advisories > Actions to deploy; Monitor / Protect); needs telemetry + Intersight or air-gapped advisory metadata upload; auto-clears advisory and removes shield after upgrade; hits: Overview "Hits by status", "Top security advisories by hits", Devices "Total hit count" | GA | https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/device-security-advisories.html |
| Cisco 8000 Series Routers (IOS XR) | — | no extra licence | — | out of scope (no checklist) | https://www.cisco.com/c/en/us/products/collateral/ios-nx-os-software/ios-xr-software/live-protect-ds.html |
| Catalyst SD-WAN Manager (shield for the Manager itself, 20.18.3/20.18.3.1/20.18.4/26.1.2) | — | — | Monitor > Advisories | out of scope (no checklist) | https://www.cisco.com/c/en/us/td/docs/routers/sdwan/live-protect-rn/cisco-sd-wan-live-protect-shield-release-notes.html |
| General: does not replace patching; "Once a permanent software fix is applied, teams should disable or retire the policy"; product list "Coming soon across the Cisco portfolio" | | | | | https://www.cisco.com/site/us/en/about/trust-center/live-protect.html |

No Live Protect support found for: Secure Firewall/ASA/FTD/FMC, Secure Client headends, Email/Web appliances, UCS/Intersight, Unified CM, Webex/Contact Center, video devices, Meraki MX/MR/MS, Catalyst 9200–9600, CLI- or Catalyst Center-managed routers (incl. CUBE / Local Gateway). Searched cisco.com and the Live Protect hub (cisco.com/go/liveprotect lists only Nexus).

## Per-page decision (17 Cisco pages)

| Page | Live Protect item? | Why |
|---|---|---|
| cisco-catalyst-standalone | Yes | C9350/C9550/C9610 |
| cisco-catalyst-meraki | Yes | Cloud Config C9350/C9550 |
| cisco-catalyst-center | Yes | CC 3.3.1+ deploys to Smart Switches and 9800 |
| cisco-nexus-standalone | Yes | NX-OS 10.6(1)F+ |
| cisco-nexus-dashboard | Yes | managed-mode NX-OS fabrics |
| cisco-calling-edge | No | CUBE/Local Gateway routers: router support documented only for Secure Routers in Meraki Cloud Config; nothing says CUBE runs there |
| cisco-webex-calling | No | Local Gateway: same as above |
| cisco-dedicated-instance | No | Cisco-run apps; linked gateways as above |
| cisco-meraki | No | scope is MX/MR/MS; none supported. Secure Routers in Cloud Config are supported but this page doesn't cover them (possible future addition) |
| cisco-firewall, cisco-remote-access-vpn | No | ASA/FTD not supported |
| cisco-email-gateway, cisco-web-appliance, cisco-ucs, cisco-unified-cm, cisco-video-devices, cisco-contact-center | No | not supported |

## Changes per file

### products/cisco-catalyst-standalone.md
- Patch item 2 (new), merged from old item "**Smart Switches: apply shields until patched (Cisco Live Protect).** C9350, C9550, C9610 on IOS XE 26.2.1+ with Network Essentials. Download from software.cisco.com, load on the CLI like an SMU, retire once patched. Check with Cisco for current device support." (removed) →
  "**Shield first, then patch (Cisco Live Protect).** C9350, C9550, C9610 Smart Switches on IOS XE 26.2.1+ with Network Essentials; other Catalyst 9000 and older switches aren't supported; download the shield from software.cisco.com and load it on the CLI like an SMU, or deploy from Catalyst Center 3.3.1+ (Tools > Security Advisories > Live Protect Shields); Monitor then Enforce mode; no reboot; it buys time to patch in the planned window, not instead of patching; retire the shield once the fixed release is installed. Check with Cisco for current device support."
- Hours item: "Smart Switches: a Live Protect shield as the interim mitigation" → "Smart Switches: the Live Protect shield above as the interim mitigation". ISM sentence unchanged.
- Validate, new after "Alert on config changes…": "**Treat shield hits as attack signals (Cisco Live Protect).** Catalyst Center: Tools > Security Advisories > Live Protect Shields, Events column (Monitoring and Enforcing events); CLI: `show platform software live-protect shield` (hit counters); investigate the source."
- Sources added: C9350 and C9610 26.2.x RNs, BRKENS-2615, CC 3.3.x Security advisories, CC 3.3.x RN, Meraki Live Protect guide, Trust Center.

### products/cisco-catalyst-meraki.md
- Patch item 2 (new), merged from old item "**Cloud Config Smart Switches: deploy shields (Cisco Live Protect).** Security > Security Advisories > Live Protect Shields. C9350, C9550 on IOS XE 26.2.1+. Beta, included in Essentials; not available in device config mode. Check with Cisco for current device support." (removed) →
  "**Shield first, then patch (Cisco Live Protect).** Cloud Config C9350 and C9550 Smart Switches on IOS XE 26.2.1+; beta in early access (turn on Security Advisories, below), included in Essentials; not available in device config mode; Security > Security Advisories > Live Protect Shields, ••• > Deploy available; Monitor then Enforce mode (Promote to Enforcing); no reboot; it buys time to patch in the planned window, not instead of patching; retire (deactivate) the shield once the fixed release is installed. Check with Cisco for current device support."
- Hours item: "Cloud Config Smart Switches: Live Protect shields (beta) as the interim mitigation" → "Cloud Config Smart Switches: the Live Protect shield above as the interim mitigation".
- Validate, new: "**Treat shield hits as attack signals (Cisco Live Protect).** Security > Security Advisories > Live Protect Shields: hit counters (up to 15 minutes to appear); CLI: `show platform software live-protect shield`; investigate the source."
- Sources added: C9350 26.2.x RN, Trust Center (Meraki guide already cited).

### products/cisco-catalyst-center.md
- Patch item 2 (new), merged from old item "**3.3.1+: deploy shields (Cisco Live Protect).** Smart Switches and Catalyst 9800 on IOS XE 26.2.1+. 3.3.1 is controlled availability. Check with Cisco for current device support." (removed) →
  "**Shield first, then patch (Cisco Live Protect).** 3.3.1+ (controlled availability) deploys shields to C9350, C9550 and C9610 Smart Switches and Catalyst 9800 controllers on IOS XE 26.2.1+; Tools > Security Advisories > Live Protect Shields, ••• > Deploy available, up to 100 devices per deployment; not in air-gap mode; Monitor then Enforce mode (Promote to Enforcing); no reboot; it buys time to patch in the planned window, not instead of patching; retire (deactivate) the shield once the fixed release is installed. Check with Cisco for current device support."
- Hours item: "3.3.1+: Live Protect shields as the interim mitigation" → "3.3.1+: the Live Protect shield above as the interim mitigation".
- Validate, new after "Review Security Advisories weekly.": "**Treat shield hits as attack signals (Cisco Live Protect).** Tools > Security Advisories > Live Protect Shields, Events column (Monitoring and Enforcing events); investigate the source."
- Sources added: CC 3.3.x Security advisories, CC 3.3.x RN, C9350 and C9610 RNs, 9800 26.2.x RN, Trust Center.

### products/cisco-nexus-standalone.md
- Patch item 2 (new), merged from old item "**Apply shields until patched, where the model supports it (Cisco Live Protect).** Built into NX-OS 10.6(1)F+; from 10.6(2)F it needs an Essentials licence or higher. 10.6(2)F list: N9300 and N9200 fixed switches with 24 GB+ RAM, N9300 Smart Switches, N9400; each shield lists its own models. Deploy from the CLI or API (`nxsecure`) or Nexus Dashboard; no reboot; each shield retires once the fix is installed. Check with Cisco for current device support." (removed) →
  "**Shield first, then patch (Cisco Live Protect).** Built into NX-OS 10.6(1)F+ (Monitor only; Enforce from 10.6(2)F); from 10.6(2)F it needs an Essentials licence or higher. 10.6(2)F list: N9300 and N9200 fixed switches with 24 GB+ RAM, N9300 Smart Switches, N9400; not N9500 or N9800; each shield lists its own models. Deploy from the CLI or API (`feature nxsecure`, `nxsecure policy add <package>`) or Nexus Dashboard; Monitor then Enforce mode (`nxsecure policy-id <policy-id> enforce`); no reboot; it buys time to patch in the planned window, not instead of patching; retire the shield once the fixed release is installed (`nxsecure policy remove <package>`; Nexus Dashboard removes it for you). Check with Cisco for current device support."
- Added facts: 10.6(1)F is Monitor only, Enforce from 10.6(2)F; N9500/N9800 not supported (config guide). "each shield retires once the fix is installed" → explicit retire step: the config guide documents only manual `nxsecure policy remove`; automatic removal is documented for Nexus Dashboard.
- Hours item: "Live Protect shields as the interim mitigation where the model supports it (no reboot)" → "the Live Protect shield above as the interim mitigation where the model supports it" ("no reboot" now on the shield line).
- Validate: existing "Treat shield hits as attack signals" line kept (commands confirmed in config guide).
- Sources added: NX-OS 10.6(x) Live Protect chapter, solution overview, ND 4.3.1 Device security advisories, Trust Center.

### products/cisco-nexus-dashboard.md
- Patch item 2 (new), merged from old item "**Push shields to eligible switches in managed-mode NX-OS fabrics (Cisco Live Protect).** Nexus Dashboard supports Live Protect on fabrics deployed in managed mode only. Needs telemetry, and Intersight connectivity or air-gapped shield upload. ACI-mode support isn't documented. Check with Cisco for current device support." (removed) →
  "**Shield first, then patch (Cisco Live Protect).** Eligible N9000 switches (NX-OS 10.6(1)F+, Essentials licence from 10.6(2)F) in NX-OS fabrics deployed in managed mode only; ACI-mode support isn't documented; needs telemetry, and Intersight connectivity or an air-gapped advisory metadata upload; Manage > Device Security > Security advisories: Devices > Actions > Enable Live Protect, then Advisories > an advisory with shield status Available > Actions to deploy; Monitor then Protect (enforce) mode; no reboot; it buys time to patch in the planned window, not instead of patching; Nexus Dashboard clears the advisory and removes the shield once the fixed release is installed. Check with Cisco for current device support."
- Corrected: "air-gapped shield upload" → "air-gapped advisory metadata upload" (ND 4.3.1 doc: "manual upload of advisory metadata through the air-gapped process").
- Hours item: "Live Protect shields on managed-mode NX-OS fabrics as the interim mitigation" → "the Live Protect shield above as the interim mitigation on managed-mode NX-OS fabrics".
- Validate, new: "**Treat shield hits as attack signals (Cisco Live Protect).** Manage > Device Security > Security advisories: Overview, Hits by status and Top security advisories by hits; Devices, Total hit count; investigate the source."
- Sources added: ND 4.3.1 Device security advisories, NX-OS Live Protect chapter, solution overview, Trust Center.

### topics/patch-network-firmware.md (Do it)
- "…within the hour if exploited against you.** Apply the advisory's workaround or restrict access… (Snort rules on Cisco Secure Firewall). Apply Cisco Live Protect shields where the device supports them; check with Cisco for current device support. Verify…" →
  "…within the hour if exploited against you.** On Cisco devices that [Cisco Live Protect](add-ons-cisco.html#live-protect) supports, shield first, then patch: deploy the shield in Monitor, then Enforce mode, patch in the window it buys, and retire the shield once the fixed release is installed; check with Cisco for current device support. Otherwise apply the advisory's workaround or restrict access… (Snort rules on Cisco Secure Firewall). Verify…"
- Sources added: Trust Center, NX-OS Live Protect chapter (Meraki guide was already there or added).

### add-ons-cisco.md (Live Protect section)
- Summary row "Supported Catalyst and Nexus switches" → "Catalyst Smart Switches, Catalyst 9800 controllers, Cloud Config Secure Routers and supported Nexus switches".
- Intro: added "(Nexus Dashboard removes it for you)" and "On supported devices, shield first, then patch in the planned window."
- Table: Smart Switches row now says CLI delivery from software.cisco.com like an SMU, CC 3.3.1 controlled availability, Meraki only C9350/C9550 Cloud Config (beta, early access, in Essentials). 9800 row: "Listed in the 9800 26.2 release notes" → "Catalyst Center 3.3.1 or later". NEW row: Secure Routers C8200/C8300/C8400/C8500, 16 GB, IOS XE 26.2.2+, Cloud Config, Essentials in Secure Router subscription, Meraki (beta, early access). Nexus row: Monitor only in 10.6(1)F, Enforce and Essentials from 10.6(2)F, ND 4.3.1.
- "Other Catalyst 9000 models … not supported." → adds Nexus 9500/9800 not supported; no documented support for routers outside Meraki Cloud Config (incl. CUBE/Local Gateway), Secure Firewall, ASA, UCS; mentions IOS XR 8000 routers and SD-WAN Manager shields as out of scope.
- Learn more: added Trust Center, NX-OS chapter, ND device security advisories, CC security advisories, C9350/C9610/9800 RNs, BRKENS-2615, IOS XR data sheet, SD-WAN shield RN.

## Uncertain / for review
- **Network Essentials for Smart Switches** and **CLI "like an SMU" delivery** rest on Cisco Live BRKENS-2615 (Cisco-hosted deck). The 26.2.x release notes name no licence or CLI. The deck's CLI commands (`compensating-control …`) are marked "Suggested", so no IOS XE command names are given.
- **`show platform software live-protect shield`** is documented in the Meraki guide for Cloud Config C9350/C9550. I've assumed it also works on CLI-managed Smart Switches (standalone page).
- **C9610**: listed in the C9610 26.2.x RN, the CC 3.3.x user guide and BRKENS-2615. It's not in the Meraki guide's model list, so it's left out of the Meraki page.
- **9800**: licence and models within the family aren't stated. The only documented deploy path is Catalyst Center. No 9800 product page exists.
- **"Retire once the fixed release is installed"**: Catalyst Center and Meraki document deactivation but not auto-removal on upgrade. The wording says to retire (deactivate) manually. Nexus Dashboard auto-removes.
- **Nexus Dashboard mode names** are Monitor / Protect, not Enforce. I've written "Protect (enforce)".
- **ACI**: the NX-OS solution overview says it supports "Cisco NX-OS and Cisco ACI environments", but the ND 4.3.1 doc says managed-mode fabrics only and gives no ACI procedure, so "ACI-mode support isn't documented" stays.
- **Catalyst Center 3.3.2**: an earlier review noted 3.3.2 (27 Oct 2026), but the live 3.3.x RN now shows only 3.3.1 (CA). Kept "3.3.1+ (controlled availability)".
- **Secure Routers in Meraki**: this is new support, but no page covers Meraki-managed Secure Routers, so no product page changed. It might be worth adding to cisco-meraki.md if that page's scope grows.
- **Hours items** still carry "Check with Cisco for current device support." I kept it because the line still mentions Live Protect.
- STYLE.md has an uncommitted change (not mine) that already documents the "Shield first, then patch" convention. I left it untouched.
