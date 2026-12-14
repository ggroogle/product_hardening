# Verify log: Patch and Harden capability pages (2026-12-15)

Independent fact-check of 8 pages in `guide/content/topics/`. Fixes were made directly in the pages. build.py wasn't run.
All 8 pages kept one line per control, and every product link still resolves to an existing product file, matching title and group. harden-baselines.md links all 47 product pages.

## Checked against live sources and confirmed (no change needed)

- **E8 Maturity Model** (cyber.gov.au, still "November 2023"): every scan frequency, patch timeframe, removal rule and ML assignment on these pages matches Appendices A–C. That covers: fortnightly OS scans for workstations and non-internet-facing servers and network devices; ML3 drivers and firmware; 12-month revalidation and 45-day inactivity (ML2); jump servers (ML2); SAWs and JIT (ML3); app control on internet-facing servers (ML2) and all servers (ML3); phishing-resistant MFA for users of systems (ML2); exceptions guidance. https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model
- **ISM controls** (ISM December 2026, `/ism/latest/`): the text of all 36 cited controls matches the page wording. ISM-1610 is in *Guidelines for system access*, and ISM-1784 is in *Guidelines for cyber security incidents*.
- **Windows Server 2012/R2:** extended support ended 10 Oct 2023. ESU Year 3 ended 13 Oct 2026 (FAQ; lifecycle page 10/14/2026 06:59 UTC-rendered). There's no Year 4, and the Azure extra year applies only to 2008/2008 R2. https://learn.microsoft.com/en-us/lifecycle/faq/extended-security-updates · https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2012-r2
- **Upgrade paths:** 2012 R2 goes directly to 2025. 2012 goes only to 2012 R2 or 2016. Clusters move one version at a time. https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate
- **.NET:** .NET 8 and 9 ended 10 Nov 2026. .NET 10 (LTS) and 11 (STS) run to 14 Nov 2028. .NET Framework 4.6.2 ends 12 Jan 2027 and 3.5 SP1 ends 9 Jan 2029 (Pacific). https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core · https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-framework
- **Windows 11 servicing:** the annual feature update ships in H2. Enterprise and Education get 36 months; Home and Pro get 24. Patch Tuesday is 10:00 AM Pacific. OOB updates are always cumulative, and only critical ones reach WSUS. https://learn.microsoft.com/en-us/windows/deployment/update/release-cycle
- **Autopatch:** the licence (Business Premium, A3+, E3+, F3) and the workloads (quality, feature, driver/firmware, M365 Apps, Edge, Teams) are correct. Monthly security approvals default to automatic, and others default to manual. The 95% SLO is correct, as is pause taking up to 8 hours. https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/overview/windows-autopatch-overview · https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-overview
- **Intune update rings:** keep the deferral under 3 days, the deadline at 0–1 day, and the grace period at 1–2 days. The uninstall period is 2–60 days. https://learn.microsoft.com/en-us/intune/device-updates/windows/ref-update-ring-settings
- **Azure Update Manager:** the maximum window is 3 h 55 min, with a ±6 day offset. "Customer Managed Schedules" is correct, as is the built-in policy name. Pre-events run 30+ minutes before the window and don't cancel the run unless they call the cancellation API. https://learn.microsoft.com/en-us/azure/update-manager/scheduled-patching · https://learn.microsoft.com/en-us/azure/update-manager/pre-post-scripts-overview
- **WSUS:** removed in Windows Server 2028 (preview tab), and still supported on earlier releases. https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server
- **Cisco advisory schedule:** Wednesdays at 1600 GMT. Bundles: IOS/IOS XE on the 4th Wednesday of March and September; FXOS/NX-OS on the 4th Wednesday of February and August. https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html
- **Palo Alto advisory schedule:** second Wednesday monthly at 09:00 Pacific. Critical issues with active exploitation are published out of cycle. Customer Support Portal email and the RSS feed are correct. https://www.paloaltonetworks.com/product-security-assurance
- **Entra emergency access:** two or more cloud-only `.onmicrosoft.com` accounts, using a passkey (FIDO2) or CBA. Alert on every sign-in, test every 90 days and after staff or subscription changes, and run a post-mortem after each use. https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access
- **SCuBA:** the wording of MS.AAD.7.3v1, 7.4v1 and 7.6v1 matches. https://cisagov.github.io/ScubaGear/PowerShell/ScubaGear/baselines/aad.html
- Also confirmed:
  - Defender for Endpoint supports 2012 R2 and later (not 2012), needs a server licence, and keeps receiving product updates after OS end of support.
  - AppLocker supports 2012 R2 but not 2012.
  - The DVM baselines limits are correct: Standalone or add-on, CIS for 2008 R2+, and the DFSS limit on 2012 R2.
  - DVM exceptions can't be extended.
  - Azure Policy `Waiver`/`Mitigated`/`expiresOn` are correct.
  - The Intune baseline list (26H2 latest) and the read-only rule for older versions are correct.
  - Panorama scheduled config export is daily and isn't synced between HA peers.
  - Meraki: the menu path, one-month scheduling and 14-day rollback are correct.
  - The ASD legacy-IT, anti-patterns and patching publication paraphrases all match.

