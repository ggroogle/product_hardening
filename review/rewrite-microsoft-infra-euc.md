# Rewrite log: Microsoft infrastructure and EUC pages (12 Dec 2026)

Condensed to the December 2026 page format (pilot: `cisco-catalyst-standalone.md`). Front matter and `::: sources` blocks are byte-identical to the originals. All `.html` / anchor link targets are unchanged. Every backticked setting/cmdlet from the originals is still present (checked by script). Originals are backed up at `/tmp/claude-1000/s/042437175325/scratchpad/orig/` (scratchpad, not durable).

General changes on every page: one-line scope paragraph; warning cut to one line; `::: note` boxes removed; groups renamed to Patch / Admin access / Hardening / Monitoring; "why" sentences cut; Essential Eight mappings shortened to `(E8: ...)`; licence moved into the bold action's brackets where it was in the trailing mapping; dates shortened (e.g. "13 Oct 2026").

## Control counts

| File | Before | After | Notes |
|---|---|---|---|
| microsoft-windows-server.md | 25 | 25 | None merged or removed. The baseline and App Control content stays in one control (as in the original), not split, to keep Hardening at 7. |
| microsoft-hyper-v.md | 20 | 21 | +1: the `::: note` on Guarded Fabric/Shielded VMs became the control **No new Shielded VM or Host Guardian Service deployments** (Hardening). |
| microsoft-sql-server.md | 22 | 22 | None |
| microsoft-azure.md | 25 | 25 | None. The first group is renamed from "Govern and keep current" to **Governance and patch**, not "Patch", because it mostly covers management groups and policy. |
| microsoft-windows-11.md | 24 | 24 | None |
| microsoft-intune.md | 23 | 23 | None |
| microsoft-virtual-desktops.md | 20 | 20 | None |
| **Total** | **159** | **160** | |

No controls merged or removed.

Explanations cut as "why" text (no specific facts lost), for example: the Server Core attack-surface rationale; "a silent backup failure is often found only during an incident" (Hyper-V); "these are the changes an attacker makes first" (Azure); "an attacker who steals one local password can't reuse it" (Win 11); "A device with an active threat then loses access" (Intune); "or the security settings will silently disappear" (AVD).

## Added items (12 commands): need expert review

| # | File / control | Added | Evidence |
|---|---|---|---|
| 1 | windows-server / Windows Server 2025 SMB client controls | `Set-SmbClientConfiguration -RequireEncryption $true` | Fetched learn.microsoft.com/windows-server/storage/file-server/configure-smb-client-require-encryption, which shows this exact command (WS2025 / Win 11 24H2). |
| 2 | same | `Set-SmbClientConfiguration -BlockNTLM $true` | Fetched .../smb-ntlm-blocking, which shows this exact command. |
| 3 | same | `Set-SmbClientConfiguration -Smb2DialectMin SMB311` | Fetched .../manage-smb-dialects: the page's syntax is `-Smb2DialectMin {... SMB311}`, with the example `-Smb2DialectMax SMB311 -Smb2DialectMin SMB311`. |
| 4 | hyper-v / Gen 2 VMs with Secure Boot | `Set-VMFirmware -VMName <vm> -EnableSecureBoot On -SecureBootTemplate MicrosoftUEFICertificateAuthority` | From knowledge, not fetched. This is the standard Hyper-V module cmdlet; the template names are `MicrosoftWindows` and `MicrosoftUEFICertificateAuthority`. |
| 5 | hyper-v / vTPM | `Set-VMKeyProtector -VMName <vm> -NewLocalKeyProtector` | From knowledge, not fetched. This is the documented step before Enable-VMTPM on a non-guarded host. |
| 6 | hyper-v / vTPM | `Enable-VMTPM -VMName <vm>` | From knowledge, not fetched. Standard Hyper-V module cmdlet. |
| 7 | hyper-v / Turn off what you don't use | `Set-VMProcessor -VMName <vm> -ExposeVirtualizationExtensions $false` | From knowledge, not fetched. This parameter controls nested virtualisation. |
| 8 | sql-server / Windows authentication | `CHECK_POLICY = ON` (the T-SQL equivalent of `Enforce password policy`) | From knowledge, not fetched. CREATE/ALTER LOGIN option. |
| 9 | sql-server / sa disabled | `ALTER LOGIN sa DISABLE;` | From knowledge, not fetched. |
| 10 | sql-server / xp_cmdshell | `EXEC sp_configure 'xp_cmdshell', 0; RECONFIGURE;` plus the note "advanced option: needs `show advanced options` = 1" | From knowledge, not fetched. Matches the cited xp_cmdshell configuration page. |
| 11 | azure / Key Vault | `az keyvault update --name <vault> --enable-purge-protection true` | From knowledge, not fetched. Azure CLI parameter. Note: purge protection can't be turned off once enabled. |
| 12 | windows-11 / VBS running check | `Get-CimInstance -Namespace root\Microsoft\Windows\DeviceGuard -ClassName Win32_DeviceGuard` (the original named only the WMI class) | From knowledge, not fetched. This is the query in the Credential Guard docs. |

Other wording added: "GPO" context on Windows Server RDP; "SMB 3.1.1" wording kept next to `SMB311`. No new facts.

## Things in the originals that looked wrong or need checking (not changed)

1. **windows-server, SMB signing default.** The page says Windows Server 2025 requires *outbound* signing by default. This matches the cited "Control SMB signing behavior" page ("Windows Server 2025 requires outbound SMB signing only"). But the cited "SMB security hardening" page says that from Windows 11 24H2 and Windows Server 2025, "all outbound and inbound SMB connections are now required to be signed by default". Microsoft's two pages conflict. The guide's wording matches the more specific page and is probably right. Kept as is; the control still tells readers to require both directions.
2. **windows-server, Hotpatch "no extra cost" through Arc.** I suspected this was wrong, because Arc hotpatch was a paid subscription at launch. I checked the Hotpatch page (updated 8 Sep 2026): it says "Azure Arc-enabled Hotpatch for Windows Server 2025 is now available at no extra cost." The guide is correct. No action needed.
3. **azure, "Check backup security levels".** The original says "Excellent only with irreversible immutability or soft delete and multi-user authorisation". The "or" is ambiguous. As I recall Microsoft's definition, Excellent needs locked immutability, always-on soft delete *and* MUA. Kept the original wording verbatim; please verify against the Azure Backup security levels page.
4. **sql-server, Defender for SQL Servers on Machines "SQL Server 2012 and later".** Not verified. SQL Server 2012 is long out of support. Check the currently supported versions list.
5. **virtual-desktops, "`Every time` only works on the Windows Cloud Login app".** Not verified; please check against the AVD Conditional Access page.
6. **windows-server, Arc ESU "Connected Machine agent 1.62 or later"**, and **intune, baseline versions "Windows 26H2, Microsoft 365 Apps for Enterprise 2512, Edge 139"**: version-specific facts that go stale quickly. Not verified in this pass.
