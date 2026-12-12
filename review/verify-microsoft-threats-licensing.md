# Verification: current-threats-microsoft.md and add-ons-microsoft.md

Checked 12 December 2026 against live sources: the CISA KEV JSON feed (catalogue version 2026.12.11, 1,826 entries), the MSRC Security Update Guide API (api.msrc.microsoft.com/sug/v2.0) for all 50 CVEs on the page, the Microsoft Learn lifecycle pages, the ASD's ACSC alerts of 10 and 11 December 2026, Microsoft Tech Community blogs and Microsoft licensing service descriptions. After the edits, `build.py` reports no link problems.

## Changes: current-threats-microsoft.md

1. **Broken anchor (flagged by the link checker).**
   - Old: `(#windows-server-iis-and-net-framework)`
   - New: `(#windows-server-iis-and-.net-framework)`
   - Reason: pandoc keeps the full stop from ".NET", so the heading "Windows Server, IIS and .NET Framework" gets the id `windows-server-iis-and-.net-framework`. I changed the link and left the heading and its anchors alone. The rebuilt HTML now has a matching `href` and `id`.
2. **Exchange SE December update date.**
   - Old: "Microsoft released security updates for Exchange SE RTM and CU1 on 8 December 2026."
   - New: "Microsoft released the December 2026 security update for Exchange SE RTM on 8 December 2026, and added one for CU1 on 10 December."
   - Reason: CU1 itself wasn't released until 10 December. The SU post was dated 8 Dec and gained the CU1 update on 10 Dec ("December 10, 2026: Added the Exchange SE CU1 December 2026 update to the post").
   - Evidence: https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442 · https://techcommunity.microsoft.com/blog/exchange/released-exchange-subscription-edition-se-cumulative-update-1/4581076
3. **Older flaws added to KEV.**
   - Old: "...flaws from 2007 to 2021 ... They mainly threaten systems that are already unsupported..."
   - New: "...flaws from 2007 to 2023 ... Most of them threaten systems that are already unsupported, so replace or isolate those systems. The two newest, Windows Common Log File System driver flaws from 2021 and 2023, are fixed in current cumulative updates."
   - Reason: KEV added CVE-2023-36424 (Windows CLFS driver EoP, Nov 2023) on 13 Apr 2026, and CVE-2021-43226 (CLFS, Dec 2021, known ransomware use) on 6 Oct 2025. Both affect still-supported Windows, so "2021" and "mainly unsupported" were inaccurate.
   - Evidence: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json · https://msrc.microsoft.com/update-guide/vulnerability/CVE-2023-36424

## Changes: add-ons-microsoft.md

4. **Security Copilot.**
   - Old: "From July 2026, Microsoft 365 E5 includes Microsoft Security Copilot."
   - New: "Microsoft 365 E5 and E7 include Microsoft Security Copilot, with 400 Security Compute Units a month for every 1,000 paid user licences, up to 10,000. Rollout to E5 customers began on 18 November 2025."
   - Reason: the rollout began in November 2025, not July 2026, and E7 is included too. The July 2026 packaging page also lists it for E5.
   - Evidence: https://learn.microsoft.com/en-us/copilot/security/security-copilot-inclusion
5. **Timing of the July 2026 changes (note box and two table rows).**
   - Old: "changes that took effect on 1 July 2026" and "(from July 2026)" ×2
   - New: "changes of July 2026 (new prices from 1 July 2026, with the new features rolled out by 1 August 2026)" and "(rolled out by 1 August 2026)" ×2
   - Reason: the packaging page says "Pricing updates take effect July 1, 2026", features "begin rolling out in June 2026" and rollout "will be complete by August 1, 2026". I left Defender for Office 365 P1 "from 1 July 2026" as it was, because the Defender for Office 365 service description dates it "effective July 1, 2026".
   - Evidence: https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates
6. **Defender for Servers ingestion.**
   - Old: "500 MB a day of free data ingestion"
   - New: "500 MB a day of free security data ingestion for each server"
   - Reason: the allowance is per node per day, pooled across the subscription.
   - Evidence: https://learn.microsoft.com/en-us/azure/defender-for-cloud/data-ingestion-benefit