## patch-server-iis-net.md

- Hotpatch licensing is out of date. Microsoft now gives Arc-enabled Hotpatch for Windows Server 2025 at no extra cost. Before: "(Windows Server 2025 through Azure Arc; Azure Edition VMs)". After: "(Windows Server 2025 through Azure Arc, at no extra cost; Azure Edition VMs)". https://learn.microsoft.com/en-us/windows-server/get-started/hotpatch
- Link description: Windows Server#patch has no Hotpatch licensing content; it covers Update Manager rings, Hotpatch and rollback. Before: "End-of-support dates, ESUs, Hotpatch licensing". After: "Support dates, Update Manager rings, Hotpatch, rollback".
- Link description: Hyper-V#patch includes Cluster-Aware Updating. Before: "Host firmware, drivers and guest integration services". After: "Host patching, integration services, Cluster-Aware Updating".

## patch-endpoints.md

- Enterprise App Management licensing. Intune What's new says EAM is being added to Microsoft 365 E5 and is "gradually rolling out". It gives no "CY26 Q3" date. Before: "joining Microsoft 365 E5 from CY26 Q3". After: "(Enterprise App Management: add-on, Intune Suite, or Microsoft 365 E5 as it rolls out)". https://learn.microsoft.com/en-us/intune/whats-new/
- All E8 timeframes, the Autopatch facts and the update-ring values were confirmed (see above). Link descriptions fit.

## patch-network-firmware.md

- **PAN-OS HA upgrade order.** The 11.1 manual procedure says to suspend and upgrade the **active (or active-primary)** peer first. Panorama "HA Upgrade Orchestration" (12.1.2+) upgrades the **passive (or active-secondary)** peer first. The page now states both instead of leaving the order out.
  - Before: "disable preemption, suspend and upgrade one peer, restore it, then the other; re-enable preemption."
  - After: "Disable preemption on one peer; suspend, upgrade and restore each peer in turn; re-enable preemption. Manual procedure: active (or active-primary) peer first; Panorama HA Upgrade Orchestration: passive first."
  - Sources: https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/upgrade-the-firewall-pan-os/upgrade-an-ha-firewall-pair/manual-upgrade · https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/manage-software-and-content-updates
