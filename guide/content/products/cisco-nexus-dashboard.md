---
title: Nexus Dashboard and ACI
vendor: cisco
practice: hybrid-cloud
order: 8
---

The Nexus Dashboard cluster, plus the ACI fabrics and APIC controllers it manages. Treat Nexus Dashboard and APIC as tier 0 systems.

## Patch

::: checklist
- **Upgrade Nexus Dashboard to the fixed release in the latest hardening advisory.** Some older trains get no fix and need a migration to a newer train; check early. Fixed releases: [Current threats](current-threats-cisco.html#hybrid-cloud).
- **Keep APIC and fabric switch software in step.** NX-OS hardening advisories can cover ACI-mode switches; upgrade to the fixed ACI release in the latest advisory.
- **Push shields to eligible switches in managed-mode NX-OS fabrics (Cisco Live Protect).** Nexus Dashboard supports Live Protect on fabrics deployed in managed mode only. Needs telemetry, and Intersight connectivity or air-gapped shield upload. ACI-mode support isn't documented. Check with Cisco for current device support.
- **Back up the cluster and APIC off-box; validate the backups.** Scheduled Nexus Dashboard encrypted remote backups and APIC configuration backups, or [Backup Assure](add-ons-cisco.html#backup-assure) (third-party).
- **Yearly: test a cluster restore.**
:::

## Cluster

::: checklist
- **Management interfaces on an isolated out-of-band network.** Nexus Dashboard and APIC, never the internet. The Nexus Dashboard data interface still has to reach the fabrics.
- **Replace the self-signed certificate with a CA-signed one.**
- **Enable peer certificate checks for every fabric.** `Verify Peer Certificate` at fabric onboarding.
- **Minimum TLS 1.2 (1.3 where clients allow); trim weak ciphers.** Minimum TLS version (default TLSv1.2, option TLSv1.3) is set separately from the SSL cipher list. Trim weak TLS and SSH ciphers, MACs and key exchanges.
- **Short idle and session timeouts.** Web session timeout defaults to 20 minutes; shorten if policy requires.
:::

## Admin access

::: checklist
- **Central sign-in with MFA (Cisco Duo, Cisco ISE).** OIDC IdP (Okta or Microsoft Entra ID) with Duo, TACACS+ (ISE), RADIUS or LDAP over SSL; map roles by AV pair. Duo is the only supported MFA client, via the OIDC IdP. APIC: Duo MFA from 5.0(1), plus TACACS+, LDAP, RADIUS, SAML and OAuth 2.0.
- **A security domain and narrow role per team.** Scoped to the fabrics and objects they run.
- **Full admin for a named few only.**
- **Hold fabric credentials in a vault integration.** External credential store such as CyberArk, not the cluster.
- **One vaulted break-glass local admin.** Only when the identity provider is unreachable.
:::

## Monitoring

::: checklist
- **Audit and event logs to your SIEM (Splunk); APIC TACACS+ accounting to Cisco ISE.**
- **Alert on admin logins and policy changes.** Especially contracts, VRFs and admin roles.
- **Daily: check fabric anomalies and compliance in Nexus Dashboard.** Catches config drift early.
- **Keep ACI VRFs in enforced mode (default); alert on any change.** An unenforced VRF lets every endpoint reach every other.
- **Quarterly: review users, roles and security domains.**
:::

::: sources
**Sources:** [Configuring Users, Roles, and Security, Release 4.3.1](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/configuring-users-and-security.html) · [Managing Certificates in your Nexus Dashboard, Release 4.3.1](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-certificates.html) · [Cisco ACI Hardening](https://www.cisco.com/c/en/us/td/docs/dcn/whitepapers/cisco-aci-hardening.html)
:::
