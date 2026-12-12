---
title: Web appliance
vendor: cisco
practice: security
order: 17
---

Secure Web Appliance (formerly WSA), hardware or virtual. It sees all web traffic and often holds the decryption key: lock down management and run it as an authenticated, decrypting proxy.

## Patch

::: checklist
- **Upgrade AsyncOS to a supported, fixed release.** [Current threats](current-threats-cisco.html#cybersecurity).
- **Keep URL, reputation and malware engines updating.** Check that automatic updates succeed.
- **Replace x90 S-Series; plan x95 and x96 refreshes.** S190, S390 and S690 support ended 30 June 2024. x95 support ends 31 March 2029. x96 support ends 30 June 2031; replaced by S198, S398 and S698.
- **Subscribe the web appliance team to Cisco PSIRT alerts for Secure Web Appliance.**
- **Back up the config off the appliance after every change.** `System Administration > Configuration File`.
:::

## Management access

::: checklist
- **Manage only through M1.** M1 on a dedicated management network, with split routing enabled.
- **Keep the admin portal off the proxy interfaces.** Unreachable from the networks users browse from.
- **HTTPS and SSH only for management; disable HTTP and FTP.**
- **Central admin auth with MFA (Cisco Duo).** Named logins; no shared accounts.
- **Change the default admin password; one named account per admin.**
:::

## Hardening

::: checklist
- **Require user authentication; never run an open proxy.** Ties every request to a user for policy and logs.
- **Kerberos preferred; never basic auth without credential encryption.** NTLM can stay as fallback for non-domain-joined devices.
- **Decrypt HTTPS; pass through only trusted sites.** `Security Services > HTTPS Proxy`. Keep the pass-through list short.
- **Generate the decryption key on the appliance; sign its CSR with your enterprise CA.** Never move the key off the appliance; no self-signed root.
- **Invalid server certificates: at least Decrypt, never Monitor; drop revoked.** Decrypt shows users a block page and logs the error.
:::

## Monitoring

::: checklist
- **Access logs to your SIEM (Splunk) in W3C format.** The Splunk Add-on for Cisco WSA reads them as `cisco:wsa:w3c`.
- **Track the share of HTTPS traffic decrypted.** A falling share means more uninspected traffic.
- **Alert on malware blocks and policy bypass attempts.** Repeats from one user or device can mean infection.
- **Alert on admin logins and config changes.** Investigate any change not matched to a planned task.
- **Quarterly: review policies and bypass lists.**
:::

::: sources
**Sources:** [Cisco Secure Web Appliance Best Practices](https://www.cisco.com/c/en/us/support/docs/security/secure-web-appliance/220375-use-secure-web-appliance-best-practices.html) · [User Guide for AsyncOS 16.0 for Cisco Secure Web Appliance](https://www.cisco.com/c/en/us/td/docs/security/wsa/wsa-16-0/user-guide/swa-userguide-16-0.html)
:::
