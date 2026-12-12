---
title: Active Directory Federation Services
vendor: microsoft
practice: security
order: 20
---

AD FS and the Web Application Proxy (WAP) servers that publish it. A stolen token-signing key forges sign-ins as any user and bypasses MFA ("Golden SAML"). AD FS servers are Tier 0.

## Patch

::: checklist
- **Plan and fund migration from AD FS to Entra ID cloud authentication.** Microsoft recommends password hash synchronisation (PHS); use staged rollout to test before converting domains, and the AD FS application migration tooling for relying party apps. Decommission the farm once nothing authenticates through it; that removes the token-signing key as a target.
- **Keep AD FS and WAP servers current.** Microsoft's most important AD FS recommendation. WAP is internet-facing: patch within the Essential Eight timeframes for internet-facing servers. See [Current threats](current-threats-microsoft.html#cybersecurity).
- **Move AD FS off unsupported Windows Server releases.** Windows Server 2012 R2 support has ended; Windows Server 2016 extended support ends 12 Jan 2027.
- **Track AD FS health and missing updates (Entra Connect Health, Entra ID P1).** Alerts when an AD FS or WAP server misses an important update.
- **Back up the AD FS configuration with the AD FS Rapid Restore Tool.** Encrypt backups; restrict them to backup administrators.
:::

## Admin access

::: checklist
- **Treat AD FS servers as Tier 0.** Administer only from secure admin workstations or jump servers. Admin rights only for the AD and AD FS administrators who need them.
- **Run the AD FS service as a dedicated group Managed Service Account (gMSA).** AD FS only. Resists Kerberoasting; no manual password management.
- **Windows LAPS for AD FS local administrator passwords.** Minimise local Administrators membership on every AD FS server.
- **Own OU and own GPOs for AD FS servers.** Those GPOs apply to nothing else, so a GPO change elsewhere can't take over AD FS.
- **Restrict network access with the host firewall.** Farm synchronisation (port 80) only between farm members, WAP servers and the load balancer's health probes.
:::

## Hardening

::: checklist
- **Token-signing and token-decryption keys in an HSM.** Never store AD FS certificates on a network share; set renewal reminders before expiry. Rotate both every 12 months (ASD), or sooner after a suspected compromise.
- **Make Entra ID always perform MFA for federated users.** `federatedIdpMfaBehavior` = `rejectMfaByFederatedIdp`: `Update-MgDomainFederationConfiguration -DomainId <domain> -InternalDomainFederationId <id> -FederatedIdpMfaBehavior rejectMfaByFederatedIdp`. Not if a third-party provider does MFA for federated users.
- **Turn on extranet lockout.** Example: `Set-AdfsProperties -EnableExtranetLockout $true -ExtranetLockoutThreshold 15 -ExtranetObservationWindow (New-TimeSpan -Minutes 30)`.
- **Disable the WS-Trust `windowstransport` endpoints on the proxy.** `Set-AdfsEndpoint -TargetAddressPath /adfs/services/trust/2005/windowstransport -Proxy $false`; repeat for `/adfs/services/trust/13/windowstransport`. Exposed, they let password attacks bypass lockout.
- **Publish only the proxy endpoints you need.** AD FS for Microsoft 365 only: Microsoft's minimum endpoint set.
- **Run only AD FS on AD FS servers.** Remove unneeded protocols, roles and Windows features; keep endpoint protection running.
:::

## Monitoring

::: checklist
- **Highest AD FS logging level, sent to your SIEM (Microsoft Sentinel).** `Set-AdfsProperties -AuditLevel Verbose`, plus security auditing: *Generate security audits* right for the service account, `auditpol.exe /set /subcategory:"Application Generated" /failure:enable /success:enable`, and **Success audits** / **Failure audits** in the federation service properties. Correlate with domain controller and Entra ID sign-in logs.
- **Alert on Golden SAML indicators.** Centrally log events 70, 307, 510, 1007, 1200 and 1202. Investigate 70 (certificate private key acquired) and 1007 (certificate exported) immediately. Correlate AD FS token issuance with Entra ID sign-ins to spot forged tokens.
- **Alert on every federation settings change in Entra ID.** Audit logs to Log Analytics; alert on *Set federation settings on domain* and *Set domain authentication*. Periodically remove stale or unrecognised domains.
- **Defender for Identity sensors on AD FS servers (Defender for Identity).** Federation servers only; WAP servers don't need them.
:::

::: sources
**Sources:** [Best practices for securing AD FS and Web Application Proxy](https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/deployment/best-practices-securing-ad-fs) · [Migrate from federation to cloud authentication](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/migrate-from-federation-to-cloud-authentication) · [Best practices to migrate applications and authentication to Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/architecture/migration-best-practices) · [Monitor changes to federation configuration](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-monitor-federation-changes) · [ASD: Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/business-government/detecting-responding-to-threats/detecting-and-mitigating-active-directory-compromises) (Golden SAML)
:::
