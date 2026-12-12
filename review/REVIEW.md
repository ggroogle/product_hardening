# Review: Data#3 Cisco Security Call to Action (Dec 2026)

Reviewed 2026-12-12. Six research agents checked every slide against live Cisco, Meraki, Webex, CISA and NVD sources, and one internal pass checked consistency, gaps and wording.

**Verdict:** The deck is broadly sound. The control structure (patch, lock down, harden, monitor) is right, and most individual controls match Cisco's own hardening guides. But it isn't ready to publish as a customer guide as-is:
- **11 factual errors**, some of which would leave a customer exposed.
- **10 out-of-date statements.**
- **1 disclosure issue (Backup Assure)** that Data#3 needs to decide on.

| Severity | Count | Meaning |
|---|---|---|
| Error | 11 | Wrong; a customer following it would get it wrong |
| Outdated | 10 | Was true; superseded by newer releases, advisories or end-of-life dates |
| Inconsistency | 12 | Two slides disagree |
| Gap | 24 | Significant missing control |
| Unverifiable | 7 | Couldn't confirm from public sources |
| Wording | 43 | Accurate but imprecise, dated, or written for internal readers |

Detail and evidence URLs are in the per-section files:
- [findings-network.md](findings-network.md)
- [findings-datacentre.md](findings-datacentre.md)
- [findings-firewall-vpn.md](findings-firewall-vpn.md)
- [findings-email-web.md](findings-email-web.md)
- [findings-collaboration.md](findings-collaboration.md)
- [findings-products.md](findings-products.md)
- [findings-internal.md](findings-internal.md)

---

## 1. Decisions for Data#3 (can't be settled by research)

1. **Backup Assure disclosure.** Backup Assure isn't a Cisco product. It's made by Backup Assure Pty Ltd (Melbourne), and **Data#3 is listed as its distribution partner**. The deck puts it in every add-on table next to Duo, ISE and Splunk with no label. In a public guide, readers will assume it's Cisco guidance, and some will see a conflict of interest. *Recommendation:* label it as third-party on first use, separate it from the Cisco add-ons, and always give the native Cisco backup option alongside it. Have marketing or legal approve the wording.
2. **Backup Assure claims need vendor confirmation.** The vendor doesn't list **IOS XE switch config backup**, **config diff** or **backup encryption**, yet slides 4, 5, 7 and 8 recommend Backup Assure for all three. Until the vendor confirms them, the guide should recommend native options for those (IOS XE `archive`, Catalyst Center config archive, Catalyst Center backup passphrase).
3. **Dated or evergreen.** Many fixes need specific fixed releases and CVEs, e.g. "AsyncOS 16.5.0-780", "NX-OS 10.6(4)", "IOS XE 17.12.8". *Recommendation:* keep the checklists evergreen ("upgrade to the fixed release in the latest hardening advisory"), and put the specific releases and CVEs on one dated **"Current threats — as at December 2026"** page that you update each quarter.
4. **Control-first or product-first wording.** The deck leads with products ("Duo MFA", "ISE TACACS+"). *Recommendation:* lead with the control and name the Cisco product in brackets, e.g. "Require MFA for every admin login (Cisco Duo)". It reads as guidance rather than a sales pitch, and still works for customers on other tools.
5. **Items to confirm with Cisco or drop:**
   - Live Protect on **Catalyst 9800 controllers**: the two agents disagree. The 9800 26.2.1 release notes list it, but the Live Protect platform tables don't.
   - Live Protect on **ACI-mode fabrics** from Nexus Dashboard: not documented.
   - The **Catalyst Center menu path** for Live Protect: not documented.

## 2. Errors (must fix)