- **PAN-OS preferred release.** No official doc confirms the "11.1.3+" minimum or the `request system software info preferred` CLI; the only source is a LIVEcommunity post. An official PAN-OS 11.2.13 known issue (PAN-288525) confirms a `Preferred Releases` filter on `Device > Software`. The 12.1 Device > Software help page doesn't mention it. Before: "PAN-OS 11.1.3+: `Device > Software` shows the preferred release; `request system software info preferred`." After: "PAN-OS: `Preferred Releases` filter in `Device > Software`, per Palo Alto's release guidance." https://docs.paloaltonetworks.com/pan-os/11-2/pan-os-release-notes/pan-os-11-2-13-known-and-addressed-issues/pan-os-11-2-13-known-issues
- **Strata Cloud Manager feature name.** The doc calls it upgrade recommendations ("Get Upgrade Recommendations"), and one recommendation type is for devices affected by selected CVEs. It doesn't use the label `NGFW Upgrade Recommendations`. Before: "Strata Cloud Manager `NGFW Upgrade Recommendations`". After: "Strata Cloud Manager upgrade recommendations, including for devices hit by a chosen advisory". The licence (AIOps for NGFW Premium or SCM Pro) is confirmed. https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/health-and-software-management/upgrade-recommendations-ngfw
- **Link title** didn't match the product front matter. Before: "Next-generation firewalls (PAN-OS)". After: "Next-generation firewalls (PAN-OS on PA-Series and VM-Series)".
- The Cisco schedule, Palo Alto schedule and Meraki facts were confirmed. "Semiannual" without months is kept (see human checks).

## patch-automation.md

- No errors found. Confirmed:
  - Azure Policy exemption fields.
  - DVM exceptions can't be extended.
  - `ApplyandAutoCorrect`, which is Microsoft's own spelling on the assignments page.
  - Panorama scheduled export (daily, SCP or FTP, not HA-synced).
  - The Autopatch approval defaults.
- Link descriptions fit.

## harden-legacy-server.md

- **ISM wording.** ISM-0385 is "Servers maintain effective functional separation"; only ISM-1479 is "minimise communications". Before: "servers minimise communication with other servers (ISM-0385, ISM-1479)". After: "keep servers functionally separate and minimise server-to-server traffic (ISM-0385, ISM-1479)". https://www.cyber.gov.au/ism/latest/guidelines-for-networking
- **Link descriptions.** Both firewall groups contain rulebase and management controls, not "legacy segments" content.
  - Defender for Endpoint: "EDR settings for remaining 2012 R2 servers" → "Tamper protection, ASR rules, EDR in block mode".
  - Cisco firewall: "Rules around legacy segments" → "Deny by default, outbound filtering, rule hygiene".
  - PAN-OS NGFW: "Rules around legacy segments" → "App-ID rules, Zone Protection, threat prevention profiles".
- ESU dates, the Azure free-ESU end, the upgrade paths, MDE support, AppLocker, the DVM baselines and the ASD legacy-IT claims were all confirmed.

## harden-segmentation.md

- **ISM wording:** the same ISM-0385 fix as above, applied to the `intrazone-default` line.
- **Cisco hit-count menu.** `Analyze > Manage Rule Hit Counts` is the cloud-delivered FMC label. The Threat Defense docs say `Analyze > Rule Hit Counts`. Before: "`Analyze > Manage Rule Hit Counts`". After: "`Analyze` menu: rule hit counts (`Manage Rule Hit Counts` in cloud-delivered Management Center)". https://docs.manage.security.cisco.com/cdfmc/t_viewing_policy_hit_counts.html · https://securitydocs.cisco.com/docs/scc-fw/ftd/manage/73267.dita
- **Sources:** added "ISM: Guidelines for cyber security incidents", because ISM-1784 is cited but its guideline wasn't listed.
- **Link descriptions:**
  - Prisma SD-WAN: "Branch device admin access" → "Zone-based firewall and ION management access" (the group has a zone-based firewall control).
  - Nexus Dashboard: "Fabric controller access and roles" → "Out-of-band management, fabric controller access and roles".
  - Meraki: "Dashboard admin access" → "Dashboard admin access, 802.1X ports and SSIDs".
- The ASD anti-patterns triggers, exception fields and containment timing were confirmed. ISM-1037, 1181, 1577, 0529, 2160, 1863, 1386, 1899, 1182, 2149 and 2150 were confirmed.

## harden-baselines.md