7. **Defender for Office 365 licensing.**
   - Change: appended "When Safe Links protection is on, every user of Microsoft 365 apps or Teams needs one."
   - Reason: this licensing term was missing.
   - Evidence: Microsoft Defender service description, licensing terms ("Any user that uses Microsoft 365 apps or Teams when Safe Links protections are enabled"): https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-defender-service-description
8. **Endpoint DLP.**
   - Old: "needs Microsoft 365 E5 or Microsoft Purview Suite."
   - New: adds "or Microsoft 365 E5 Information Protection and Governance".
   - Reason: the list was incomplete.
   - Evidence: Purview service description: https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description
9. **Automatic labelling.**
   - Old: "needs Microsoft 365 E5 or Information Protection and Governance."
   - New: "needs Microsoft 365 E5, Office 365 E5, Microsoft Purview Suite or Microsoft 365 E5 Information Protection and Governance."
   - Reason: the feature table also includes Office 365 E5 and Purview Suite.
   - Evidence: the Purview service description, as for item 8.
10. **Secure Score and security defaults.**
    - Old: "full points for requiring MFA for all users and for admin roles, and for blocking legacy authentication."
    - New: "full points for making sure all users can complete MFA, requiring MFA for admin roles, and blocking legacy authentication."
    - Reason: this uses the actual recommendation names.
    - Evidence: https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score
11. **Entra Connect server hardening.**
    - Old: "turn off soft matching and hard match takeover if you don't need them."
    - New: "turn off hard match takeover, and turn off soft matching if you don't need it."
    - Reason: Microsoft says to disable hard match takeover without condition, and soft matching only "if you don't require it".
    - Evidence: https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-install-prerequisites

## Notes (no change made)

- **EOMT parameter for CVE-2026-145693.** The page uses `.\EOMT.ps1 -CVE "CVE-2026-145693"`, which matches the Exchange team blog (updated 7 Dec, "EOMT script was also fully updated"). The MSRC FAQ instead says to run EOMT "specifying CVE-2026-42897". Both apply the same mitigation, so I kept the blog's command. Re-check at the next review.
- **Audit (Premium) one-year workloads.** The audit overview lists Entra ID, Exchange, OneDrive and SharePoint, which matches the page. The Purview service description omits OneDrive.
- **CVE-2026-33825.** KEV lists it as exploited with known ransomware use, but MSRC still shows "Exploited: No". The page follows KEV.

## Confirmed claims: current-threats-microsoft.md

Unless noted otherwise, KEV dates come from the KEV JSON feed and impact, KB and CVSS details from the MSRC SUG API (`https://msrc.microsoft.com/update-guide/vulnerability/<CVE>`).

**Act now and Exchange**
- CVE-2026-145693: Exchange SE (any update level) OWA XSS/spoofing, CVSS 9.3, exploited. KEV 7 Dec 2026. No security update yet. EM Service applies the mitigation on June 2026+ builds and is on by default. Same mitigation as CVE-2026-42897. Health Checker check. Doesn't protect IE or Edge IE mode. Calendar printing broken. Exchange Online not affected. Exchange 2016/2019 "permanently vulnerable" and "no longer tested". Source: MSRC, KEV, and the Exchange blog at techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588.
- Dec 2026 Exchange SU post: doesn't fix CVE-2026-145693; says to install the .NET update for CVE-2026-142748 on all Exchange servers. CU1 (10 Dec 2026): new product key; install the latest SU afterwards.
- CVE-2026-42897: KEV 15 May 2026; SE, 2019, 2016; OWA XSS. July 2026 SUs recommended, which also cover CVE-2026-55008 (MSRC).
- CVE-2023-21529: Exchange 2013/2016/2019 authenticated RCE; KB5023038. KEV 13 Apr 2026, known ransomware use.
- CVE-2025-53786: not in KEV. CISA ED 25-02 dated 7 Aug 2025. Description, April 2025 Hotfix, SE support, dedicated hybrid app and keyCredentials reset all match MSRC.

