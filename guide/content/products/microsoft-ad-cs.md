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

## Discover

::: checklist
- **Inventory every enterprise CA and every template in AD.** `certutil -ADCA`; `certutil -ADTemplate`. See [Attack surface and asset discovery](discover-attack-surface.html).
- **Record the templates each CA publishes.** `certutil -config <host>\<CA name> -CATemplates`.
- **Find online CA servers without a Defender for Identity sensor (Defender for Identity).** Secure Score recommended action **Unmonitored ADCS servers**.
:::

## Prioritise

::: checklist
- **Work the certificate posture assessments first (Defender for Identity).** Secure Score **Recommended actions**: e.g. **Edit misconfigured certificate templates ACL (ESC4)**, **Edit misconfigured Certificate Authority ACL (ESC7)**, **Enforce encryption for RPC certificate enrollment interface (ESC11)**. Template assessments need no CA sensor; CA assessments do.
- **Triage each new AD CS or Windows Server advisory against the CA inventory the same day.** Security Update Guide Notifications; CISA KEV; [Current threats](current-threats-microsoft.html#cybersecurity). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch every online CA as quickly as domain controllers.** Some template weaknesses close only by patching the CA. See [Current threats](current-threats-microsoft.html#cybersecurity).
- **Run every CA on a supported Windows Server release.** Windows Server 2012 R2 support has ended; Windows Server 2016 extended support ends 12 Jan 2027.
- **Replace a single-tier PKI with a two-tier hierarchy.** Offline root CA, online subordinate issuing CAs. With one CA, compromising it compromises the whole PKI.
- **Encrypt CA backups; restrict them to backup administrators.** They can contain the CA private key. (E8: regular backups)
- **Patch issuing CAs one at a time; test issuance before the next.** Use the same ring and emergency change as domain controllers. See [Patch and config automation](patch-automation.html).
:::

## Harden

### Admin access

::: checklist
- **Treat every CA as Tier 0.** Administer only from jump servers or secure admin workstations, over only the ports administration needs.
- **Limit CA access to a group smaller than Domain Admins, with phishing-resistant MFA.** (E8: multi-factor authentication)
- **Remove *Manage CA* and *Manage Certificates* from unprivileged groups (ESC7).** *Manage Certificates* approves pending requests; *Manage CA* changes CA settings.
- **Remove write, *Full Control* and *Write DACL* on templates from unprivileged groups (ESC4).** Template owner: a privileged, monitored account.
- **Run only AD CS on CA servers, under application control.** Stops credential-theft tools running on the CA. (E8: application control)
:::

### Configuration

::: checklist
- **Turn off *Supply in the request* on templates that allow authentication (ESC1).** If a template must keep it: remove client authentication EKUs, restrict enrolment, require CA certificate manager approval.
- **Remove `EDITF_ATTRIBUTESUBJECTALTNAME2` from every CA (ESC6).** `certutil -setreg policy\EditFlags -EDITF_ATTRIBUTESUBJECTALTNAME2`, then `net stop certsvc & net start certsvc`.
- **Restrict *Any Purpose* / no-EKU and enrolment agent templates (ESC2, ESC3).** Remove enrolment rights for *Authenticated Users*, *Domain Users* and *Everyone*; use enrolment agent restrictions on the CA.
- **Unpublish every template you don't need.** Unpublished templates can't be requested or exploited.
- **Secure or remove HTTP enrolment (ESC8); enforce RPC encryption (ESC11).** Web enrolment: HTTPS with Extended Protection for Authentication. Keep `IF_ENFORCEENCRYPTICERTREQUEST` on (default): `certutil -setreg CA\InterfaceFlags +IF_ENFORCEENCRYPTICERTREQUEST`.
- **Protect CA private keys in a hardware security module (HSM).** HSM keys can't be exported.
- **Keep the root CA offline.** Power it on only to sign subordinate CA certificates and revocation lists.
- **Diff published templates against your approved list; set and record a review interval.** `certutil -CATemplates` on each CA. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Check `EDITF_ATTRIBUTESUBJECTALTNAME2` stays off after every CA change.** `certutil -getreg policy\EditFlags`.
:::

## Validate

::: checklist
- **Turn on CA auditing (off by default).** Group Policy: *Audit Certification Services* advanced audit policy. CA: every option on the **Auditing** tab, or `certutil -setreg CA\AuditFilter 127` and restart certsvc.
- **Centrally log CA events 4876, 4886, 4887, 4899, 4900 and 1102.** Backups, requests and issuance, template changes, audit log clearing.
- **Investigate authentication certificates where the requester doesn't match the subject.** May be a certificate requested for another user.
- **Defender for Identity sensor on online CA servers (Defender for Identity).** Several AD CS posture assessments need it; not needed on an offline root.
- **Investigate domain controller events 39, 40 and 41.** Certificates that couldn't be strongly mapped to a user, predate the user, or carry a different user's SID.
- **Confirm each certificate assessment closes after the fix (Defender for Identity).** Secure Score action status **Completed**; exposed entities clear within minutes, scores within 24 hours. See [Vulnerability management as a service](validate-vmaas.html).
- **Test the issuance alert in a lab.** Request a certificate for another user from a test template; confirm event 4887 reaches the SIEM and raises an alert. See [MDR and managed SOC](validate-mdr.html).
:::

::: sources
**Sources:** [ASD: Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/business-government/detecting-responding-to-threats/detecting-and-mitigating-active-directory-compromises) (AD CS compromise and Golden Certificate) · [Certificate security posture assessments (Defender for Identity)](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates) · [Securing PKI: Planning a CA Hierarchy](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/dn786436(v=ws.11)) · [KB5014754: Certificate-based authentication changes on Windows domain controllers](https://support.microsoft.com/en-us/topic/kb5014754-certificate-based-authentication-changes-on-windows-domain-controllers-ad2c23b0-15d8-4340-a468-4d4f3b188f16) · [Microsoft Defender for Identity sensor prerequisites](https://learn.microsoft.com/en-us/defender-for-identity/deploy/prerequisites) · [Securing AD CS: Microsoft Defender for Identity's sensor unveiled](https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/securing-ad-cs-microsoft-defender-for-identitys-sensor-unveiled/3980265) (2023 misconfiguration estimate)
· [certutil](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/certutil) · [Identity security posture assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-assessment) · [Identity infrastructure security assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/identity-infrastructure) · [Certificates security posture assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates) · [ASD's ACSC alerts and advisories](https://www.cyber.gov.au/alerts-and-advisories) · [MSRC technical security notifications](https://www.microsoft.com/en-us/msrc/technical-security-notifications) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model)
:::
