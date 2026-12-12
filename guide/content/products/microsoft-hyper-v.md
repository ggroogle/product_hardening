---
title: Hyper-V
vendor: microsoft
practice: hybrid-cloud
order: 11
---


Hyper-V hosts on Windows Server, standalone or clustered, and their VMs. A host can read, copy or change every VM on it: secure it at least as strictly as its most sensitive VM.

## Patch

::: checklist
- **Patch host OS, firmware and drivers on the server schedule.** Vendor firmware and driver guidance; Essential Eight timeframes in [Windows Server](microsoft-windows-server.html). (E8: patch operating systems)
- **Run hosts on a supported Windows Server release.** A 2012 R2 or 2016 host puts every VM at risk. Dates: [Windows Server](microsoft-windows-server.html).
- **Patch guests before production; keep integration services current.** Supported Windows guests get integration services through Windows Update.
- **Back up hosts and VMs where Hyper-V admins can't delete the copies.** Only backup admins can change or delete backups. Encrypt domain controller backups; access for backup admins only. (E8: regular backups)
- **Test restoring VMs to a common point in time.** Include domain controller VMs; part of DR exercises. (E8: regular backups)
:::

## Admin access

::: checklist
- **Treat hosts that run domain controllers as Tier 0.** Separate hosts, managed by the DC admins, not the virtualisation team; storage out of storage admins' reach. ASD also classes backup servers as Tier 0.
- **Put host management on its own network and adapter.** Dedicated adapter for host management; private network for VM configuration and virtual disk files.
- **Isolate live migration and storage traffic.** Dedicated live migration network (consider IPsec). SMB 3 encryption and a private network for VM storage on SMB shares.
- **Limit host admins to the Hyper-V Administrators group.** VM admins get no rights on the host OS. (E8: restrict administrative privileges)
- **Manage hosts remotely; never use one as a workstation.** No browsing or unneeded software. Local sign-in: Credential Guard (on by default in 2025 for domain-joined hosts that meet requirements).
:::

## Hardening

::: checklist
- **Install hosts as Server Core.** Manage with PowerShell, Hyper-V Manager or Windows Admin Center from an admin workstation.
- **Apply the Windows Server security baseline to every host.** Turn on virtualisation-based protection of code integrity; BitLocker on host volumes that hold VM files.
- **Build generation 2 VMs with Secure Boot.** On by default. Template `Microsoft Windows` for Windows guests, `Microsoft UEFI Certificate Authority` for Linux: `Set-VMFirmware -VMName <vm> -EnableSecureBoot On -SecureBootTemplate MicrosoftUEFICertificateAuthority`. Windows Server 2028 (preview) guests require generation 2.
- **Add a vTPM and use BitLocker inside the guest.** `Set-VMKeyProtector -VMName <vm> -NewLocalKeyProtector`, then `Enable-VMTPM -VMName <vm>`. Moving a vTPM VM to another host needs its key protector updated: plan for clusters and DR.
- **Turn on virtualisation-based security in Windows guests.** Credential Guard in a VM needs generation 2 and a host IOMMU. Protects secrets inside the VM, not from the host.
- **Turn off what you don't use.** No nested virtualisation (`Set-VMProcessor -VMName <vm> -ExposeVirtualizationExtensions $false`) or Discrete Device Assignment in production unless a workload needs it. Don't mount virtual disks from unknown sources on a host.
- **No new Shielded VM or Host Guardian Service deployments.** Guarded Fabric and Shielded VMs no longer developed from Windows Server 2022; Shielded VMs removed in the Windows Server 2028 preview (alternative: Trusted VMs). Plan existing ones around that roadmap.
:::

## Monitoring

::: checklist
- **EDR on hosts and guests (Microsoft Defender for Servers).** On-premises hosts through Azure Arc; Tier 0 hosts get the Arc agent lock-down in [Windows Server](microsoft-windows-server.html).
- **Send host security logs to your SIEM (Microsoft Sentinel).** Privileged access to hosts; changes to Hyper-V Administrators and local Administrators. (E8: restrict administrative privileges)
- **Alert on failed and missed backup jobs.**
- **Quarterly: review host administrators.** Remove leavers and anyone who no longer needs host access.
:::

::: sources
**Sources:** [Plan for Hyper-V security in Windows Server](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/plan/plan-hyper-v-security-in-windows-server) · [Hyper-V Generation 2 Virtual Machine Security Features](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/generation-2-virtual-machine-security-features) · [Securing Domain Controllers Against Attack](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/securing-domain-controllers-against-attack) · [Features Removed or No Longer Developed in Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server) · [Credential Guard](https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/) · [Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/business-government/detecting-responding-to-threats/detecting-and-mitigating-active-directory-compromises) (ASD) · [Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) (ASD)
:::