**IIS, .NET Framework and Windows Server**
- CVE-2026-142748: .NET Framework ASP.NET runtime compilation RCE, CVSS 9.8. Update released 8 Dec 2026. KEV 9 Dec 2026, known ransomware use. .NET 5+/.NET Core not affected (MSRC and ACSC).
- CVE-2026-105519: IIS path-equivalence. Needs Forms authentication with config-based restrictions; worst case RCE. Out-of-band update 10 Dec 2026: KB5143580 (WS2025), KB5143584 (2022), KB5143582 (2019), KB5143581 (2016). Restart required. KEV 10 Dec 2026.
- CVE-2026-145705: HTTP.sys out-of-bounds read, unauthenticated. Not in KEV. Fixed 8 Dec 2026. ACSC says it can expose machine keys, leading to RCE.
- ACSC alert of 10 Dec 2026 ("Critical vulnerability in Microsoft .NET Framework"): active exploitation of Australian organisations via CVE-2026-142748. Affected products listed include Exchange OWA, SharePoint, RD Web, WSUS and custom ASP.NET apps. .NET 5+, .NET Core and ASP.NET Core not affected. https://www.cyber.gov.au/alert/critical-vulnerability-in-microsoft-net-framework
- ACSC alert of 11 Dec 2026 ("Further critical vulnerabilities in Microsoft web applications"): patch all three CVEs; "strongly recommends" machine key rotation as a precaution; review logs; preserve logs, disk images and memory captures. https://www.cyber.gov.au/alert/further-critical-vulnerabilities-in-microsoft-web-applications
- MSRC IIS customer guidance: start patching with internet-facing servers and sensitive applications, then all others. Azure WAF and Front Door don't replace the update. https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519
- CVE-2025-59287 (WSUS): CVSS 9.8, out-of-band update 23 Oct 2025. Workarounds: disable the WSUS role, or block 8530/8531 on the host firewall. KEV 24 Oct 2025.
- CVE-2026-33824 (IKEv2): CVSS 9.8, April 2026 update, UDP 500/4500 mitigation. KEV 18 Aug 2026.

**Azure**
- CVE-2026-139934 (APIM Classic Developer/Basic/Standard/Premium): platform fixed 19 Nov 2026; Service Health Tracking ID MZK9-GH0; rotate APIM and Key Vault secrets; v2 and Consumption tiers not affected. KEV 4 Dec 2026. The APIM rotation blog exists and is linked from MSRC.

**SQL Server**
- CVE-2019-1068: SQL Server 2014/2016/2017, July 2019 updates. KEV 26 Aug 2026.

**Identity**
- CVE-2026-56155 (AD FS, WS2012–2025): local EoP to admin. KB5099540 (WS2022), KB5099536 (WS2025). KEV 14 Jul 2026.
- CVE-2025-33073 (SMB client, coerced authentication, SYSTEM): June 2025 update. KEV 20 Oct 2025.
- KEV has no AD DS, AD CS, Entra ID, Hyper-V, Teams or Intune entries between June 2025 and December 2026.
- Kerberos RC4 / CVE-2026-20833: April 2026 default `0x18`; RC4DefaultDisablementPhase removed in July 2026; KDC events in the System log; msDS-SupportedEncryptionTypes guidance (KB5073381). https://support.microsoft.com/help/5073381
- Entra Connect Sync: 2.6.84.0+ with application-based authentication by 7 Apr 2027, or sync fails; 2.x versions retire after 12 months; 2.6.92.0 (23 Sep 2026) includes security fixes; 1.x doesn't sync. The `harden-update-ad-fs-pingfederate` URL really is the page titled "Hardening updates for Microsoft Entra Connect Sync".

**Defender**
- Defender: three KEV entries. CVE-2026-33825: platform 4.18.26030.3011, KEV 22 Apr 2026, ransomware. CVE-2026-41091: engine 1.1.26040.8, KEV 20 May 2026. CVE-2026-45498: platform 4.18.26040.7, DoS, KEV 20 May 2026. MSRC: "Systems that have disabled Microsoft Defender are not in an exploitable state."

