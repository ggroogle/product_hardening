---
title: Microsoft identity
short: Microsoft identity
order: 30
eyebrow: Cybersecurity · Microsoft
description: Hardening checklists for Active Directory Domain Services, Certificate Services, Federation Services, Microsoft Entra Connect and Microsoft Entra ID, mapped to the Essential Eight.
---

Identity is the control plane for everything else you run. Whoever controls your domain controllers, certificate authorities, federation servers or Microsoft Entra Connect server can sign in as any user, on-premises and in Microsoft 365. Attackers know this: ASD and its international partners describe Active Directory as "routinely targeted", and many of the persistence techniques they document survive password resets and can bypass multi-factor authentication (MFA). Evicting a determined attacker can mean rebuilding Active Directory.

Work through this page in order of exposure. Start with the at-a-glance table, check which licences you already hold, then use the product checklists. Treat domain controllers, AD CS, AD FS and Entra Connect servers as one Tier 0 estate: a weakness in any of them hands the attacker the rest. Controls are mapped to the [Essential Eight](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) where they apply. Specific security updates and exploited vulnerabilities change often, so they are kept on the [current threats](current-threats-microsoft.html#cybersecurity) page rather than in these checklists.

## At a glance {#at-a-glance}

| Environment | Start with |
|---|---|
| [Active Directory](#active-directory) | Treat domain controllers, AD CS, AD FS and Entra Connect as Tier 0; administer them only from secure admin workstations.<br>Put privileged users in Protected Users and manage local admin passwords with Windows LAPS.<br>Remove RC4 from Kerberos and reset the krbtgt password twice every six months.<br>Replace Windows Server 2012 R2 domain controllers; plan for Windows Server 2016 support ending in January 2027.<br>Encrypt and restrict domain controller backups, and test forest recovery. |
| [Certificate Services](#ad-cs) | Turn off *Supply in the request* on templates that allow client authentication.<br>Remove the `EDITF_ATTRIBUTESUBJECTALTNAME2` flag from every CA.<br>Take template and CA permissions away from unprivileged groups.<br>Keep the root CA offline and protect CA keys in an HSM. |
| [Federation Services](#ad-fs) | Plan your move from AD FS to Entra ID cloud authentication.<br>Run AD FS with a gMSA and protect token-signing keys in an HSM.<br>Set `federatedIdpMfaBehavior` to `rejectMfaByFederatedIdp`.<br>Alert on every change to federation settings. |
| [Entra Connect](#entra-connect) | Upgrade to 2.6.84.0 or later with application-based authentication before 7 April 2027.<br>Harden the sync server as Tier 0.<br>Block soft match and hard match takeover.<br>Never synchronise privileged accounts. |
| [Entra ID](#entra-id) | Block legacy authentication and device code flow.<br>Require phishing-resistant MFA for admins, then everyone.<br>Make admin roles eligible, not permanent (PIM).<br>Keep two cloud-only emergency access accounts.<br>Restrict user consent to apps and lock down guest access. |

## Licensing and add-ons {#add-ons}

Several controls below depend on your licence tier. Microsoft 365 E3 and Microsoft 365 Business Premium include Entra ID P1; Microsoft 365 E5 includes Entra ID P2 and Defender for Identity.

| Capability | Licence | What it does here |
|---|---|---|
| Security defaults | Entra ID Free | Baseline MFA, legacy authentication and device code flow blocking for tenants without Conditional Access. |
| [Conditional Access and authentication strengths](add-ons-microsoft.html#entra-id-p1-p2) | Entra ID P1 | Blocks legacy authentication, requires phishing-resistant MFA and compliant devices. Also needed for Entra Connect Health. |
| [Privileged Identity Management and ID Protection](add-ons-microsoft.html#entra-id-p1-p2) | Entra ID P2 (PIM is also in Entra ID Governance) | Just-in-time admin roles with approval; risk-based policies that block compromised users and risky sign-ins. |
| [Microsoft Defender for Identity](add-ons-microsoft.html#defender-plans) | Microsoft 365 E5, Microsoft Defender Suite (formerly Microsoft 365 E5 Security), EMS E5 or standalone | Sensors on domain controllers, AD CS, AD FS and Entra Connect servers detect attacks and report AD CS misconfigurations. |
| [Microsoft Sentinel](add-ons-microsoft.html#sentinel) | Azure subscription, billed by data volume | Collects domain controller, CA, AD FS and Entra logs in one place and alerts on the events in this page. |
| [Microsoft Secure Score](add-ons-microsoft.html#secure-score) | Included | Lists Defender for Identity posture assessments, including AD CS template and CA misconfigurations. |
| Windows LAPS | Included in Windows | Rotates local administrator and DSRM passwords. Backing up to Entra ID works with Entra ID Free. |

See [Defender for Identity](cybersecurity-microsoft-secops.html#defender-identity) on the security operations page for deploying and tuning sensors.

## On-premises Active Directory Domain Services {#active-directory}

This checklist covers Active Directory Domain Services (AD DS): your domain controllers, the privileged accounts that manage them and the Kerberos, NTLM and LDAP settings they enforce. It applies to every organisation with an on-premises or hybrid domain, including those that synchronise to Microsoft Entra ID.

::: sources
**Sources:** [ASD: Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/business-government/detecting-responding-to-threats/detecting-and-mitigating-active-directory-compromises) (last reviewed September 2026) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Microsoft: Enterprise access model](https://learn.microsoft.com/en-us/security/privileged-access-workstations/privileged-access-access-model) · [Protected Users security group](https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/protected-users-security-group) · [Windows LAPS overview](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview) · [Beyond RC4 for Windows authentication](https://www.microsoft.com/en-us/windows-server/blog/2025/12/03/beyond-rc4-for-windows-authentication) · [KB5073381: Kerberos KDC usage of RC4 (CVE-2026-20833)](https://support.microsoft.com/en-us/kb/5073381) · [Advancing Windows security: disabling NTLM by default](https://techcommunity.microsoft.com/blog/windows-itpro-blog/advancing-windows-security-disabling-ntlm-by-default/4489526) · [LDAP signing overview](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing) · [LDAP channel binding](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-channel-binding) · [Detect, enable, and disable SMBv1, SMBv2, and SMBv3](https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3) · [AD Forest Recovery: reset the krbtgt password](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-reset-the-krbtgt-password) · [Microsoft Security Compliance Toolkit](https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/security-compliance-toolkit-10)
:::

### Patch and lifecycle

::: checklist
- **Replace every domain controller on Windows Server 2012 or 2012 R2.** Their extended support ended on 10 October 2023, so they get no security fixes. Replace unsupported operating systems (Essential Eight: patch operating systems).
- **Plan to move domain controllers off Windows Server 2016.** Extended support ends in January 2027; after that, fixes come only through paid Extended Security Updates.
- **Install Windows security updates on domain controllers within the Essential Eight timeframes.** Use the fixed releases on the [current threats](current-threats-microsoft.html#cybersecurity) page, and patch exploited flaws first.
- **Apply the Microsoft security baseline for your Windows Server release.** Use the Security Compliance Toolkit to compare your domain controller GPOs with the baseline. The Windows Server 2025 baseline disables RC4 for Kerberos.
- **Back up domain controllers, encrypt the backups and restrict them to backup administrators.** A domain controller backup contains every password hash, so protect it like a domain controller (Essential Eight: regular backups).
- **Keep a written forest recovery plan and test it.** Follow Microsoft's AD Forest Recovery Guide, and test restoration as part of disaster recovery exercises. Enable the Active Directory Recycle Bin.
:::

### Lock down administration

::: checklist
- **Adopt a tiered admin model and treat identity servers as Tier 0.** Tier 0 includes domain controllers, AD CS, AD FS, Entra Connect and backup servers. Tier 0 credentials must never be used on lower-tier systems (Essential Eight: restrict administrative privileges).
- **Administer Tier 0 only from privileged access workstations or jump servers.** Privileged accounts must not browse the web or read email, and must not sign in to user workstations.
- **Keep Domain Admins, Enterprise Admins and Administrators membership to a minimum.** Review accounts with DCSync rights every six months. Revalidate privileged access every 12 months and disable it after 45 days of inactivity.
- **Add privileged users to Protected Users and mark them as sensitive.** Set *Account is sensitive and cannot be delegated*. Domain controller protections need the Windows Server 2012 R2 domain functional level or later. Never add service or computer accounts.
- **Manage local administrator and DSRM passwords with Windows LAPS.** Credentials for local admin, break-glass and service accounts must be long, unique, unpredictable and managed. Legacy Microsoft LAPS is deprecated; migrate to Windows LAPS and its encrypted password storage.
- **Run services as group Managed Service Accounts (gMSAs).** gMSAs get long, automatically rotated passwords. Where a gMSA isn't possible, use a unique managed password of at least 30 characters. Keep service accounts out of privileged groups.
:::

### Harden the configuration

::: checklist
- **Move Kerberos to AES and remove RC4 dependencies.** Windows updates from April 2026 change the domain controller default to AES-SHA1 only for accounts without an explicit setting, and updates from July 2026 remove the temporary rollback setting. Find RC4 use in events 4768 and 4769 and KDCSVC events 201 to 209, then set `msDS-SupportedEncryptionTypes` or reset passwords on accounts that only have RC4 keys.
- **Reset the krbtgt password twice, every six months.** Also do it after any suspected compromise. Wait at least the maximum ticket lifetime (10 hours by default) between the two resets.
- **Require Kerberos pre-authentication and minimise service principal names on user accounts.** This blocks AS-REP roasting and reduces Kerberoasting targets. Give accounts with SPNs AES encryption and minimum privileges.
- **Set `ms-DS-MachineAccountQuota` to 0 and remove unconstrained delegation.** Standard users then can't add computers to the domain. Where delegation is needed, use resource-based constrained delegation.
- **Run only AD DS on domain controllers and protect LSASS.** Install no other applications, disable the Print Spooler service, run LSASS in protected mode (LSA protection) and apply Microsoft's vulnerable driver blocklist.
- **Require LDAP signing on every domain controller.** New Windows Server 2025 deployments require it by default; earlier releases and upgraded domains don't. Find unsigned clients with events 2887 and 2889 before you enforce it. Then set *Domain controller: LDAP server channel binding token requirements* to *Always* once events 3039, 3074 and 3075 show clients are ready (new Windows Server 2025 deployments default to *When supported*).
- **Disable NTLMv1 and SMBv1, and reduce NTLM everywhere.** Windows Server 2019 to 2025 don't install SMBv1. Use enhanced NTLM auditing to find NTLM use now; Microsoft plans to disable network NTLM by default in the next major Windows Server release.
:::

### Monitor and detect

::: checklist
- **Centrally log the domain controller events in ASD's Appendix B.** Include 4662, 4724, 4738, 4741, 4768, 4769, 5136 and 1102. Centrally log privileged access and group management events, and protect the logs from deletion (Essential Eight: restrict administrative privileges).
- **Deploy Defender for Identity sensors on every domain controller (Defender for Identity).** Use the v3.x sensor on Windows Server 2019 or later. Review its posture assessments in Secure Score.
- **Check the `sIDHistory` attribute weekly and alert on changes to `msDS-KeyCredentialLink`.** Unexpected values signal SID History and Shadow Credentials persistence. Enable *Audit Directory Service Changes*.
- **Remove Group Policy Preference passwords from SYSVOL.** Scan for credentials stored in clear text at least monthly.
- **Watch for Golden Ticket signs.** Service ticket requests (4769) with no matching ticket-granting ticket request (4768), RC4 tickets and unusual ticket lifetimes all deserve investigation.
- **Place canary objects in Active Directory.** Deny read access to decoy objects and alert on event 4662 for their GUIDs; any read attempt indicates enumeration.
:::

## Active Directory Certificate Services {#ad-cs}

This checklist covers Active Directory Certificate Services (AD CS): your root and issuing certification authorities (CAs) and the certificate templates they publish. A misconfigured template can let any domain user obtain a certificate that signs in as a domain admin, and a stolen CA key lets an attacker forge certificates ("Golden Certificate") until you rebuild the PKI. Microsoft assessed in 2023 that 30 to 40 per cent of environments with AD CS have at least one exploitable misconfiguration of the highest severity.

::: sources
**Sources:** [ASD: Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/business-government/detecting-responding-to-threats/detecting-and-mitigating-active-directory-compromises) (AD CS compromise and Golden Certificate) · [Certificate security posture assessments (Defender for Identity)](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates) · [Securing PKI: Planning a CA Hierarchy](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/dn786436(v=ws.11)) · [KB5014754: Certificate-based authentication changes on Windows domain controllers](https://support.microsoft.com/en-us/topic/kb5014754-certificate-based-authentication-changes-on-windows-domain-controllers-ad2c23b0-15d8-4340-a468-4d4f3b188f16) · [Microsoft Defender for Identity sensor prerequisites](https://learn.microsoft.com/en-us/defender-for-identity/deploy/prerequisites) · [Securing AD CS: Microsoft Defender for Identity's sensor unveiled](https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/securing-ad-cs-microsoft-defender-for-identitys-sensor-unveiled/3980265) (2023 misconfiguration estimate)
:::

### Patch and lifecycle

::: checklist
- **Install security updates on every online CA as quickly as on domain controllers.** Some AD CS template weaknesses can only be closed by patching the CA. See [current threats](current-threats-microsoft.html#cybersecurity).
- **Run every CA on a supported Windows Server release.** Windows Server 2012 R2 support has ended and Windows Server 2016 extended support ends in January 2027.
- **Replace a single-tier PKI with a two-tier hierarchy.** Microsoft recommends an offline root CA and online subordinate issuing CAs; with one CA, a compromise of that CA means a compromise of the whole PKI.
- **Encrypt CA backups and restrict them to backup administrators.** A CA backup can contain the CA's private key, so it needs the same protection as the CA (Essential Eight: regular backups).
:::

### Lock down administration

::: checklist
- **Treat every CA as a Tier 0 server.** Administer CAs only from jump servers or secure admin workstations, using only the ports administration needs.
- **Limit CA access to a group smaller than Domain Admins.** Require phishing-resistant MFA for those administrators (Essential Eight: multi-factor authentication).
- **Remove *Manage CA* and *Manage Certificates* rights from unprivileged groups (ESC7).** With *Manage Certificates*, a user can approve pending requests; with *Manage CA*, they can change CA settings.
- **Remove write, *Full Control* and *Write DACL* rights on templates from unprivileged groups (ESC4).** Make each template's owner a privileged, monitored account.
- **Run only AD CS on CA servers and enforce application control.** Application control stops credential-theft tools from running on the CA (Essential Eight: application control).
:::

### Harden the configuration

::: checklist
- **Turn off *Supply in the request* on templates that allow authentication (ESC1).** If a template must keep it, remove client authentication EKUs, restrict enrolment and require CA certificate manager approval.
- **Remove the `EDITF_ATTRIBUTESUBJECTALTNAME2` flag from every CA (ESC6).** It lets requesters add any subject alternative name on every template. Run `certutil -setreg policy\EditFlags -EDITF_ATTRIBUTESUBJECTALTNAME2`, then restart Certificate Services.
- **Restrict templates with *Any Purpose* or no EKU, and enrolment agent templates (ESC2, ESC3).** Remove enrolment rights for *Authenticated Users*, *Domain Users* and *Everyone*, and use enrolment agent restrictions on the CA.
- **Unpublish every certificate template you don't need.** A template that isn't published can't be requested or exploited.
- **Secure or remove HTTP enrolment endpoints (ESC8) and enforce RPC encryption (ESC11).** Web enrolment must require HTTPS and Extended Protection for Authentication. Keep `IF_ENFORCEENCRYPTICERTREQUEST` turned on.
- **Protect CA private keys in a hardware security module (HSM).** Keys held in an HSM can't be exported and stolen.
- **Keep the root CA offline.** Power the root on only to sign subordinate CA certificates and revocation lists.
:::

### Monitor and detect

::: checklist
- **Turn on CA auditing.** Enable the *Audit Certification Services* advanced audit policy in Group Policy, and enable every option on the CA's **Auditing** tab. AD CS auditing is off by default.
- **Centrally log CA events 4876, 4886, 4887, 4899, 4900 and 1102.** These record backups, certificate requests and issuance, template changes and audit log clearing.
- **Investigate authentication certificates where the requester doesn't match the subject.** A mismatch can mean someone requested a certificate for another user.
- **Deploy Defender for Identity sensors on online CA servers (Defender for Identity).** Several AD CS posture assessments need the sensor on the CA; you don't need one on an offline root.
- **Investigate domain controller events 39, 40 and 41.** They show certificates that couldn't be strongly mapped to a user, predate the user, or carry a different user's SID.
:::

## Active Directory Federation Services {#ad-fs}

This checklist covers Active Directory Federation Services (AD FS) and the Web Application Proxy (WAP) servers that publish it. If you federate Microsoft 365 with AD FS, an attacker who steals the token-signing key can forge sign-ins as any user ("Golden SAML") and bypass MFA. AD FS servers belong in Tier 0.

::: note
**Microsoft recommends moving to cloud authentication.** Microsoft's migration guidance recommends password hash synchronisation (PHS) for cloud authentication, with staged rollout to test before you convert domains. Moving apps and sign-in to Microsoft Entra ID lets you decommission AD FS and remove the token-signing key as a target. Until then, protect AD FS with the checklist below.
:::

::: sources
**Sources:** [Best practices for securing AD FS and Web Application Proxy](https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/deployment/best-practices-securing-ad-fs) · [Migrate from federation to cloud authentication](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/migrate-from-federation-to-cloud-authentication) · [Best practices to migrate applications and authentication to Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/architecture/migration-best-practices) · [Monitor changes to federation configuration](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-monitor-federation-changes) · [ASD: Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/business-government/detecting-responding-to-threats/detecting-and-mitigating-active-directory-compromises) (Golden SAML)
:::

### Patch and lifecycle

::: checklist
- **Plan and fund your migration from AD FS to Entra ID authentication.** Use staged rollout for users, and the AD FS application migration tooling to move relying party apps. Decommission the farm once no authentication uses it.
- **Keep AD FS and WAP servers current with security updates.** Microsoft calls this the most important AD FS security recommendation. WAP servers face the internet, so patch them within the Essential Eight timeframes for internet-facing servers. See [current threats](current-threats-microsoft.html#cybersecurity).
- **Move AD FS off unsupported Windows Server releases.** Windows Server 2012 R2 support has ended and Windows Server 2016 extended support ends in January 2027.
- **Monitor AD FS health and missing updates with Entra Connect Health (Entra ID P1).** It alerts when an AD FS or WAP server is missing an important update.
- **Back up the AD FS configuration and protect the backup.** Use the AD FS Rapid Restore Tool, encrypt the backups and restrict them to backup administrators.
:::

### Lock down administration

::: checklist
- **Treat AD FS servers as Tier 0.** Administer them only from secure admin workstations or jump servers, and limit admin rights to Active Directory and AD FS administrators who need them.
- **Run the AD FS service as a group Managed Service Account (gMSA).** Use it for AD FS only. This protects it from Kerberoasting and removes manual password management.
- **Manage AD FS server local administrator passwords with Windows LAPS.** Reduce local Administrators group membership on every AD FS server.
- **Put AD FS servers in their own OU with their own GPOs.** GPOs that apply to AD FS servers should apply to nothing else, so a GPO change elsewhere can't take over AD FS.
- **Restrict network access to AD FS servers with the host firewall.** Allow farm synchronisation on port 80 only between farm members, WAP servers and your load balancer's health probes.
:::

### Harden the configuration

::: checklist
- **Protect token-signing and token-decryption keys in an HSM.** Never store AD FS certificates on a network share, and set reminders to renew them before they expire. ASD recommends rotating token-signing and token-decryption certificates every 12 months, or sooner after a suspected compromise.
- **Make Entra ID always perform MFA for federated users.** Set `federatedIdpMfaBehavior` to `rejectMfaByFederatedIdp` so a compromised AD FS can't claim MFA was done. Don't use this setting if you do MFA for federated users with a third-party provider.
- **Turn on AD FS extranet lockout.** For example, `Set-AdfsProperties -EnableExtranetLockout $true -ExtranetLockoutThreshold 15 -ExtranetObservationWindow (New-TimeSpan -Minutes 30)`.
- **Disable the WS-Trust `windowstransport` endpoints on the proxy.** Exposed to the internet, they let password attacks bypass lockout. Use `Set-AdfsEndpoint -TargetAddressPath /adfs/services/trust/2005/windowstransport -Proxy $false` and repeat for `/13/windowstransport`.
- **Publish only the proxy endpoints you need.** If AD FS serves only Microsoft 365, limit the WAP to Microsoft's minimum endpoint set.
- **Run only AD FS on AD FS servers.** Remove unneeded protocols, roles and Windows features, and keep endpoint protection running.
:::

### Monitor and detect

::: checklist
- **Set AD FS logging to the highest level and send it to your SIEM (Microsoft Sentinel).** Correlate AD FS logs with domain controller and Entra ID sign-in logs.
- **Alert on Golden SAML indicators.** Centrally log AD FS events 70, 307, 510, 1007, 1200 and 1202, and investigate event 70 (certificate private key acquired) and event 1007 (certificate exported) immediately. Correlate AD FS token issuance with Entra ID sign-ins to spot forged tokens.
- **Alert on every change to federation settings in Entra ID.** Send audit logs to Log Analytics and alert on *Set federation settings on domain* and *Set domain authentication*. Periodically remove stale or unrecognised domains.
- **Deploy Defender for Identity sensors on AD FS servers (Defender for Identity).** Install them on the federation servers; WAP servers don't need them.
:::

## Microsoft Entra Connect and Cloud Sync {#entra-connect}

This checklist covers Microsoft Entra Connect Sync and Microsoft Entra Cloud Sync, which synchronise your Active Directory users, groups and password hashes to Microsoft Entra ID. An attacker who controls the sync server can change users in Entra ID, and an attacker in Active Directory can abuse matching features to take over cloud accounts. Microsoft and ASD both say to treat the Entra Connect server as Tier 0, alongside your domain controllers.

::: warning
**Entra Connect Sync stops working on 7 April 2027 if you haven't upgraded.** Every server must run version 2.6.84.0 or later and use application-based authentication by that date; after it, all synchronisation fails until you upgrade. All 1.x versions are already unsupported and no longer synchronise.
:::

::: sources
**Sources:** [Hardening updates for Microsoft Entra Connect Sync](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/harden-update-ad-fs-pingfederate) · [Microsoft Entra Connect: Version release history](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/reference-connect-version-history) · [Microsoft Entra Connect: Prerequisites and hardware](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-install-prerequisites) · [Microsoft Entra Connect Sync service features](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-syncservice-features) · [What is Microsoft Entra Cloud Sync?](https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/what-is-cloud-sync) · [ASD: Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/business-government/detecting-responding-to-threats/detecting-and-mitigating-active-directory-compromises) (Microsoft Entra Connect compromise)
:::

### Patch and lifecycle

::: checklist
- **Upgrade every Entra Connect Sync server to 2.6.84.0 or later before 7 April 2027.** Then run the wizard and choose **Configure application-based authentication to Microsoft Entra ID**; upgrading alone doesn't switch existing servers.
- **Keep upgrading after the deadline.** Each 2.x version retires 12 months after a newer one is released. Turn on auto upgrade (it needs 2.3.20.0 or later), and upgrade staging servers too.
- **Download Entra Connect Sync only from the Microsoft Entra admin center.** Current installers are available only there.
- **Run Entra Connect on Windows Server 2025 or 2022 with .NET Framework 4.7.2 and TLS 1.2.** It needs the full GUI; Server Core isn't supported.
- **Move to Entra Cloud Sync if it supports your scenarios.** Microsoft recommends Cloud Sync where you're eligible, and new sync features arrive there. Microsoft's guided migration tool currently covers only eligible environments (one forest, up to 2,000 in-scope objects, no custom sync rules).
:::

### Lock down administration

::: checklist
- **Harden the Entra Connect server as Tier 0.** Administer it only from privileged access workstations or jump servers, using only the ports administration needs.
- **Limit admin access to domain administrators or another tightly controlled group.** Use dedicated privileged accounts that never browse the web or read email.
- **Manage the server's local administrator password with Windows LAPS.** Local administrator credentials must be long, unique, unpredictable and managed (Essential Eight: restrict administrative privileges).
- **Never synchronise privileged accounts to Entra ID.** Use separate cloud-only accounts for Entra ID administration, so an AD compromise doesn't extend to the cloud.
- **Use the directory synchronisation account only for synchronisation.** Security defaults and mandatory MFA don't apply to it, so never use it for anything else.
:::

### Harden the configuration

::: checklist
- **Block soft matching in your tenant.** Set `BlockSoftMatchEnabled` with `Update-MgDirectoryOnPremiseSynchronization`. Turn it off only while you match existing cloud accounts or complete a hybrid join, then turn it back on.
- **Block hard match takeover of cloud-managed objects.** Set `BlockCloudObjectTakeoverThroughHardMatchEnabled`. Without it, an attacker in AD can take over a cloud account and overwrite its password hash.
- **Deny NTLM authentication on the Entra Connect server.** Use the *Network security: Restrict NTLM* policies.
- **Run only Entra Connect on the sync server.** Install no other applications or services.
- **Roll over the seamless SSO Kerberos decryption key at least every 30 days.** If you use seamless SSO, the `AZUREADSSO` computer account's key must be rolled over manually.
:::

### Monitor and detect

::: checklist
- **Deploy Defender for Identity sensors on active and staging Entra Connect servers (Defender for Identity).** Microsoft says to install sensors on both, not just the active server.
- **Monitor synchronisation with Entra Connect Health (Entra ID P1).** Act on its alerts promptly; a sync server that stops synchronising also stops passing on disabled accounts and password changes.
- **Centrally log the Entra Connect server events in ASD's Appendix B.** Include 611, 650, 651, 656, 657 and 1102.
- **Alert on changes to tenant domains and federation settings.** Use the *Set federation settings on domain* and *Set domain authentication* audit events, and remove stale or unrecognised domains.
:::

## Microsoft Entra ID {#entra-id}

This checklist covers your Microsoft Entra ID tenant: authentication methods, Conditional Access, privileged roles, emergency access, app consent and guest access. It applies whether your users are cloud-only or synchronised from Active Directory. The CISA SCuBA Entra ID baseline and ASD's Blueprint for Secure Cloud both set out a recommended configuration; use them to check your tenant.

::: sources
**Sources:** [CISA SCuBA Microsoft Entra ID baseline](https://cisagov.github.io/ScubaGear/PowerShell/ScubaGear/baselines/aad.html) · [ASD's Blueprint for Secure Cloud: Conditional Access](https://blueprint.asd.gov.au/design/platform/identity/conditional-access/) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Block legacy authentication with Conditional Access](https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-block-legacy-authentication) · [Conditional Access authentication strengths](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-authentication-strengths) · [Manage emergency access admin accounts](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access) · [Microsoft-managed Conditional Access policies](https://learn.microsoft.com/en-us/entra/identity/conditional-access/managed-policies) · [Security defaults](https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults) · [Plan for mandatory Microsoft Entra MFA](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-mandatory-multifactor-authentication) · [Configure how users consent to applications](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-user-consent) · [Configure external collaboration](https://learn.microsoft.com/en-us/entra/external-id/external-collaboration-settings-configure) · [Microsoft Entra licensing](https://learn.microsoft.com/en-us/entra/fundamentals/licensing)
:::

### Keep current and supported

::: checklist
- **Use Conditional Access rather than security defaults if you have Entra ID P1.** Microsoft says security defaults are probably not right for P1 or P2 tenants. Disable security defaults only when your replacement Conditional Access policies are ready.
- **Replace per-user MFA with Conditional Access (Entra ID P1).** Microsoft no longer recommends per-user MFA.
- **Review Microsoft-managed Conditional Access policies before they switch on.** Microsoft creates them in report-only mode and turns them on no less than 30 days later. Exclude your emergency access accounts.
- **Complete the move to the Authentication methods policy.** Set **Manage migration** to **Migration Complete** so only the Authentication methods policy applies.
- **Move automation off user accounts to workload identities.** Mandatory MFA now applies to the Azure portal, Entra and Intune admin centers, the Microsoft 365 admin center, Azure CLI, Azure PowerShell and the Azure Resource Manager API. Use managed identities or service principals for scripts.
:::

### Lock down administration

::: checklist
- **Require phishing-resistant MFA for every admin role (Conditional Access, Entra ID P1).** Use the built-in *Phishing-resistant MFA strength*: Windows Hello for Business or platform credential, FIDO2 security keys, or multifactor certificate-based authentication (Essential Eight: multi-factor authentication).
- **Use separate cloud-only accounts for administration.** Don't give admin roles to synchronised accounts or to the account a person uses for email (Essential Eight: restrict administrative privileges).
- **Keep between two and eight Global Administrators and use least-privileged roles.** This is the SCuBA baseline's range. Assign finer-grained roles such as User Administrator or Exchange Administrator wherever they cover the task.
- **Make privileged roles eligible, not permanent (Privileged Identity Management, Entra ID P2).** Require approval to activate Global Administrator. This is just-in-time administration (Essential Eight: restrict administrative privileges).
- **Keep at least two cloud-only emergency access accounts.** Use the `.onmicrosoft.com` domain, phishing-resistant FIDO2 passkeys or certificate-based authentication that differ from normal admin methods, and a permanent active Global Administrator assignment. Exclude them only from Conditional Access policies that block or restrict sign-in.
- **Test emergency access accounts at least every 90 days.** Check they can sign in under your current policies, and update the list of people authorised to use them.
- **Require admins to sign in from managed, compliant devices (Conditional Access with Intune).** Privileged users need a separate privileged operating environment.
:::

### Harden the configuration

::: checklist
- **Block legacy authentication for every user (Conditional Access, Entra ID P1).** Target all resources, client apps *Exchange ActiveSync clients* and *Other clients*, and grant *Block access*. Tenants without P1 get this from security defaults.
- **Require phishing-resistant MFA for all users (Conditional Access, Entra ID P1).** Phishing-resistant MFA for users of online services is required from Essential Eight Maturity Level Two. Until every user is ready, require at least MFA for everyone.
- **Block device code flow except where you need it (Conditional Access, Entra ID P1).** Attackers abuse it for phishing. Scope exceptions narrowly, for example to Teams Rooms devices.
- **Disable SMS, voice call and email one-time passcode methods.** Remove them in the Authentication methods policy once users have stronger methods.
- **Block high-risk users and require MFA for risky sign-ins (ID Protection, Entra ID P2).** Use the user risk and sign-in risk conditions in Conditional Access.
- **Restrict user consent and app registration.** Choose *Allow user consent for apps from verified publishers, for selected permissions* or turn user consent off, enable the admin consent workflow, and allow only admins to register applications.
- **Lock down guest access.** Set *Guest user access is restricted to properties and memberships of their own directory objects (most restrictive)* and *Only users assigned to specific admin roles can invite guest users*. Limit invitations to approved domains and review cross-tenant access settings.
:::

### Monitor and detect

::: checklist
- **Send Entra sign-in and audit logs to your SIEM (Microsoft Sentinel).** Use diagnostic settings to a Log Analytics workspace. Centrally log successful and failed MFA events (Essential Eight: multi-factor authentication).
- **Alert on every emergency access account sign-in.** Treat each alert as an incident and review what the account did.
- **Alert on privileged role assignments and Global Administrator activations (Privileged Identity Management, Entra ID P2).** Review eligible and active assignments to highly privileged roles.
- **Review risky users and risky sign-ins regularly (ID Protection, Entra ID P2).** P1 and Free tenants see only limited risk information.
- **Review enterprise app permissions and app credentials regularly.** Look for high-privilege permissions you didn't approve. The SCuBA baseline recommends blocking app passwords, or limiting them to 180 days, and limiting app certificates to 365 days.
- **Assess your tenant against the CISA SCuBA Entra ID baseline.** CISA's free ScubaGear tool reports where your tenant differs; ASD's Blueprint gives Australian-specific Conditional Access designs.
:::
