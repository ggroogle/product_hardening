# Verify pass 2: Microsoft identity product pages

Date: 2026-12-12. Scope: `guide/content/products/` microsoft-active-directory.md, microsoft-ad-cs.md, microsoft-ad-fs.md, microsoft-entra-connect.md, microsoft-entra-id.md. Checked against live Microsoft Learn and CISA pages, and against the pre-rewrite text (`git show 55dc9de:guide/content/cybersecurity-microsoft-identity.md`). Front matter, sources blocks and internal links are unchanged. build.py was not run.

## Changes

1. **microsoft-active-directory.md: LDAP signing default**
   - Old: `(default only on new Windows Server 2025 deployments, not earlier or upgraded domains)`
   - New: `(Windows Server 2025 requires it by default unless an existing policy says otherwise; 2022 and earlier don't)`
   - Reason: the live page (updated 2 Oct 2026) says an upgrade to Windows Server 2025 keeps existing signing policies, and "if no LDAP server signing policy exists, Windows Server 2025 requires LDAP signing by default". So "not … upgraded domains" was wrong as an absolute statement.
   - Evidence: https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing (Upgrade considerations)

2. **microsoft-entra-connect.md: auto upgrade**
   - Old: ``Auto upgrade needs 2.3.20.0+; check with `Get-ADSyncAutoUpgrade`, set to *Enabled* with `Set-ADSyncAutoUpgrade`.``
   - New: ``Auto upgrade needs 2.3.20.0+ and an Express-settings (LocalDB) install: `Set-ADSyncAutoUpgrade -AutoUpgradeState Enabled`; check with `Get-ADSyncAutoUpgrade`.``
   - Reason: the cmdlet had no parameter, so it wasn't runnable; the reference gives `-AutoUpgradeState Enabled`. Microsoft also lists non-Express and non-LocalDB installs as not eligible for auto upgrade (`UpgradeNotSupportedInvalidPersistedState`, `UpgradeNotSupportedNonLocalDbInstall`). Without that qualifier, custom installs would assume they're covered.
   - Evidence: https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/reference-connect-adsync (Set-ADSyncAutoUpgrade example) · https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-install-automatic-upgrade (Auto upgrade eligibility)

3. **microsoft-ad-fs.md: logging control**
   - Old: ``Set-AdfsProperties -AuditLevel Verbose`. Correlate with …``
   - New: ``Set-AdfsProperties -AuditLevel Verbose`, plus security auditing: *Generate security audits* right for the service account, `auditpol.exe /set /subcategory:"Application Generated" /failure:enable /success:enable`, and **Success audits** / **Failure audits** in the federation service properties. Correlate with …``
   - Reason: Microsoft says to send "AD FS (& security) logs" to the SIEM. The Golden SAML control on the same page relies on events 1200/1202, which are written only when security auditing is on, and Microsoft says that auditing is "disabled by default". The rewrite log flagged this gap (item 13). The new text uses the three steps exactly as Microsoft lists them.
   - Evidence: https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/troubleshooting/ad-fs-tshoot-logging (Enable security auditing) · https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/deployment/best-practices-securing-ad-fs

4. **microsoft-entra-id.md: SCuBA app credentials (flagged item 2)**
   - Old: `SCuBA: block app passwords or limit them to 180 days;`
   - New: `SCuBA: block application passwords (client secrets) or limit them to 180 days;`
   - Reason: SCuBA MS.AAD.5.5v1 says "Application password addition SHOULD be blocked" and MS.AAD.5.6v1 says "Application password lifetime SHOULD be restricted to 180 days or less". These cover application password credentials (client secrets), not legacy per-user MFA app passwords. The new wording removes the ambiguity.
   - Evidence: https://cisagov.github.io/ScubaGear/PowerShell/ScubaGear/baselines/aad.html (section 5)

## Confirmed (no change)

