---
title: Hyper-V
vendor: microsoft
practice: hybrid-cloud
order: 11
---


Hyper-V hosts on Windows Server, standalone or clustered, and their VMs. A host can read, copy or change every VM on it: secure it at least as strictly as its most sensitive VM.

## Discover

::: checklist
- **Inventory every host, cluster and VM with versions.** Arc-enable hosts with the other servers ([Windows Server](microsoft-windows-server.html)); per host `Get-VM * | Format-Table Name, Version` (VM configuration version; vTPM needs 7.0+). See [End-of-life hardware and software review](discover-end-of-life.html).
- **Find hosts and guests that aren't onboarded (Defender for Endpoint device discovery).** **Assets > Devices**, **Onboarding status** = **Can be onboarded**.
:::

## Prioritise

::: checklist
- **Mark Hyper-V hosts as critical assets (Microsoft Security Exposure Management).** **Exposure management > Critical assets**: predefined **Hyper-V Server** classification (High); raise hosts that run domain controllers. See [Vulnerability scanning and pen testing](prioritise-vuln-scanning.html).
- **Triage Hyper-V fixes in each Security Update Guide release the same day.** Notifications set up as in [Windows Server](microsoft-windows-server.html); exploited: [Current threats](current-threats-microsoft.html#hyper-v). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Azure Update Manager through Azure Arc for hosts and guests, with Cluster-Aware Updating for clustered hosts (free for Azure VMs; Arc servers billed per server per month unless covered by Arc-enabled ESUs, Defender for Servers Plan 2, Software Assurance, a Windows Server subscription or Windows Server pay-as-you-go).** Update compliance, schedules and one-time installs for every host and VM in one view; Cluster-Aware Updating moves roles off each node, installs from Windows Update or WSUS, restarts it and moves on. Alternative: Configuration Manager software updates. See [Server, IIS and .NET patching](patch-server-iis-net.html).
- **Patch exploited flaws in hours, not weeks.** Pre-approve the emergency change, then start an on-demand Cluster-Aware Updating run (`Invoke-CauRun`) or an Update Manager one-time update; live migration keeps VMs running while each node patches. Until then, apply Microsoft's documented workaround or isolate the host (Defender for Endpoint **Isolate device**; on a Hyper-V host this also cuts network to every VM on it). ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Patch host OS, firmware and drivers on the server schedule.** Vendor firmware and driver guidance; Essential Eight timeframes in [Windows Server](microsoft-windows-server.html). (E8: patch operating systems)
- **Run hosts on a supported Windows Server release.** A 2012 R2 or 2016 host puts every VM at risk. Dates: [Windows Server](microsoft-windows-server.html).
- **Patch guests before production; keep integration services current.** Supported Windows guests get integration services through Windows Update.
- **Back up hosts and VMs where Hyper-V admins can't delete the copies.** Only backup admins can change or delete backups. Encrypt domain controller backups; access for backup admins only. (E8: regular backups)
- **Test restoring VMs to a common point in time.** Include domain controller VMs; part of DR exercises. (E8: regular backups)
- **Patch clusters node by node (Cluster-Aware Updating).** Self-updating mode: `Add-CauClusterRole`; on demand: `Invoke-CauRun`. Each node goes into maintenance mode and its roles move off first. Not for SQL Server availability group nodes. See [Patch and config automation](patch-automation.html).
:::

## Harden

### Admin access

::: checklist
- **Treat hosts that run domain controllers as Tier 0.** Separate hosts, managed by the DC admins, not the virtualisation team; storage out of storage admins' reach. ASD also classes backup servers as Tier 0.
- **Put host management on its own network and adapter.** Dedicated adapter for host management; private network for VM configuration and virtual disk files.
- **Isolate live migration and storage traffic.** Dedicated live migration network (consider IPsec). SMB 3 encryption and a private network for VM storage on SMB shares.
- **Limit host admins to the Hyper-V Administrators group.** VM admins get no rights on the host OS. (E8: restrict administrative privileges)
- **Manage hosts remotely; never use one as a workstation.** No browsing or unneeded software. Local sign-in: Credential Guard (on by default in 2025 for domain-joined hosts that meet requirements).
:::

### Configuration

::: checklist
- **Install hosts as Server Core.** Manage with PowerShell, Hyper-V Manager or Windows Admin Center from an admin workstation.
- **Apply the Windows Server security baseline to every host.** Turn on virtualisation-based protection of code integrity; BitLocker on host volumes that hold VM files.
- **Build generation 2 VMs with Secure Boot.** On by default. Template `Microsoft Windows` for Windows guests, `Microsoft UEFI Certificate Authority` for Linux: `Set-VMFirmware -VMName <vm> -EnableSecureBoot On -SecureBootTemplate MicrosoftUEFICertificateAuthority`. Windows Server 2028 (preview) guests require generation 2.
- **Add a vTPM and use BitLocker inside the guest.** `Set-VMKeyProtector -VMName <vm> -NewLocalKeyProtector`, then `Enable-VMTPM -VMName <vm>`. Moving a vTPM VM to another host needs its key protector updated: plan for clusters and DR.
- **Turn on virtualisation-based security in Windows guests.** Credential Guard in a VM needs generation 2 and a host IOMMU. Protects secrets inside the VM, not from the host.
- **Turn off what you don't use.** No nested virtualisation (`Set-VMProcessor -VMName <vm> -ExposeVirtualizationExtensions $false`) or Discrete Device Assignment in production unless a workload needs it. Don't mount virtual disks from unknown sources on a host.
- **No new Shielded VM or Host Guardian Service deployments.** Guarded Fabric and Shielded VMs no longer developed from Windows Server 2022; Shielded VMs removed in the Windows Server 2028 preview (alternative: Trusted VMs). Plan existing ones around that roadmap.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Defender for Cloud OS baseline assessment on every host (Defender for Servers Plan 2 through Azure Arc; Azure Machine Configuration extension).** Continually compares host settings with the Microsoft cloud security benchmark compute baseline; failures appear under **Vulnerabilities in security configuration on your Windows machines should be remediated (powered by Guest Configuration)** and lower secure score. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Audit hosts against the Azure compute security baseline (Azure Machine Configuration through Azure Arc).** `Windows machines should meet requirements of the Azure compute security baseline`; review **Policy > Compliance**. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Track changes to host software, services, files and registry (Azure Change Tracking and Inventory through Azure Arc).** Included with Windows Server Management enabled by Azure Arc (Software Assurance or pay-as-you-go); needs a Log Analytics workspace. Investigate any change outside an approved change.
- **Give every host baseline exception an owner and an expiry date (Azure Policy exemptions).** `expiresOn` ends the exemption; record requester and approver in `metadata`; revisit regularly.
:::

## Validate

::: checklist
- **EDR on hosts and guests (Microsoft Defender for Servers).** On-premises hosts through Azure Arc; Tier 0 hosts get the Arc agent lock-down in [Windows Server](microsoft-windows-server.html).
- **Send host security logs to your SIEM (Microsoft Sentinel).** Privileged access to hosts; changes to Hyper-V Administrators and local Administrators. (E8: restrict administrative privileges)
- **Alert on failed and missed backup jobs.**
- **Quarterly: review host administrators.** Remove leavers and anyone who no longer needs host access.
- **Confirm every node completed the updating run.** `Get-CauReport -Last -Detailed` after each window; re-run failed nodes. See [Vulnerability management as a service](validate-vmaas.html).
- **Rescan hosts after the window (Defender Vulnerability Management).** Close only when no host appears under the weakness's exposed devices.
- **Re-validate the security posture on a schedule (Defender for Cloud).** Re-run the OS baseline findings per host and the Azure Policy compliance for the baseline assignment; check secure score; set and record a target; track the trend.
:::

::: sources
**Sources:** [Plan for Hyper-V security in Windows Server](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/plan/plan-hyper-v-security-in-windows-server) · [Hyper-V Generation 2 Virtual Machine Security Features](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/generation-2-virtual-machine-security-features) · [Securing Domain Controllers Against Attack](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/securing-domain-controllers-against-attack) · [Features Removed or No Longer Developed in Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server) · [Credential Guard](https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/) · [Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/business-government/detecting-responding-to-threats/detecting-and-mitigating-active-directory-compromises) (ASD) · [Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) (ASD)
· [Upgrade virtual machine version in Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/deploy/upgrade-virtual-machine-version-in-hyper-v-on-windows-or-windows-server) · [Microsoft Defender for Endpoint device discovery overview](https://learn.microsoft.com/en-us/defender-endpoint/device-discovery) · [Critical asset management (Microsoft Security Exposure Management)](https://learn.microsoft.com/en-us/security-exposure-management/critical-asset-management) · [Predefined classifications (Microsoft Security Exposure Management)](https://learn.microsoft.com/en-us/security-exposure-management/predefined-classification-rules-and-levels) · [Cluster-Aware Updating overview](https://learn.microsoft.com/en-us/windows-server/failover-clustering/cluster-aware-updating) · [Get-CauReport](https://learn.microsoft.com/en-us/powershell/module/clusterawareupdating/get-caureport) · [Azure Policy built-in policy definitions](https://learn.microsoft.com/en-us/azure/governance/policy/samples/built-in-policies) · [Machine configuration prerequisites](https://learn.microsoft.com/en-us/azure/governance/machine-configuration/overview/02-setup-prerequisites)
· [Azure Update Manager overview](https://learn.microsoft.com/en-us/azure/update-manager/overview) · [Azure Update Manager FAQ](https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq) · [Deploy updates now (Azure Update Manager)](https://learn.microsoft.com/en-us/azure/update-manager/deploy-updates) · [Introduction to software updates (Configuration Manager)](https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction) · [Take response actions on a device (Defender for Endpoint)](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts) · [Guidelines for system management (ISM December 2026, ASD)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management)
· [Review and remediate OS misconfigurations in Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/apply-security-baseline) · [Overview of Defender for Servers](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-servers-overview) · [Windows Server Management enabled by Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/windows-server-management-overview) · [Azure Policy exemption structure](https://learn.microsoft.com/en-us/azure/governance/policy/concepts/exemption-structure)
:::
