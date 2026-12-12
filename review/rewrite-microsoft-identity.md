# Rewrite log: Microsoft identity product pages (terse format)

Date: 2026-12-12. Files rewritten in place in `guide/content/products/`, matching `cisco-catalyst-standalone.md` / `cisco-catalyst-center.md` and the STYLE.md section "Page format (December 2026 redesign)". Front matter is unchanged. Each `::: sources` block is byte-identical to the original. Every `current-threats-microsoft.html#…` link is kept. Group headings are renamed to Patch / Admin access / Hardening / Monitoring. Essential Eight mappings are shortened to `(E8: <strategy>)`. build.py was not run.

## Control counts

| File | Before | After | Merged / removed |
| --- | --- | --- | --- |
| microsoft-active-directory.md | 25 | 25 | None |
| microsoft-ad-cs.md | 21 | 21 | None |
| microsoft-ad-fs.md | 20 | 20 | None. The `::: note` (move to cloud auth: PHS, staged rollout, decommissioning removes the token-signing key as a target) is folded into the first Patch control. |
| microsoft-entra-connect.md | 19 | 19 | None. The warning is shortened to one line; all its facts (7 April 2027, 2.6.84.0, app-based auth, 1.x already non-functional) are kept. |
| microsoft-entra-id.md | 25 | 25 | None |
| **Total** | **110** | **110** | |

Other structural changes:
- AD CS: Microsoft's 2023 "30 to 40 per cent" estimate moved from the intro paragraph to a one-line `::: warning`, so the scope stays one line. Its source link is still in the sources block.
- Active Directory: the Tier 0 control now links the component names to `microsoft-ad-cs.html`, `microsoft-ad-fs.html` and `microsoft-entra-connect.html` (STYLE.md: "Link to other products by file"). These are new links but not new facts.
- Removed "why" sentences. For example: an attacker who controls the sync server can change Entra users (Entra Connect intro), and "so an AD compromise doesn't extend to the cloud" (Entra Connect). The controls these sentences explained are all still there.

## Added commands and paths (need expert review)

Each item was checked on learn.microsoft.com on 2026-12-12, unless marked **from knowledge**.

### microsoft-active-directory.md
1. `Enable-ADOptionalFeature 'Recycle Bin Feature' -Scope ForestOrConfigurationSet -Target <forest>`: **from knowledge, not fetched**. This is the standard cmdlet for enabling the AD Recycle Bin.
2. `Set-ADDomain -Identity <domain> -Replace @{"ms-DS-MachineAccountQuota"="0"}`: **from knowledge, not fetched**. This is the standard way to set the attribute on the domain NC head.
3. `Stop-Service Spooler; Set-Service Spooler -StartupType Disabled`: **from knowledge, not fetched**. This matches Microsoft's PrintNightmare workaround guidance.
4. LSA protection `HKLM\SYSTEM\CurrentControlSet\Control\Lsa` `RunAsPPL` = 1. Evidence: https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/configuring-additional-lsa-protection. Value 1 is "with a UEFI variable". Value 2 (no UEFI lock) is enforced only on Windows 11 22H2+, so I used 1 for domain controllers. The *Configures LSASS to run as a protected process* admin template is documented for Windows 11 22H2+ only, so I didn't use it.
5. *Domain controller: LDAP server signing requirements* = *Require signing*. Evidence: https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing. That page names the policy, its *Require signing* value, and the separate *…enforcement* policy on Windows Server 2025.
6. *Network security: LAN Manager authentication level* = *Send NTLMv2 response only. Refuse LM & NTLM*: **from knowledge, not fetched**. This is the long-standing Security Options policy for disabling LM/NTLMv1.
7. `Set-SmbServerConfiguration -EnableSMB1Protocol $false`. Evidence: https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3
8. "(Policy Analyzer)" added to the Security Compliance Toolkit baseline control. Evidence: verify-cybersecurity-microsoft-identity.md ("The Security Compliance Toolkit includes the Windows Server 2025 baseline and Policy Analyzer").

### microsoft-ad-cs.md
9. `net stop certsvc & net start certsvc` (the restart after the ESC6 fix). Evidence: https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates
10. `certutil -setreg CA\InterfaceFlags +IF_ENFORCEENCRYPTICERTREQUEST`, plus "(default)". Evidence: same MDI page ("The `IF_ENFORCEENCRYPTICERTREQUEST` flag is on by default").
11. `certutil -setreg CA\AuditFilter 127`, then restart certsvc. Evidence: https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/dn786422(v=ws.11). 127 = all seven audit categories. That page prints an en dash ("certutil –setreg"); I used a normal hyphen.