| # | Slide | Deck says | Fact |
|---|---|---|---|
| E1 | 19 | Email gateway: "Run Anti-Spam engine 3.13.3-118" | That only fixes the **December** flaw. The **September and October** exploited flaws each give root access and need **AsyncOS 16.5.0-780 or 15.5.5-014**. 16.0 has no fix. A customer following the slide stays exposed to two KEV-listed root-level flaws. |
| E2 | 7 | "Replace 2960-X, 3650 and 3850 past end of support" | **2960-X is supported to 31 Oct 2027**, and 3850 fiber to 30 Apr 2027. 3650 and 3850 copper are past end of support. The 2960-X also runs IOS, not IOS XE. |
| E3 | 4, 5, 7 | Apply Live Protect on standalone Catalyst switches | Only **C9350/C9550/C9610 Smart Switches on IOS XE 26.2.1+**. Catalyst 9200/9300/9400/9500/9600 aren't supported. |
| E4 | 4, 9 | Deploy Live Protect from Meraki Dashboard on monitored switches | **Early access beta, Cloud Config switches only**. Not available for monitored or device-config switches. |
| E5 | 12, 13, 15 | Live Protect "shields Nexus 9000 switches … deployed from Nexus Dashboard" | Only some N9300/N9200 (≥24 GB RAM), N9300 Smart and N9400 switches, on NX-OS 10.6(1)F+, with an **Essentials licence**. CLI and API also work. ACI fabrics aren't confirmed. |
| E6 | 13 | Hypershield "enforces policy in smart switches and hosts to shield unpatched workloads" | The released product is **L3/L4 segmentation on N9300 Smart Switches only**. No host agent, no workload shielding. |
| E7 | 4, 5, 7 | Backup Assure backs up IOS XE switches and diffs changes | Not listed by the vendor (see decision 2). |
| E8 | 23 | "Alert on bursts of failed logins (syslog 113015)" | 113015 only covers the **local** user database. RADIUS/LDAP/SAML failures are **113005**, and WebVPN group failures are **716039**. |
| E9 | 34 | "Turn off the PC port on desk devices" | No RoomOS setting exists for this. It's a Unified CM setting for **Cisco IP desk phones**. |
| E10 | 32 | Dedicated Instance: "Approve Cisco upgrade windows without delay" | Customers don't approve them. **Cisco sets the windows**, and the partner can reschedule once. |
| E11 | 27, 35 | Expressway: "Block unknown callers **from the PSTN** with call policy" | The direction is reversed. Call policy stops unauthenticated **internet** callers from reaching the PSTN. |