**SharePoint**
- ToolShell: CVE-2025-49706/49704 KEV 22 Jul 2025; CVE-2025-53770 Critical 9.8, KEV 20 Jul 2025. KBs 5002768 / 5002754+5002753 / 5002760+5002759. Actors Linen Typhoon, Violet Typhoon and Storm-2603 (Warlock). SharePoint Online not affected. Post-update guidance: AMSI Full Mode, Defender AV, Set-SPMachineKey, iisreset. Source: Microsoft Security blog, 22 Jul 2025.
- SharePoint 2026 KEV entries: all 8 dates, impacts, CVSS and SE KBs match. They are 20963 (KB5002822), 32201 (KB5002853), 45659 (KB5002863, Site Member, ransomware), 56164 (KB5002882, plus the AMSI Request Body Scan Full mitigation), 58644 (KB5002873), 50522 (KB5002882), 55040 (KB5002882, "anonymous connection", 9.1) and 65660 (KB5002893; Aug 2026 2016/2019 packages listed).

**Windows client, Office and Configuration Manager**
- Windows client KEV table: every CVE, component, impact and Patch Tuesday month matches MSRC. CVE-2025-60710 has known ransomware use.
- Office: CVE-2026-21509 (KEV 26 Jan 2026; service-side fix after restart for M365 Apps and Office 2021+; KB5002713 for Office 2016). CVE-2026-21514 (Word security feature bypass, KEV 10 Feb 2026). CVE-2026-124194 (Outlook NTLMv2 hash exposure; M365 Apps, LTSC 2021, LTSC 2024; KEV 10 Nov 2026).
- CVE-2024-43468 (ConfigMgr): CVSS 9.8, KB29166583 for 2303/2309/2403. KEV 12 Feb 2026.
- Secure Boot certificate expiry: KEK CA 2011 on 24 Jun 2026, UEFI CA 2011 on 27 Jun 2026, Windows Production PCA 2011 on 19 Oct 2026. Effects on devices without the 2023 certificates, the need to update both KEK and DB, and Microsoft-managed rollout all match. https://support.microsoft.com/help/5062710

**Exchange Online retirements**
- SMTP AUTH Basic: disabled by default for existing tenants at the end of December 2026 (admins can re-enable); unavailable for new tenants; final removal date to be announced in H2 2027. Source: Exchange blog 4489835.
- EWS in Exchange Online: blocked from 1 Oct 2026 where EWSEnabled is unset; can be re-enabled until April 2027; permanently off 1 Apr 2027; move to Graph; on-premises EWS unchanged. Source: Exchange blog 4492361.

**End-of-support dates** (Microsoft Learn lifecycle 2025/2026/2027 pages and product pages)
- 2025 and 2026: ATA 1.x 13 Jan 2026; WS2012/R2 ESU Year 3 13 Oct 2026; WS2022 mainstream 13 Oct 2026; SQL 2016 14 Jul 2026, with ESU Year 3 to 17 Jul 2029; SharePoint 2016/2019, Project Server 2016/2019, SharePoint Designer 2013 and InfoPath 2013 14 Jul 2026; Exchange 2016/2019 14 Oct 2025, with ESU ending October 2026 and no extension (Exchange blog 4539033); Skype for Business Server 2015/2019 14 Oct 2025; Windows 10 14 Oct 2025, with ESU up to 3 years and free in Windows 365, AVD and Azure; Windows 10 2016 LTSB 13 Oct 2026; Win11 Home/Pro 24H2 13 Oct 2026; Win11 Ent/Edu 23H2 10 Nov 2026; Office 2016/2019 14 Oct 2025; Office 2021 and Office LTSC 2021 13 Oct 2026; ConfigMgr 2409 6 Jun 2026.
- 2027: WS2016, Hyper-V Server 2016 and IIS 10 on WS2016 12 Jan 2027; System Center 2016 11 Jan 2027; SQL 2014 ESU Year 3 12 Jul 2027; SQL 2017 12 Oct 2027; Windows 10 LTSC 2021 12 Jan 2027; Win11 Ent/Edu 24H2 12 Oct 2027.
- Sentinel in the Azure portal: supported until 31 Mar 2027, then Defender portal only. https://learn.microsoft.com/en-us/azure/sentinel/microsoft-sentinel-defender-portal

## Confirmed claims: add-ons-microsoft.md

Source: a separate verification pass against live Microsoft pages.

