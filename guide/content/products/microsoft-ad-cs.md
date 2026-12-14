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
- **Patch from a central platform: deploy Azure Update Manager through Azure Arc for every online CA (billed per Arc-enabled server; no extra charge with Software Assurance attestation, Windows Server pay-as-you-go or Defender for Servers Plan 2).** Same platform and Tier 0 lock-down as domain controllers: Microsoft names CA servers as Tier 0 (dedicated Azure subscription, extension allowlist). Configuration Manager software updates is the on-premises alternative. See [Server, IIS and .NET patching](patch-server-iis-net.html).
- **Patch exploited flaws in hours, not weeks.** Put online CAs on the domain controllers' pre-approved emergency change, not a later ring: some template weaknesses close only by patching the CA. Deploy with an Azure Update Manager one-time update or a Configuration Manager **As soon as possible** deadline; until it lands, apply Microsoft's documented workaround and isolate a compromised CA with Defender for Endpoint. See [Current threats](current-threats-microsoft.html#cybersecurity). ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Run every CA on a supported Windows Server release.** Windows Server 2012 R2 support has ended; Windows Server 2016 extended support ends 12 Jan 2027.
- **Patch issuing CAs one at a time; test issuance before the next.** Same rings as domain controllers. See [Patch and config automation](patch-automation.html).
- **Replace a single-tier PKI with a two-tier hierarchy.** Offline root CA, online subordinate issuing CAs. With one CA, compromising it compromises the whole PKI.
- **Encrypt CA backups; restrict them to backup administrators.** They can contain the CA private key. (E8: regular backups)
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
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Defender for Identity certificate posture assessments (Defender for Identity).** Template assessments (ESC1 in preview, ESC2, ESC3, ESC4) cover every AD CS deployment; CA assessments (ESC6 in preview, ESC7, ESC8, ESC11) and ESC15 need a sensor on an AD CS server; results in Secure Score **Recommended actions**, statuses and scores refresh every 24 hours. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Diff published templates against your approved list; set and record a review interval.** `certutil -CATemplates` on each CA. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Check `EDITF_ATTRIBUTESUBJECTALTNAME2` stays off after every CA change.** `certutil -getreg policy\EditFlags`.
- **Act on Defender for Identity alerts for CA changes (Defender for Identity).** *Suspicious modifications to the AD CS security permissions/settings*; *Suspicious Certificate Authority (CA) certificate and private key theft*.
- **Give every template that keeps a risky setting an owner and an expiry date.** E.g. *Supply in the request* kept with CA certificate manager approval: mark the Secure Score action **Risk accepted** and record owner, reason and expiry in its notes.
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
- **Re-validate the security posture on a schedule (Defender for Identity).** Re-check the certificate assessments in Secure Score and re-review templates with `certutil -CATemplates`, or run PSPKIAudit (third-party, named by ASD for finding ESC1–ESC8); set and record a target; track the trend.
:::

::: sources
**Sources:** [ASD: Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/business-government/detecting-responding-to-threats/detecting-and-mitigating-active-directory-compromises) (AD CS compromise and Golden Certificate) · [Certificate security posture assessments (Defender for Identity)](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates) · [Securing PKI: Planning a CA Hierarchy](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/dn786436(v=ws.11)) · [KB5014754: Certificate-based authentication changes on Windows domain controllers](https://support.microsoft.com/en-us/topic/kb5014754-certificate-based-authentication-changes-on-windows-domain-controllers-ad2c23b0-15d8-4340-a468-4d4f3b188f16) · [Microsoft Defender for Identity sensor prerequisites](https://learn.microsoft.com/en-us/defender-for-identity/deploy/prerequisites) · [Securing AD CS: Microsoft Defender for Identity's sensor unveiled](https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/securing-ad-cs-microsoft-defender-for-identitys-sensor-unveiled/3980265) (2023 misconfiguration estimate)
· [certutil](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/certutil) · [Identity security posture assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-assessment) · [Identity infrastructure security assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/identity-infrastructure) · [Certificates security posture assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates) · [ASD's ACSC alerts and advisories](https://www.cyber.gov.au/alerts-and-advisories) · [MSRC technical security notifications](https://www.microsoft.com/en-us/msrc/technical-security-notifications) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model)
· [ASD: ISM Guidelines for system management (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Azure Update Manager overview](https://learn.microsoft.com/en-us/azure/update-manager/overview) · [Azure Update Manager FAQ](https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq) · [Windows Server Management enabled by Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/windows-server-management-overview) · [Azure Arc security overview (Tier 0 assets)](https://learn.microsoft.com/en-us/azure/azure-arc/servers/security-overview) · [Introduction to software updates (Configuration Manager)](https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction) · [Manually deploy software updates (Configuration Manager)](https://learn.microsoft.com/en-us/intune/configmgr/sum/deploy-use/manually-deploy-software-updates) · [Take response actions on a device](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts) · [Windows Server 2016 lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2016)
· [Defender for Identity classic security alerts](https://learn.microsoft.com/en-us/defender-for-identity/alerts-mdi-classic) · [Defender for Identity XDR security alerts](https://learn.microsoft.com/en-us/defender-for-identity/alerts-xdr) · [PSPKIAudit](https://github.com/GhostPack/PSPKIAudit) (third-party, named by ASD)
:::