(E1 was graded "gap" by the Email agent. I've raised it to an error because following the slide leaves two root-level exploited flaws unpatched.)

## 3. Outdated (must fix)

| Slide | Deck says | Now |
|---|---|---|
| 19, 22 | "Patch for ArcaneDoor and the 2025 exploited flaws" | 2026 added **5 more exploited firewall CVEs**: 2 ASA/FTD VPN DoS flaws and **3 FMC flaws** (including one used by Interlock ransomware). There is also the **FIRESTARTER** backdoor, which survives patching and needs a reimage. |
| 19, 22 | "Replace ASA 5500-X models past end of support" | **Every** 5500-X model passed its last date of support by 31 Aug 2026. |
| 22, 23 | Source: FTD Hardening Guide **7.6** | Superseded by **10.0** (Dec 2025). There is also an FMC hardening guide 10.0. |
| 23 | "Disable clientless WebVPN" | Removed in ASA 9.17. FTD never had it. |
| 4, 9 | "Monitored switches"; "Dashboard won't patch them" | **Cloud Monitoring for Catalyst ended 31 Mar 2026.** Dashboard can now schedule IOS XE upgrades for device-config switches. |
| 16 | Managing Certificates in Nexus Dashboard **4.2.1** | 4.2.x is now a vulnerable train (Critical advisory, Sep 2026). Upgrade to **4.3.1.175+**. |
| 20 | Email Threat Defense protects Microsoft 365 | The new gateway mode also covers Google Workspace and on-prem Exchange. |
| 34 | RoomOS **11** API guide | RoomOS 26.x. |

## 4. Most important gaps

- **FMC exposure and patching (slide 22):** three FMC flaws were exploited in 2026, all through its web UI, and the deck mentions FMC only for backup.
- **Compromise checks:** Cisco's specific FIRESTARTER and IOS XE integrity checks are missing. Signature checks alone don't detect these implants.
- **Critical 2026 hardening advisories with no fixed-release guidance:**
  - IOS XE (Aug 2026)
  - NX-OS, also covering ACI switches and UCS fabric interconnects (Oct 2026)
  - Nexus Dashboard (Sep 2026)
  - CIMC, CVE-2026-20093 and CVE-2026-20200 (the latter with a public exploit)
- **Email gateway hardware past end of support** (x90 models, Sep 2025), and the earlier exploited **spam quarantine flaw** (CVE-2025-20393).
- **Expressway MRA** hardening (slide 35).
- **Disable the HTTPS web UI, not just HTTP**, on IOS XE (the attack vector for CVE-2023-20198).
- **Guest Shell** on NX-OS.
- **Hardening the security tools themselves** (ISE, Duo admin, Splunk). They end up controlling all admin access.
- **Unity Connection restriction tables** use North American dial patterns by default and must be rewritten for Australia (0011, 19xx).

## 5. Inconsistencies

- Nexus Dashboard admin authentication: TACACS+ (slide 12) vs LDAPS/OIDC (slide 16). It supports both; Duo works through OIDC.
- CUBE trusted list: "carrier only" (slide 27) vs "carrier and CUCM" (slide 35). It should be all SIP peers, including Webex Calling ranges for a Local Gateway.
- Meraki login IP ranges are applied to SAML admins on slide 4 but they don't apply to them; slides 9 and 10 have this right.
- Slide 23 "Disable posture checks on the default profiles" is a real Cisco step (turn off HostScan on unused default profiles), but it's placed next to "check posture with ISE", so it reads as the opposite.
- The "Cisco patches the cloud; on-prem is ours" line on slide 27 leaves out Dedicated Instance and cloud-registered devices, which Cisco also patches.

## 6. Confirmed correct (highlights)

- **Slide 19 email CVEs.** All three are real, exploited and in CISA KEV: CVE-2026-76461, -76519 and -131530. The "three exploited flaws since September" headline is accurate.
- **Other advisories and CVEs.** CVE-2026-20184 (Webex SSO) and cisco-sa-iosxe_infodis-6J847uEB (Meraki tunnel, CVE-2026-20115) are both real.
- **Catalyst Center controls.** Every Catalyst Center appliance control on slide 8 appears in Cisco's own Security Best Practices Guide, including "disable SFTP compatibility mode".
- **IOS XE and NX-OS details.** Type 9 secrets, `no vstack`, install mode, the default CoPP policy, NX-API VRF binding, the Meraki two-admin rule and API service accounts are all correct.
- **Webex Calling and Pro Pack.** The Webex Calling permissions, authorisation codes and Pro Pack contents are correct.
- **Add-on products.** Secure Network Analytics, Secure Access, XDR, Secure Workload, and Duo through ISE TACACS+ are all correctly described.
- **Sources.** Most named sources exist. Two don't: "Nexus Dashboard Hardening Guide" and "Cisco hardening recommendations for Secure Email Gateway". Replacements are given in the section files.

## 7. Wording for a public guide (applies throughout)

- **Rewrite for the customer, in the second person.** The deck addresses Data#3 staff ("Deploy these wherever the customer runs…", "the customer's job, or ours").
- **Avoid phrasing that dates the guide.** "Since September" will read as stale; give exact months or dates.
- **Fix names:**
  - "Catalyst Dashboard" → "Catalyst switches in Meraki Dashboard"
  - "Cisco Splunk" → "Splunk"
  - "Secure Security" → "Secure Security Appliances"
  - "Stand alone" → "Standalone"
- **Use exact source titles and links.** The section files have every URL.
- **Spelling:** AU English in our own text; Cisco's spelling in document titles and UI labels.