### microsoft-ad-fs.md
12. `Update-MgDomainFederationConfiguration -DomainId <domain> -InternalDomainFederationId <id> -FederatedIdpMfaBehavior rejectMfaByFederatedIdp`. Evidence: https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/deployment/best-practices-securing-ad-fs. **Review note:** Microsoft's example there drops the hyphen (`… federatedIdpMfaBehavior "rejectMfaByFederatedIdp"`), which looks like a doc typo. I wrote the parameter as `-FederatedIdpMfaBehavior`, the usual Graph SDK form. I didn't check the cmdlet reference page.
13. `Set-AdfsProperties -AuditLevel Verbose` (the "highest logging level"). Evidence: https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/troubleshooting/ad-fs-tshoot-logging (Verbose = "All events are logged"). Security auditing needs more steps (the *Generate security audits* user right, `auditpol` *Application Generated*, and the Success/Failure audits checkboxes). I didn't add those because they wouldn't fit on one line. A reviewer may want them, because events 1200/1202 depend on them.

### microsoft-entra-connect.md
14. `Get-ADSyncAutoUpgrade` / `Set-ADSyncAutoUpgrade` to *Enabled*. Evidence: https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-install-automatic-upgrade. The page doesn't show the parameter name, so I didn't write one; I believe it's `-AutoUpgradeState Enabled`. Note: that page says auto upgrade only works for Express-settings / LocalDB installs. The original control didn't say this, and I didn't add it.
15. `Update-AzureADSSOForest -OnPremCredentials $creds` (AzureADSSO module), "once per forest". Evidence: https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-sso-faq. The page warns that running it more than once per forest breaks Seamless SSO until tickets expire.

### microsoft-entra-id.md
16. Entra ID > Overview > Properties > **Manage security defaults**. Evidence: https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults
17. Entra ID > Authentication methods > Policies > **Manage migration** > **Migration Complete**. Evidence: https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-authentication-methods-manage
18. Enterprise apps > Consent and permissions > User consent settings. Evidence: https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-user-consent. That page still prefixes the path with "Identity > Applications"; I gave only the stable part.
19. Entra ID > External Identities > External collaboration settings. Evidence: https://learn.microsoft.com/en-us/entra/external-id/external-collaboration-settings-configure. The two option labels in the original match this page exactly.

Total added: 19 items. 15 were checked on Learn or in the verify log; 4 are from knowledge (items 1, 2, 3, 6).

## Possible issues in the original (flagged, not changed)

1. **Entra Connect sources: link title vs URL.** "Hardening updates for Microsoft Entra Connect Sync" points to `…/connect/harden-update-ad-fs-pingfederate`. The slug suggests an AD FS / PingFederate hardening page, not the 2.6.84.0 / 7 April 2027 notice. Check that the title matches the page. I left the link target unchanged.
2. **Entra ID "app passwords" (SCuBA MS.AAD.5.5–5.7).** "Block app passwords, or limit them to 180 days" means application password credentials (client secrets). Readers may confuse this with legacy per-user MFA "app passwords". Consider "client secrets". I kept the original wording.
3. **"Patch" heading on the Entra ID page.** The brief asked me to rename "Keep current and supported" to Patch. For a SaaS tenant, the controls under it are about migrating off legacy features, not patching. Consider "Lifecycle" or "Keep current" if the format allows it.
4. **AD FS port 80 wording.** It's correct as written: Microsoft says farm configuration sync between farm servers and WAP servers uses HTTP 80, and NLB probes also use 80. Noting it only because "farm synchronisation" between farm members *and WAP* reads oddly. No change.
5. **Windows Server 2016 end date.** The pages say "January 2027". The verify log confirms 12 Jan 2027, which is one month from today. Consider using the exact date, or a `::: warning` on the AD page.
6. **New fact seen, not added:** the Learn SMB page (updated 18 Nov 2026) says Windows Server 2028 Preview no longer includes SMBv1. This might belong in the AD SMBv1 control.
7. **Not added:** Microsoft's AD FS best-practices page also lists `ExtendedProtectionTokenCheck` (default Allow) and the min-endpoint list. They weren't in the original, so I left them out.
