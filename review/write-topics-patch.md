# Write log: Patch pillar capability pages (2026-12-15)

Pages written in `guide/content/topics/`. build.py not run (as instructed).

| Page | Controls | Own / Cadence / Do / Prove |
|---|---|---|
| patch-server-iis-net.md | 20 | 3 / 5 / 8 / 4 |
| patch-endpoints.md | 18 | 3 / 5 / 6 / 4 |
| patch-network-firmware.md | 18 | 4 / 4 / 7 / 3 |
| patch-automation.md | 17 | 3 / 3 / 7 / 4 |

Primary sources fetched live: cyber.gov.au (E8 Maturity Model, "Patching applications and operating systems"), learn.microsoft.com, dotnet.microsoft.com, MSRC, Cisco (sec.cloudapps, cisco.com docs, developer.cisco.com, documentation.meraki.com), Palo Alto Networks (docs, product-security-assurance, KB).

## Finding outside my files (not changed)

- **framework.md E8 table says workstations/other servers are scanned "Weekly".** The live E8 Maturity Model (ML2 and ML3) and ASD's patching publication say **fortnightly** for operating systems of workstations, non-internet-facing servers and non-internet-facing network devices. Weekly is only for office suites, browsers, email clients, PDF and security products. My pages use fortnightly. The framework table should be corrected.
- The framework table also lists "Other applications and drivers" as fortnightly scan / 1 month; E8 only requires driver scanning and patching at ML3.

## patch-server-iis-net.md: claims to watch

- "Early Wednesday in eastern Australia" is my conversion of Microsoft's "10:00 AM Pacific Time" (03:00 AEST / 05:00 AEDT).
- .NET dates: .NET 8 and 9 ended 10 Nov 2026; .NET 10 and 11 to 14 Nov 2028 (dotnet.microsoft.com support policy). .NET Framework 4.6.2 end 12 Jan 2027 and 3.5 SP1 9 Jan 2029 are read from the lifecycle table, which shows 13 Jan 2027 / 10 Jan 2029 06:59 (a UTC rendering of the Pacific date).
- Hotpatch: Microsoft's Windows Server calendar shows extra unplanned baselines in June and September 2026; the page says "quarterly baselines and unplanned zero-day baselines restart" rather than naming months.
- IIS itself: no Microsoft page found that states explicitly how the IIS role is serviced, so the page covers IIS through the Hosting Bundle / ASP.NET Core Module and the Windows monthly update only.
- WSUS "removed from Windows Server 2028" is from the Windows Server 2028 **preview** tab; Microsoft says plans can change.

## patch-endpoints.md: claims to watch

- Enterprise App Management licensing: standalone add-on or Intune Suite today; Intune What's new (release 2606) says it is included in **Microsoft 365 E5** (not E3), rolling out from CY26 Q3. Rollout status for a given tenant not verified.
- Autopatch "out-of-band and preview releases default to manual approval" is from the Autopatch quality update policy page; it applies to the cloud-based quality update policy, not to legacy update rings.
- DVM end-of-support tags: Microsoft says the EOS capability "is currently available only for Windows products"; worded as "for Windows products".
- I didn't name the Autopatch default ring names (Test, Ring1 ... Last); not verified on a live page.

## patch-network-firmware.md: claims to watch

- Cisco publication schedule: bundles are semiannual (IOS/IOS XE March and September; NX-OS/FXOS February and August per the policy page), but a current advisory refers to a May 2025 IOS XE bundle, so the page says "semiannual" without months.
- PAN-OS HA upgrade order: the manual procedure says suspend and upgrade the **active/primary** peer first; the Panorama-driven procedure says select the **passive** peer. Because of this inconsistency the page says "one peer at a time" and doesn't name which first.
- PAN-OS preferred release shown in `Device > Software` and `request system software info preferred` (11.1.3+) came from the research summary; the LIVEcommunity release-guidance article returned 403, so its current preferred versions were not read.
- No current Palo Alto page found for SHA256 checksum checks; the page only says PAN-OS checks the image signature before installing.
- Catalyst Center 3.3.x renamed "golden" image to "standard" (`Mark as standard`); 2.3.7 still says golden. Both cited.
- Meraki MR has no "staged upgrades" feature; the page uses `Minimize client downtime`. Meraki rollback: previous version only, within 14 days.

## patch-automation.md: claims to watch

- OSConfig drift refresh interval: Learn only states "four hours by default" on the App Control page, not on the baseline pages, so the page doesn't give an interval.
- Azure Machine Configuration evaluation frequency not verified; not stated.
- Catalyst Center configuration archive frequency and retention not verified; the page mentions only the Config Drift view and Startup vs Running compliance.
- Meraki off-box configuration backup: no primary source found; not mentioned.
- Exception review, drift review and backup-report intervals: no primary source; "set and record a target".
- Bicep maintenance configuration: latest GA API is 2023-04-01 (preview 2025-10-01); the page names the resource type without an API version.
