---
title: Active Directory Certificate Services
vendor: microsoft
practice: security
order: 19
---

Root and issuing certification authorities (CAs) and their certificate templates. A bad template lets any domain user get a certificate that signs in as a domain admin; a stolen CA key forges certificates ("Golden Certificate") until you rebuild the PKI.

::: warning
**Microsoft assessed in 2023 that 30 to 40 per cent of AD CS environments have at least one exploitable misconfiguration of the highest severity.**
:::

## Patch

::: checklist
- **Patch every online CA as quickly as domain controllers.** Some template weaknesses close only by patching the CA. See [Current threats](current-threats-microsoft.html#cybersecurity).
- **Run every CA on a supported Windows Server release.** Windows Server 2012 R2 support has ended; Windows Server 2016 extended support ends January 2027.
- **Replace a single-tier PKI with a two-tier hierarchy.** Offline root CA, online subordinate issuing CAs. With one CA, compromising it compromises the whole PKI.
- **Encrypt CA backups; restrict them to backup administrators.** They can contain the CA private key. (E8: regular backups)
:::

## Admin access

::: checklist
- **Treat every CA as Tier 0.** Administer only from jump servers or secure admin workstations, over only the ports administration needs.
- **Limit CA access to a group smaller than Domain Admins, with phishing-resistant MFA.** (E8: multi-factor authentication)
- **Remove *Manage CA* and *Manage Certificates* from unprivileged groups (ESC7).** *Manage Certificates* approves pending requests; *Manage CA* changes CA settings.
- **Remove write, *Full Control* and *Write DACL* on templates from unprivileged groups (ESC4).** Template owner: a privileged, monitored account.
- **Run only AD CS on CA servers, under application control.** Stops credential-theft tools running on the CA. (E8: application control)
:::

## Hardening

::: checklist
- **Turn off *Supply in the request* on templates that allow authentication (ESC1).** If a template must keep it: remove client authentication EKUs, restrict enrolment, require CA certificate manager approval.
- **Remove `EDITF_ATTRIBUTESUBJECTALTNAME2` from every CA (ESC6).** `certutil -setreg policy\EditFlags -EDITF_ATTRIBUTESUBJECTALTNAME2`, then `net stop certsvc & net start certsvc`.
- **Restrict *Any Purpose* / no-EKU and enrolment agent templates (ESC2, ESC3).** Remove enrolment rights for *Authenticated Users*, *Domain Users* and *Everyone*; use enrolment agent restrictions on the CA.
- **Unpublish every template you don't need.** Unpublished templates can't be requested or exploited.
- **Secure or remove HTTP enrolment (ESC8); enforce RPC encryption (ESC11).** Web enrolment: HTTPS with Extended Protection for Authentication. Keep `IF_ENFORCEENCRYPTICERTREQUEST` on (default): `certutil -setreg CA\InterfaceFlags +IF_ENFORCEENCRYPTICERTREQUEST`.
- **Protect CA private keys in a hardware security module (HSM).** HSM keys can't be exported.
- **Keep the root CA offline.** Power it on only to sign subordinate CA certificates and revocation lists.
:::

## Monitoring

::: checklist
- **Turn on CA auditing (off by default).** Group Policy: *Audit Certification Services* advanced audit policy. CA: every option on the **Auditing** tab, or `certutil -setreg CA\AuditFilter 127` and restart certsvc.
- **Centrally log CA events 4876, 4886, 4887, 4899, 4900 and 1102.** Backups, requests and issuance, template changes, audit log clearing.
- **Investigate authentication certificates where the requester doesn't match the subject.** May be a certificate requested for another user.
- **Defender for Identity sensor on online CA servers (Defender for Identity).** Several AD CS posture assessments need it; not needed on an offline root.
- **Investigate domain controller events 39, 40 and 41.** Certificates that couldn't be strongly mapped to a user, predate the user, or carry a different user's SID.
:::

::: sources
**Sources:** [ASD: Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/business-government/detecting-responding-to-threats/detecting-and-mitigating-active-directory-compromises) (AD CS compromise and Golden Certificate) · [Certificate security posture assessments (Defender for Identity)](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates) · [Securing PKI: Planning a CA Hierarchy](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/dn786436(v=ws.11)) · [KB5014754: Certificate-based authentication changes on Windows domain controllers](https://support.microsoft.com/en-us/topic/kb5014754-certificate-based-authentication-changes-on-windows-domain-controllers-ad2c23b0-15d8-4340-a468-4d4f3b188f16) · [Microsoft Defender for Identity sensor prerequisites](https://learn.microsoft.com/en-us/defender-for-identity/deploy/prerequisites) · [Securing AD CS: Microsoft Defender for Identity's sensor unveiled](https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/securing-ad-cs-microsoft-defender-for-identitys-sensor-unveiled/3980265) (2023 misconfiguration estimate)
:::
