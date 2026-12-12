# Fact-check: cybersecurity-microsoft-identity.md

Checked 2026-12-12 against live Microsoft Learn, Microsoft Support, Tech Community, cyber.gov.au and CISA ScubaGear pages. File edited in place: `guide/content/cybersecurity-microsoft-identity.md`. No headings, anchors, front matter or internal links changed.

## Changes

1. **AD DS sources: ASD date**
   - Old: "(last updated September 2026)"
   - New: "(last reviewed September 2026)"
   - Reason: the page shows "Published 26 Sep 2024, Last reviewed 15 Sep 2026". It doesn't say "updated".
   - Evidence: https://www.cyber.gov.au/business-government/detecting-responding-to-threats/detecting-and-mitigating-active-directory-compromises

2. **AD DS sources: added KB5073381 and LDAP channel binding**
   - Added: [KB5073381](https://support.microsoft.com/en-us/kb/5073381) and [LDAP channel binding](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-channel-binding).
   - Reason: the April 2026 RC4 default change and KDCSVC events 201 to 209 come from KB5073381, not the cited "Beyond RC4" blog, which says only "by mid-2026" and names only events 4768 and 4769. The channel binding link supports the new channel binding sentence (change 4).

3. **RC4 bullet**
   - Old: "Windows updates from April 2026 change the domain controller default to AES only for accounts without an explicit setting."
   - New: "...default to AES-SHA1 only for accounts without an explicit setting, and updates from July 2026 remove the temporary rollback setting."
   - Reason: KB5073381 says the 14 April 2026 updates set DefaultDomainSupportedEncTypes to AES-SHA1 (0x18), and the July 2026 updates remove the RC4DefaultDisablementPhase rollback key. By December 2026 the rollback is gone, which readers need to know.
   - Evidence: https://support.microsoft.com/en-us/kb/5073381

4. **LDAP signing bullet: added channel binding (added omission)**
   - Added: "Then set *Domain controller: LDAP server channel binding token requirements* to *Always* once events 3039, 3074 and 3075 show clients are ready (new Windows Server 2025 deployments default to *When supported*)."
   - Reason: LDAP signing alone doesn't stop NTLM relay to LDAPS. Channel binding is the matching control. The policy name, values, events and Windows Server 2025 default all come from Microsoft's page.
   - Evidence: https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-channel-binding

5. **AD CS sources: added the source for the "30 to 40 per cent" claim**
   - Added: [Securing AD CS: Microsoft Defender for Identity's sensor unveiled](https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/securing-ad-cs-microsoft-defender-for-identitys-sensor-unveiled/3980265)
   - Reason: the statistic had no source. The December 2023 post says "we assess that 30-40% of environments with AD CS deployed in their forest, have at least one exploitable misconfiguration of the highest severity". The claim itself is accurate.

6. **CA auditing: audit policy name**
   - Old: "Enable *Audit object access* for Certificate Services in Group Policy"
   - New: "Enable the *Audit Certification Services* advanced audit policy in Group Policy"
   - Reason: "Audit object access" is the legacy category. The setting that produces CA events 4876 to 4900 is the *Audit Certification Services* subcategory.
   - Evidence: https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/dn786422(v=ws.11) (CA audit filter); Microsoft's "Audit Certification Services" policy reference.

7. **Domain controller events 39, 40, 41**
   - Old: "They show certificates that couldn't be mapped to a user in a strong, secure way."
   - New: "They show certificates that couldn't be strongly mapped to a user, predate the user, or carry a different user's SID."
   - Reason: per KB5014754, 39 means no strong mapping, 40 means the certificate predates the user, and 41 means a SID mismatch. The old text described only event 39.
   - Evidence: https://support.microsoft.com/en-us/topic/kb5014754-certificate-based-authentication-changes-on-windows-domain-controllers-ad2c23b0-15d8-4340-a468-4d4f3b188f16

8. **AD FS Tier 0 bullet**
   - Old: "limit admin rights to a group smaller than Domain Admins"
   - New: "limit admin rights to Active Directory and AD FS administrators who need them"
   - Reason: ASD uses "smaller subset than Domain Admins" only for CAs. For AD FS, Microsoft says "Ensure only Active Directory Admins and AD FS Admins have admin rights", and ASD says "only privileged users that require access".
   - Evidence: https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/deployment/best-practices-securing-ad-fs ; ASD AD guide, Appendix A.

9. **AD FS HSM bullet: certificate rotation (added omission)**
   - Added: "ASD recommends rotating token-signing and token-decryption certificates every 12 months, or sooner after a suspected compromise."
   - Reason: this is an ASD Golden SAML mitigation (Appendix A) that the chapter left out.
   - Evidence: ASD AD guide: "Rotate AD FS token-signing and encryption certificates every 12 months, or sooner if an AD FS server has been compromised or suspected to have been compromised."

10. **AD FS event 70**
    - Old: "investigate event 70 (private key export) immediately"
    - New: "investigate event 70 (certificate private key acquired) and event 1007 (certificate exported) immediately"
    - Reason: in ASD's Appendix B, event 70 is "A Certificate Private Key was acquired" and event 1007 is "A certificate was exported". The old text mislabelled event 70.
    - Evidence: ASD AD guide, Appendix B, Table 21.

11. **Entra Connect intro**
    - Old: "Microsoft and ASD both say to harden the Entra Connect server like a domain controller."
    - New: "Microsoft and ASD both say to treat the Entra Connect server as Tier 0, alongside your domain controllers."
    - Reason: both sources say "Tier 0" or "Control Plane", not "like a domain controller".
    - Evidence: https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-install-prerequisites ; ASD AD guide (Tier 0 computer objects).

12. **Cloud Sync guided migration**
    - Old: "A guided migration workflow is available in the Azure public cloud."
    - New: "Microsoft's guided migration tool currently covers only eligible environments (one forest, up to 2,000 in-scope objects, no custom sync rules)."
    - Reason: the tool page names no "Azure public cloud" restriction. Its real limits are eligibility for the current migration wave, one forest, 2,000 or fewer in-scope objects, and no custom sync rules or other blocking features.
    - Evidence: https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/migrate-connect-sync-cloud-sync-tool

13. **Entra Connect admin access**
    - Old: "Limit admin access to a tightly controlled group smaller than Domain Admins."
    - New: "Limit admin access to domain administrators or another tightly controlled group."
    - Reason: Microsoft says "Restrict administrative access to the Microsoft Entra Connect server to only domain administrators or other tightly controlled security groups."
    - Evidence: https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-install-prerequisites

14. **Global Administrator count**
    - Old: "Keep two to eight Global Administrators..."
    - New: "Keep between two and eight Global Administrators... This is the SCuBA baseline's range."
    - Reason: the range comes from CISA SCuBA MS.AAD.7.1v1, not Microsoft, so it now says so.
    - Evidence: https://cisagov.github.io/ScubaGear/PowerShell/ScubaGear/baselines/aad.html

15. **SCuBA app credential lifetimes**
    - Old: "The SCuBA baseline limits app passwords to 180 days and app certificates to 365 days."
    - New: "The SCuBA baseline recommends blocking app passwords, or limiting them to 180 days, and limiting app certificates to 365 days."
    - Reason: MS.AAD.5.5v1, 5.6v1 and 5.7v1 are SHOULD recommendations, and 5.5 first recommends blocking app password addition.
    - Evidence: https://cisagov.github.io/ScubaGear/PowerShell/ScubaGear/baselines/aad.html

## Claims confirmed (no change)

- ASD AD guide is live and says AD is "routinely targeted". Appendix B lists every event cited: DC 4662, 4724, 4738, 4741, 4768, 4769, 5136, 1102; CA 4876, 4886, 4887, 4899, 4900, 1102; AD FS 70, 307, 510, 1007, 1200, 1202; Entra Connect 611, 650, 651, 656, 657, 1102.
- ASD Appendix A: review DCSync rights every 6 months; check sIDHistory weekly; scan for clear-text credentials monthly; 30-character managed passwords; gMSAs; Protected Users and "sensitive and cannot be delegated"; disable Print Spooler; LSA protection; vulnerable driver blocklist; change KRBTGT every 6 months; limit CA access to a group smaller than Domain Admins; HSM for CA keys; application control on CAs; Entra Connect controls (disable soft and hard match, don't sync privileged users); canary objects with event 4662.
- Essential Eight (last reviewed 27 Nov 2023): phishing-resistant MFA for users of online services from ML2; privileged access disabled after 12 months unless revalidated and after 45 days of inactivity; long, unique, unpredictable, managed break-glass, local admin and service account credentials; MFA and privileged access events centrally logged; unsupported OS replaced; separate privileged operating environments. All strategy mappings are correct.
- Windows Server 2012/2012 R2 extended support ended 10 Oct 2023; Windows Server 2016 ends 12 Jan 2027.
- The Windows Server 2025 security baseline disables RC4 for Kerberos (Beyond RC4 blog). KDCSVC events 201 to 209 exist (KB5073381).
- krbtgt: reset twice, waiting 10 hours (the default maximum ticket lifetime) between resets (Forest Recovery Guide).
- Protected Users DC protections need the Windows Server 2012 R2 domain functional level; never add service or computer accounts.
- Windows LAPS manages DSRM passwords; Entra ID backup works with Entra ID Free; legacy Microsoft LAPS is deprecated from Windows 11 23H2.
- New Windows Server 2025 deployments require LDAP signing; upgraded domains keep existing policy; events 2887 and 2889 find unsigned clients.
- SMBv1 isn't installed on Windows Server 2019 through 2025.
- NTLM: enhanced auditing is available now; network NTLM is disabled by default in the next major Windows Server release (subject to change).
- The Security Compliance Toolkit includes the Windows Server 2025 baseline and Policy Analyzer. The Enterprise access model page is live.
- MDI: v3.x sensor on Windows Server 2019 or later; sensors on AD FS but not WAP; sensors on both active and staging Entra Connect servers; no sensor needed on an offline CA; ESC6, ESC7, ESC8, ESC11 and ESC15 assessments need the AD CS sensor. Licences include EMS E5, Microsoft 365 E5, E5 Security (now Microsoft Defender Suite) and standalone.
- ESC classes and remediations match the MDI certificate assessments: ESC1 *Supply in the request*; ESC2 Any Purpose/no EKU; ESC3 enrolment agent restrictions; ESC4 template ACL and owner; ESC6 `certutil -setreg policy\EditFlags -EDITF_ATTRIBUTESUBJECTALTNAME2` then restart; ESC7 *Manage CA* and *Manage Certificates*; ESC8 HTTPS and EPA; ESC11 `IF_ENFORCEENCRYPTICERTREQUEST` (on by default).
- PKI: a one-tier hierarchy isn't recommended (compromising the single CA compromises the whole PKI); a two-tier hierarchy with an offline root is recommended.
- AD FS best practices: keeping servers patched is "the most important security recommendation"; Connect Health (P1/P2) alerts on missing updates; port 80 farm sync restricted to farm, WAP and NLB probes; own OU and GPOs; gMSA; HSM; certificates not on network shares; highest logging level to a SIEM; exact `Set-AdfsProperties` extranet lockout and `Set-AdfsEndpoint ... windowstransport -Proxy $false` commands; minimum proxy endpoints; `federatedIdpMfaBehavior` = `rejectMfaByFederatedIdp`, with the third-party MFA caveat.
- Federation migration: Microsoft recommends PHS and staged rollout; AD FS Rapid Restore Tool; AD FS app migration tool (preview); "Set federation settings on domain" and "Set domain authentication" audit events; remove stale domains.
- Entra Connect: 2.6.84.0 and application-based authentication by 7 April 2027, after which all sync fails; all 1.x versions are non-functional; installers only in the Entra admin center; 2.x versions retire 12 months after a newer release; auto upgrade needs 2.3.20.0; upgraded servers must be switched via the wizard (2.6.84.0 release notes); Windows Server 2025/2022 recommended; .NET 4.7.2; TLS 1.2; no Server Core; Restrict NTLM; LAPS; `BlockSoftMatchEnabled` and `BlockCloudObjectTakeoverThroughHardMatchEnabled` via `Update-MgDirectoryOnPremiseSynchronization`; seamless SSO key rollover every 30 days; Cloud Sync recommended where eligible.
- The directory sync account is excluded from security defaults and isn't affected by mandatory MFA.
- Licensing: Microsoft 365 E3 and Business Premium include P1; E5 includes P2; PIM needs P2 or ID Governance; Conditional Access and Connect Health need P1; ID Protection Free/P1 shows only limited risk information.
- Security defaults block legacy authentication and device code flow; Microsoft says they are "probably not right" for P1/P2 tenants. Per-user MFA is no longer recommended.
- Microsoft-managed CA policies are enabled "no less than 30 days" after creation and include a block device code flow policy with Teams device exceptions.
- The Authentication methods policy migration states end at **Migration Complete** (also SCuBA MS.AAD.3.4).
- Mandatory MFA: Azure portal, Entra and Intune admin centers, Microsoft 365 admin center, Azure CLI, Azure PowerShell and ARM; workload identities are exempt.
- Built-in *Phishing-resistant MFA strength* = Windows Hello for Business or platform credential, FIDO2 security key, certificate-based authentication (multifactor).
- Emergency access: at least two cloud-only `.onmicrosoft.com` accounts; FIDO2 or CBA different from normal admin methods; permanent active Global Administrator; exclude only from CA policies that block or restrict sign-in; validate at least every 90 days; alert on every sign-in.
- Block legacy auth policy: All resources; *Exchange ActiveSync clients* and *Other clients*; *Block access*.
- Consent option label and guest access and invite labels match the portal. SCuBA requires restricted consent, admin consent workflow, admins-only app registration, disabling SMS/voice/email OTP (MS.AAD.3.5v2), PIM approval for Global Administrator, and cloud-only privileged accounts.
- ASD Blueprint Conditional Access page is live and covers CA designs.