### Added items from the rewrite log
| # | Item | Evidence |
|---|---|---|
| 1 | `Enable-ADOptionalFeature 'Recycle Bin Feature' -Scope ForestOrConfigurationSet -Target <forest>`: positional Identity, and Scope accepts `ForestOrConfigurationSet` | https://learn.microsoft.com/en-us/powershell/module/activedirectory/enable-adoptionalfeature (Example 1) |
| 2 | `Set-ADDomain -Identity <domain> -Replace @{"ms-DS-MachineAccountQuota"="0"}`: `-Replace` takes LDAP display name = value; MDI recommends setting the attribute to "0" | https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-addomain · https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/identity-infrastructure · https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/default-workstation-numbers-join-domain |
| 3 | Disable Print Spooler on DCs: MDI says to disable it on DCs, and Microsoft recommends doing so by GPO. `Set-Service Spooler -StartupType Disabled` is valid syntax (Name is positional; Disabled is an accepted value). MDI caveat not added: disabling it on DCs stops printer pruning | https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/identity-infrastructure · https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/set-service |
| 4 | LSA protection `HKLM\SYSTEM\CurrentControlSet\Control\Lsa` `RunAsPPL` = 1 (with UEFI variable; Windows Server 2012 R2+; value 2 enforced only on Windows 11 22H2+) | https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/configuring-additional-lsa-protection |
| 5 | *Domain controller: LDAP server signing requirements* = *Require signing*; events 2887/2889 | https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing |
| 6 | *Network security: LAN Manager authentication level* = *Send NTLMv2 response only. Refuse LM & NTLM* (level 5: DCs refuse LM and NTLM) | https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-security-lan-manager-authentication-level |
| 7 | `Set-SmbServerConfiguration -EnableSMB1Protocol $false`; Windows Server 2019–2025 don't install SMBv1 | https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3 |
| 8 | Security Compliance Toolkit (Policy Analyzer) | Accepted from the earlier verify log; not re-fetched |
| 9 | `certutil -setreg policy\EditFlags -EDITF_ATTRIBUTESUBJECTALTNAME2`, then `net stop certsvc & net start certsvc` (Microsoft's exact text) | https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates |
| 10 | `certutil -setreg CA\InterfaceFlags +IF_ENFORCEENCRYPTICERTREQUEST`; "on by default" | same MDI page (ESC11) |
| 11 | `certutil -setreg CA\AuditFilter 127` (127 = all seven categories), then restart certsvc | https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/dn786422(v=ws.11) |
| 12 | `Update-MgDomainFederationConfiguration -DomainId <domain> -InternalDomainFederationId <id> -FederatedIdpMfaBehavior rejectMfaByFederatedIdp`: the cmdlet reference has `-FederatedIdpMfaBehavior` in the UpdateExpanded set. The missing hyphen on the best-practices page is a doc typo | https://learn.microsoft.com/en-us/powershell/module/microsoft.graph.identity.directorymanagement/update-mgdomainfederationconfiguration |
| 13 | `Set-AdfsProperties -AuditLevel Verbose` ("All events are logged"; default Basic). Security auditing added, see change 3 | https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/troubleshooting/ad-fs-tshoot-logging |
| 14 | `Get-ADSyncAutoUpgrade` / `Set-ADSyncAutoUpgrade`. Parameter added and eligibility qualifier added, see change 2 | see change 2 |
| 15 | `Update-AzureADSSOForest -OnPremCredentials $creds` (AzureADSSO.psd1), at least every 30 days, no more than once per forest | https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-sso-faq |
| 16 | Entra ID > Overview > Properties > **Manage security defaults** | https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults |
| 17 | Entra ID > Authentication methods > Policies > **Manage migration** > **Migration Complete** | https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-authentication-methods-manage |
| 18 | Enterprise apps > Consent and permissions > User consent settings; label *Allow user consent for apps from verified publishers, for selected permissions* | https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-user-consent |
| 19 | Entra ID > External Identities > External collaboration settings; both option labels match exactly | https://learn.microsoft.com/en-us/entra/external-id/external-collaboration-settings-configure |

### Flagged items from the rewrite log
1. **Entra Connect source link title.** The title is correct and no change was needed. Despite the `harden-update-ad-fs-pingfederate` slug, the page's H1 is "Hardening updates for Microsoft Entra Connect Sync". It covers 2.6.84.0, application-based authentication, 7 April 2027, admin-center-only downloads, auto upgrade needing 2.3.20.0+, and the recommendation to move to Cloud Sync. https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/harden-update-ad-fs-pingfederate (updated 8 Dec 2026)
2. **SCuBA "app passwords".** Fixed, see change 4.
3. **"Patch" heading on the Entra ID page.** Editorial; see Unresolved.
4. **AD FS port 80.** Confirmed. Farm servers talk to other farm servers and to WAP servers over HTTP 80 for configuration sync, and some NLBs probe on 80. Source: best-practices page above.
5. **Windows Server 2016 "January 2027".** Correct as written. Using the exact date is an editorial choice; see Unresolved.
6. **SMBv1 / Windows Server 2028 Preview.** Confirmed on the Learn SMB page (updated 18 Nov 2026). Not added, because it's a preview release and the original didn't mention it.
7. **ExtendedProtectionTokenCheck / minimum endpoint list.** Confirmed on the best-practices page. Not added, because the original didn't include it.

### Other syntax and path checks
- Extranet lockout: `Set-AdfsProperties -EnableExtranetLockout $true -ExtranetLockoutThreshold 15 -ExtranetObservationWindow (New-TimeSpan -Minutes 30)` matches Microsoft's example. Source: best-practices page.
- `Set-AdfsEndpoint -TargetAddressPath /adfs/services/trust/2005/windowstransport -Proxy $false` and the `/13/` variant match exactly. Source: best-practices page.
- Connect Health "Entra ID P1": confirmed ("a feature of Microsoft Entra ID P1 or P2"). Source: best-practices page.
- `BlockSoftMatchEnabled` via `Update-MgDirectoryOnPremiseSynchronization -Features`: confirmed. Microsoft says to turn it off temporarily for hybrid join, then back on. `BlockCloudObjectTakeoverThroughHardMatchEnabled` is listed as a feature flag. Source: https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-syncservice-features
- *Domain controller: LDAP server channel binding token requirements* = *Always*; Windows Server 2025 new deployments default to *When supported*; events 3039, 3074 and 3075. Source: https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-channel-binding
- Security defaults block legacy auth and device code flow. Security defaults are "probably not right" for P1/P2 tenants. The directory sync account is excluded from security defaults. Source: security-defaults page.
- SCuBA MS.AAD.7.1v1 sets 2 to 8 Global Administrators; MS.AAD.5.7v1 limits app certificates to 365 days. Source: SCuBA page.

### Meaning check (rewritten vs original)
All 110 controls were compared. Licence tiers (P1/P2, Defender for Identity, Sentinel), on-premises vs cloud scope, and every "not"/"never"/"only" qualifier match the original. No controls were wrongly merged. The AD FS cloud-auth note was folded into the first Patch control without losing content. Minor shifts were reviewed and accepted:
- AD: "Plan to move domain controllers off Windows Server 2016" became "Move …". With one month to go, the stronger wording is accurate.
- Entra ID: "Use Conditional Access rather than security defaults if you have Entra ID P1" became "Replace security defaults with Conditional Access (Entra ID P1)". The licence condition is kept in the bracket, which follows STYLE.md.
- Entra Connect: "If you use seamless SSO" became implicit in "Roll over the seamless SSO Kerberos decryption key". The control names the feature, so scope is clear.

## Removed as unverifiable
None.

## Unresolved (editorial, for the page owner)
- **Entra ID "Patch" heading** (flagged item 3). STYLE.md's redesign section lists "Patch" as the group name, while the older Microsoft section allows "Keep current and supported" for cloud services. This is the owner's call.
- **Windows Server 2016 date.** Optionally change "January 2027" to "12 January 2027", or add a `::: warning` on the AD page, since the date is a month away. Not changed here because it's a style choice.
- **Print Spooler on DCs.** MDI notes that disabling the spooler on DCs stops pruning of stale print queue objects. It's not on the page because of the one-line format. Add "prune print queues periodically" if wanted.