**Entra ID**
- Entra ID P1 inclusion (M365 E3/E5/E7/F1/F3, Business Premium, EMS E3/E5) and P1 features, including that every custom-role user needs P1. https://learn.microsoft.com/en-us/entra/fundamentals/licensing
- Entra ID P2 inclusion (M365 E5/E7, Defender Suite (formerly E5 Security), EMS E5, Defender Suite for Business Premium). PIM licence rules; lapse behaviour for Conditional Access and PIM. Same source.
- Entra Suite: contents, requires P1, included in E7. Access reviews are in ID Governance, Entra Suite and E7. Entra Connect is free. Same source.
- Microsoft 365 E7 exists (GA 1 May 2026; includes E5 and Entra Suite). https://techcommunity.microsoft.com/blog/partnernews/partner-blog--introducing-microsoft-365-e7-the-frontier-suite/4500520
- Suite names and contents: Defender Suite, Purview Suite, and the Business Premium suites. https://www.microsoft.com/licensing/guidance/Security-Suites

**Defender and Intune**
- Defender for Endpoint P1 (M365 E3) and P2 (M365 E5, Defender Suite, Windows Enterprise E5) and their feature lists. Neither plan covers servers. The three server options; Defender for Business servers add-on capped at 60; Defender for Business up to 300 users. Defender service description; https://learn.microsoft.com/en-us/defender-endpoint/minimum-requirements
- Defender for Servers Plan 2 features (agentless scanning, FIM, JIT). Defender for Servers overview.
- Defender for Office 365 P1/P2 features and inclusion, including O365/M365 E3 P1 effective 1 July 2026; shared mailbox licensing rule. Defender for Office 365 service description.
- Defender for Identity inclusion and the standalone name "Defender for Identity for Users"; Defender for Cloud Apps included in Purview Suite. Defender service description.
- Intune Plan 2 and Suite contents; E3 additions (DfO P1, Remote Help, Advanced Analytics, Intune Plan 2); E5 additions (EPM, Cloud PKI, Enterprise App Management, Security Copilot). Packaging page; https://learn.microsoft.com/en-us/intune/fundamentals/licensing

**Sentinel**
- Billing: pay-as-you-go or commitment tiers from 100 GB a day; raise anytime, lower every 31 days; 90 days free retention; data lake charges; free sources list; raw Entra logs charged; 31-day / 10 GB trial. https://learn.microsoft.com/en-us/azure/sentinel/billing
- Defender portal move: 31 Mar 2027; no extra cost including for non-E5 customers; billing meters unchanged; incidents and automation rules change. Sentinel Defender portal page and the move-to-defender page.

**Purview**
- Audit (Standard): 180 days, inclusion list. Audit (Premium): one year, retention policies, intelligent insights, API bandwidth, 10-year add-on, inclusion list. Audit overview; Purview service description.
- DLP for Exchange, SharePoint and OneDrive, and manual labelling inclusion. Purview service description.

**Secure Score**
- Microsoft Secure Score: URL, products covered, up to 10 points with partial credit, all recommendations shown regardless of licence edition, "Resolved through alternative mitigation", comparison, roles, and unified RBAC Exposure Management read/manage. Microsoft says it isn't a breach-likelihood measure. https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score
- Defender for Cloud secure score: classic recalculated every 8 hours; Secure Score Over Time workbook; Cloud Secure Score under Exposure Management > Secure score; don't compare the two; Microsoft cloud security benchmark; Azure/AWS/GCP; foundational CSPM free. Cloud secure score page; CSPM concept page.

**Secure the security tools**
- Emergency access accounts: at least two; cloud-only `.onmicrosoft.com`; passkey (FIDO2) or CBA; methods different from normal admins; excluded from blocking Conditional Access policies; credentials stored securely; tested every 90 days; sign-in alerts via Sentinel or Azure Monitor. https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access
- Sentinel Responder and Contributor roles at the resource group; Global Administrator for emergencies only. https://learn.microsoft.com/en-us/azure/sentinel/roles
- Entra Connect server as Tier 0, restricted sign-in, deny NTLM, PAWs and separate admin accounts. Entra Connect prerequisites page.

**Links**
- Every external link on the page resolves to the page its text names. The internal link `current-threats-microsoft.html#cybersecurity` resolves.