- **Palo Alto Best Practice Assessment coverage.** The SCM doc lists NGFW, Prisma Access and Prisma SD-WAN, not Panorama, and lists Prisma Access among the qualifying licences. Before: "Covers NGFW, Panorama and Prisma Access." After: "daily Best Practices dashboard … Covers NGFW, Prisma Access and Prisma SD-WAN … (e.g. AIOps for NGFW Premium, Strata Cloud Manager Essentials or Pro, Prisma Access)". https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/overview/built-in-best-practices
- **DVM baselines licence.** Before: "Defender Vulnerability Management add-on". After: "Defender Vulnerability Management add-on or Standalone". https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-security-baselines
- **Style: imperative bold actions.** Six "Do it" bold leads were noun phrases and now start with a verb:
  - "Windows 11 and Windows Server: Microsoft security baselines" → "Apply Microsoft security baselines to Windows 11 and Windows Server".
  - "Microsoft 365 and Entra ID: CISA SCuBA baselines, checked with ScubaGear" → "Check Microsoft 365 and Entra ID against CISA SCuBA baselines (ScubaGear)".
  - "Microsoft 365 design: ASD's Blueprint…" → "Design Microsoft 365 to ASD's Blueprint…".
  - "Azure: Australian Government ISM PROTECTED standard" → "Assess Azure against the Australian Government ISM PROTECTED standard".
  - "Cisco: vendor hardening guides" → "Harden Cisco platforms to Cisco's hardening guides".
  - "Palo Alto: Best Practice Assessment" → "Score Palo Alto Networks configurations against best practices".
- **Link descriptions** were rewritten where the target group holds substantially more than the description said. Every group was read.
  - Catalyst in Meraki: → "Dashboard SSO, scoped admins, access port protections".
  - Meraki: → "Dashboard SSO, API keys, 802.1X, configuration templates".
  - Email gateway: → "Management separation, admin SSO, relay limits, SPF/DKIM/DMARC".
  - Web appliance: → "Management interface, admin auth, proxy authentication, decryption".
  - Unified CM: → "Admin SSO, named accounts, encryption, toll-fraud controls".
  - Webex Calling: → "SSO, SCIM, narrow admin roles, toll-fraud controls".
  - Dedicated Instance: → "Admin SSO, narrow roles, toll-fraud controls".
  - Contact Center: → "Agent SSO, limited admins, flow and recording controls".
  - Hyper-V: → "Host isolation, Server Core, security baseline, guest VBS".
  - Defender for Endpoint: → "Tamper protection, ASR rules, device groups and RBAC".
  - Windows 11: → "Local admin removal, Credential Guard, baselines, application control".
  - Intune: → "Scoped roles, multi-admin approval, compliance, security baselines".
- All 47 product pages are linked at `#harden`, and the titles match the front matter.
- Confirmed:
  - ISM-1914, 1916, 0383, 1260, 1588, 1582, 1037, 1409 and 1246.
  - The Intune baseline versions.
  - The Defender for Cloud "Australian Government ISM Protected" standard (Azure).
  - The DVM exceptions.

## harden-identity.md

- **Cisco ISE + Duo phishing-resistant gap: no Duo phishing-resistant option exists for device admin via ISE, RADIUS or TACACS+.** The page now says so plainly.
  - ISE native Duo (3.3 Patch 1+) supports only Duo Push and phone call.
  - The Duo RADIUS (Authentication Proxy) integration adds passcodes (SMS, Duo Mobile, hardware token), with no WebAuthn.
  - Duo SSO for ISE covers ISE web portals only, not TACACS+.
  - CISA: "The only widely available phishing-resistant authentication is FIDO/WebAuthn" (plus PKI).
  - ISM-1682 requires phishing-resistant MFA for human users of systems.
  - Before: "Route network device logins through Cisco ISE (TACACS+) with Cisco Duo. ISE 3.3 Patch 1+ has native Duo MFA for TACACS+ and VPN: Duo Push and phone call only. Needs ISE Advantage or Premier and Duo Essentials, Advantage or Premier."
  - After: "Route network device logins through Cisco ISE (TACACS+) with Cisco Duo, then close the phishing-resistant gap. ISE 3.3 Patch 1+ native Duo (ISE Advantage or Premier; Duo Essentials, Advantage or Premier) offers only Duo Push and phone call; the RADIUS proxy adds passcodes. None is phishing-resistant (ISM-1682): reach device CLIs only from a jump server that requires phishing-resistant MFA."
  - Sources: https://duo.com/docs/ciscoise-api · https://duo.com/docs/ciscoise-radius · https://www.cisa.gov/sites/default/files/publications/fact-sheet-implementing-phishing-resistant-mfa-508c.pdf · https://www.cyber.gov.au/ism/latest/guidelines-for-system-access
- **Entra access reviews licensing.** Access reviews in general need Entra ID Governance or Entra Suite. PIM reviews of Entra and Azure roles work with Entra ID P2 or Governance. Before: "reviews of Entra and Azure roles run in PIM (Entra ID P2 or Entra ID Governance)." After: "…; group and app reviews need Entra ID Governance or Entra Suite." https://learn.microsoft.com/en-us/entra/id-governance/access-reviews-overview · https://learn.microsoft.com/en-us/entra/id-governance/licensing-fundamentals
- **Style:** three bold leads made imperative:
  - "Phishing-resistant MFA for every admin…" → "Require phishing-resistant MFA for every admin…".
  - "MFA on every remote access path" → "Require MFA on every remote access path".
  - "Separate admin accounts with no email or web access" → "Give admins separate accounts with no email or web access".
- **Sources added:** ISM *Guidelines for system access* (ISM-1610 and ISM-1682 live there), the CISA phishing-resistant MFA fact sheet, and Duo for Cisco ISE (RADIUS).
- Confirmed:
  - E8 ML1/ML2/ML3 restrict-admin items.
  - ISM-1934, 1940, 1952, 1898, 1387 and 1610.
  - The SCuBA IDs.
  - The emergency access guidance.
- Link descriptions fit.

## Only a human can check

1. **Cisco bundle months.** The policy page states IOS/IOS XE in March and September and FXOS/NX-OS in February and August. The writer saw an advisory referencing a May 2025 IOS XE bundle, so the page keeps "semiannual" without months. Decide whether to add the months.
2. **PAN-OS preferred-release CLI.** Confirm on a lab firewall whether `request system software info preferred` exists and from which release, if you want it back on the page.
3. **Palo Alto on-demand BPA.** A LIVEcommunity notice (not official TechDocs) says the on-demand BPA dashboard was deprecated on 30 Apr 2026 in favour of the Posture API and Zero Trust Posture Center. The page describes only the SCM built-in Best Practice Assessment, which TechDocs still documents. Confirm with the Palo Alto account team.
4. **Defender for Cloud ISM PROTECTED standard.** The page doesn't say which plan is needed to add it. The Azure product page says "Defender CSPM or another paid Defender plan"; confirm that's current.
5. **Cisco on-prem Management Center 10.0 hit-count menu.** It wasn't readable live; the page now says "`Analyze` menu" generically. Check in a 10.0 FMC.
6. **ISE TrustSec menu path** (`Work Centers > TrustSec > TrustSec Policy > Matrix`). The source is an SDA support article; the ISE 3.4 admin guide returned 404. Check in ISE.
7. **ISM-2191/2192 applied to unpatchable 2012 servers** (4 h / 24 h) is the writer's interpretation of "credible attack paths". It's reasonable, but a reviewer should accept it.
8. **Jump-server answer to the Duo gap.** ISM and E8 accept phishing-resistant MFA at the jump server only if device CLIs can't be reached any other way. Confirm that the ISE device admin policy and the management ACLs enforce this before telling customers it closes ML2.
9. **Outside these 8 files:**
   - `microsoft-teams.md` says guest access reviews need "Entra ID P2 or Entra ID Governance". Per the access reviews licensing page, group and guest reviews need Entra ID Governance (P2 covers only some capabilities).
   - `framework.md` E8 table: OS scanning now reads fortnightly (fixed). "Other applications and drivers: fortnightly / 1 month" still blends ML2 apps with ML3-only drivers.
10. **ISM link format** is mixed across the site (`/ism/latest/…`, `/ism/2026-12/…`, `/business-government/…/cyber-security-guidelines/…`). All resolve. Standardise if wanted.
