=== Slide 1 ===
Cisco SecurityCall to Action
Security Guidance
December 2026

=== Slide 2 ===
Cisco Architectures
Networking
Catalyst (Stand alone)
Catalyst Center
Catalyst Dashboard
Meraki Dashboard
Data Centre
Nexus (Stand alone)
Nexus Dashboard
UCS Servers
Security
Firewalls
Remote Access
Email Gateway
Web Appliance
Collaboration
Call Manager (On-Prem)
Webex Calling (Cloud)
Webex Dedicated Instance
Webex Contact Centre
Cisco Video Devices
Calling Edge (Gateways)
SECURITY ADD-ONS	Cisco Duo	Cisco ISE	Cisco Splunk	plus per-architecture security

=== Slide 3 ===
NetworkProtection

=== Slide 4 ===
[TABLE]
ENVIRONMENT | CONTROLS TO CHECK
Catalyst (Stand alone) | Authenticate admins with TACACS+ via ISE. Remove shared local logins. Disable HTTP, Telnet and Smart Install. Enforce SNMPv3 and management ACLs. Run the recommended IOS XE release. Apply Live Protect shields until patched. Back up configs with Backup Assure.
Catalyst Center | Authenticate admins via ISE with role-based access. Enforce golden images and compliance checks. Rotate device credentials. Keep the appliance current. Back up with Backup Assure. Deploy Live Protect shields from Security Advisories.
Catalyst Dashboard | Put Dashboard admins on SSO with MFA. Harden monitored switches one by one; monitoring alone does not secure them. Schedule firmware upgrades in Dashboard. Deploy Live Protect shields from Security Advisories.
Meraki Dashboard | Enforce SAML SSO with MFA and login IP ranges. Limit organisation admins. Scope and rotate API keys. Lock local status pages. Schedule firmware upgrades.
[/TABLE]
Network Services
Review each environment by how it is run. Controls change with the management model.
The same Catalyst switch needs a different approach to hardening when standalone, under Catalyst Center, or in Dashboard.

=== Slide 5 ===
[TABLE]
SECURITY ADD-ON | HOW IT HELPS | ALSO PROTECTS
Duo | Enforces MFA on Catalyst Center and Meraki Dashboard admin logins, and on switch logins through ISE | Data Centre, Security, Collaboration
ISE | Gives standalone switches one TACACS+ login and command log. Enforces 802.1X on Catalyst and Meraki access ports. | Data Centre, Security, Collaboration
Secure Network Analytics | Uses flow records from Catalyst switches and Meraki MX to detect scanning, data theft and unusual traffic | Networking only
Live Protect | Shields Smart Switches and 9800 controllers from new CVEs without a reboot. Retire each shield once patched. | Data Centre
Backup Assure | Backs up Catalyst Center, ISE and IOS XE switches. Validates every backup so a restore works. | Data Centre, Security, Collaboration
Splunk | Centralises switch, Catalyst Center and Meraki Dashboard logs. Alerts on admin changes. | Data Centre, Security, Collaboration
[/TABLE]
Network Services Security
Deploy these on every network, however it is managed.
Duo, ISE and Splunk also protect Data Centre, Security and Collaboration. One deployment covers all four.

=== Slide 6 ===
Network Security Checklist

=== Slide 7 ===
Secure Every Standalone Catalyst Switch
Sources: Cisco IOS XE Software Hardening Guide; Cisco IOS XE Software Security Hardening Release, August 2026
PATCH AND LIFECYCLE
Run the recommended IOS XE release on every switch
Replace 2960-X, 3650 and 3850 past end of support
Verify image signatures and boot in install mode
Apply Live Protect shields until each fix is in
Back up configs with Backup Assure; diff each change
LOCK DOWN MANAGEMENT
Authenticate admins with ISE TACACS+ and Duo MFA
Keep one local fallback account with a type 9 secret
Allow SSH v2 only, from the management subnet
Disable HTTP, Telnet and Smart Install (no vstack)
Use SNMPv3 with an ACL; remove default communities
HARDEN THE SWITCH
Confirm the default CoPP policy is attached
Enforce 802.1X or MAB on every access port via ISE
Turn on DHCP snooping and Dynamic ARP Inspection
Enable BPDU guard and port security on access ports
Shut unused ports and park them in a blackhole VLAN
MONITOR AND DETECT
Sync time with authenticated NTP
Send syslog and command accounting to Splunk
Alert on config changes, reloads and new admins
Export NetFlow to Secure Network Analytics
Review local accounts and port configs each quarter

=== Slide 8 ===
Secure Every Catalyst Center
Sources: Cisco Catalyst Center Security Best Practices Guide; Cisco Catalyst Center Administrator Guide
PATCH AND LIFECYCLE
Keep Catalyst Center on a current supported release
Use Security Advisories to find exposed devices
Push golden images to every switch with SWIM
Deploy Live Protect shields from Security Advisories
Encrypt and protect backups with Backup Assure.
LOCK DOWN THE APPLIANCE
Keep it on a private network behind a firewall
Separate the management and enterprise interfaces
Replace the self-signed certificate with your CA's
Restrict outbound access through an HTTPS proxy
Disable SFTP compatibility mode where possible
CONTROL ADMIN ACCESS
Authenticate admins via ISE with Duo MFA
Limit SUPER-ADMIN to a named few; use narrower roles
Keep one local break-glass admin in a vault
Rotate the device CLI and SNMP credentials it uses
Scope API and integration accounts to minimum roles
MONITOR AND DETECT
Send audit logs and syslog to Splunk
Alert on admin changes and template pushes
Review security advisories in Catalyst Center weekly
Report switches that fail compliance or image checks
Review roles, users and API access each quarter

=== Slide 9 ===
Secure Every Catalyst Dashboard
Sources: Meraki Organization Settings and Live Protect guides; Cisco advisory cisco-sa-iosxe_infodis-6J847uEB
PATCH AND LIFECYCLE
Schedule firmware upgrades for managed switches
Patch monitored switches on the CLI; Dashboard won't
Use Security Advisories to find affected switches
Deploy Live Protect shields from Security Advisories
Fix the Meraki tunnel flaw on Catalyst 9200 and 9300
SECURE DASHBOARD ACCESS
Sign admins in with SAML SSO and Duo MFA
Keep at least two full org admins on your domain
Enforce 2FA and login IP ranges on local accounts
Scope admins to the networks they run
Keep one local emergency admin in a vault
HARDEN THE SWITCHES
Move monitored switches to Cloud Config where possible
Apply the standalone checklist to monitored switches
Enforce 802.1X access policies with ISE
Turn on DHCP guard, DAI and STP guard on access ports
Shut unused ports and isolate guest and IoT ports
MONITOR AND DETECT
Review the change log for unexpected changes
Send switch event logs and syslog to Splunk
Alert on config changes and switches going offline
Review API keys and integrations every quarter
Review admins and their scope every quarter

=== Slide 10 ===
Secure Every Meraki Organisation
Sources: Meraki Organization Settings; Managing Dashboard Administrators and Permissions; Meraki Large Scale Design Best Practice
SECURE DASHBOARD ACCESS
Sign admins in with SAML SSO and Duo MFA
Force 2FA, lockout and idle timeout for local admins
Limit local admin logins to company IP ranges
Keep two full org admins on a domain you control
Give partners scoped access and remove it after
PROTECT THE API
Disable the Dashboard API where it is not used
Issue API keys from service accounts, not people
Restrict API keys to known source IP ranges
Store keys in a vault and rotate them on a schedule
Review OAuth integrations and webhooks every quarter
HARDEN THE NETWORK
Schedule firmware upgrades on every network
Turn on IPS and malware protection on every MX
Use WPA3 or 802.1X with ISE on corporate SSIDs
Enforce 802.1X access policies on MS switch ports
Lock local status pages with a password
MONITOR AND DETECT
Review the change log for unexpected changes
Send event logs and syslog to Splunk
Alert on new admins and SAML or login setting changes
Alert on rogue access points and offline devices
Review admins, roles and scope every quarter

=== Slide 11 ===
Data Centre Protection

=== Slide 12 ===
[TABLE]
ENVIRONMENT | CONTROLS TO CHECK
Nexus (Stand alone) | Authenticate admins with TACACS+ via ISE; no shared logins. Isolate mgmt0. Disable NX-API and Bash if unused. Apply SNMPv3 and CoPP. Run the recommended NX-OS release. Enable Live Protect and apply shields until each fix is installed.
Nexus Dashboard | Authenticate admins with TACACS+ and role-based access. Keep VRFs in enforced mode. Use out-of-band management only. Back up Nexus Dashboard and APIC with Backup Assure. Push Live Protect shields across the fabric.
UCS Servers | Change CIMC default passwords. Disable IPMI over LAN. Isolate the management network. Keep firmware current through Intersight. Put Intersight admins on SSO with MFA.
[/TABLE]
Secure Data Centre
Review each environment by how it is run. Lock down management first.
Nexus runs standalone or from Nexus Dashboard; UCS runs from Intersight. Isolate mgmt0, the APIC and every CIMC.

=== Slide 13 ===
[TABLE]
SECURITY ADD-ON | HOW IT HELPS | ALSO PROTECTS
Duo | Enforces MFA on Nexus Dashboard, APIC, Intersight and UCS Manager admin logins | Networking, Security, Collaboration
ISE | Gives standalone Nexus switches and APIC one TACACS+ login and command log | Networking, Security, Collaboration
Secure Workload | Microsegments workloads, so one compromised server cannot reach the rest | Data Centre only
Hypershield | Enforces policy in smart switches and hosts to shield unpatched workloads until they are fixed | Data Centre only
Live Protect | Shields Nexus 9000 switches from new CVEs without a reboot, deployed from Nexus Dashboard. Retire once patched. | Networking
Backup Assure | Backs up Nexus Dashboard and APIC. Validates every backup so a rebuild works. | Networking, Security, Collaboration
Splunk | Centralises NX-OS, Nexus Dashboard and Intersight logs. Alerts on admin and fabric changes. | Networking, Security, Collaboration
[/TABLE]
Secure Data Centre Add-Ons
Deploy these in every data centre, from one Nexus pair to a full fabric.
Secure Workload and Hypershield protect the workloads. Duo, ISE and Splunk protect admin access.

=== Slide 14 ===
Data Centre Checklist

=== Slide 15 ===
Secure Every Standalone Nexus Switch
Sources: Cisco NX-OS Software Hardening Guide; Cisco Nexus 9000 NX-OS Security Configuration Guide 10.6(x); NX-OS Live Protect shield release notes
PATCH AND LIFECYCLE
Run the recommended NX-OS release for each model
Check each switch in the Cisco Software Checker
Enable Live Protect and apply shields until patched
Replace Nexus models past end of support
Back up configs off the switch and test a restore
LOCK DOWN MANAGEMENT
Keep management on mgmt0 in the management VRF
Authenticate admins with ISE TACACS+ and Duo MFA
Assign least-privilege roles; remove shared logins
Limit SSH and SNMP to the management subnet
Keep one break-glass local account in a vault
HARDEN THE SWITCH
Apply the strict CoPP profile and watch for drops
Disable NX-API, Bash and Telnet where unused
Bind NX-API to the management VRF with TLS 1.2
Use SNMPv3 only; turn off unused features
Authenticate routing peers and NTP sources
MONITOR AND DETECT
Sync time with NTP and send syslog to Splunk
Log every command through TACACS+ accounting
Alert on admin logins and configuration changes
Treat Live Protect shield hits as attack signals
Review accounts and roles every quarter

=== Slide 16 ===
Secure Every Nexus Dashboard
Sources: Cisco Nexus Dashboard Users, Roles and Security 4.3.1; Managing Certificates in Nexus Dashboard 4.2.1; Nexus Dashboard Hardening Guide
PATCH AND LIFECYCLE
Upgrade Nexus Dashboard to a fixed, supported release
Keep APIC and fabric switch software in step
Push Live Protect shields across the fabric
Back up the cluster and APIC with Backup Assure
Test a restore of the cluster every year
LOCK DOWN THE CLUSTER
Keep the management interface off the internet
Replace the self-signed certificate with a CA one
Turn on peer certificate checks for every fabric
Remove ciphers older than TLS 1.2
Set short idle and session timeouts
CONTROL ADMIN ACCESS
Sign admins in through LDAPS or OIDC with Duo MFA
Give each team a security domain and narrow role
Limit full admin to a few named people
Hold fabric credentials in a vault integration
Keep one break-glass local admin in a vault
MONITOR AND DETECT
Send audit and event logs to Splunk
Alert on admin logins and policy changes
Check fabric anomalies and compliance daily
Keep ACI VRFs enforced; alert on any change
Review users, roles and domains every quarter

=== Slide 17 ===
Secure Every UCS Server
Sources: Cisco Compute Security Hardening Guide for Standalone Systems; Cisco Compute Intersight Hardening Guide; Cisco IPMI security guidance
PATCH AND LIFECYCLE
Update CIMC, BIOS and firmware through Intersight
Upgrade UCS Manager and fabric interconnects
Replace servers and FIs past end of support
Enable UEFI Secure Boot on every server
Back up UCS Manager and Intersight policies
LOCK DOWN MANAGEMENT
Change every CIMC default password
Put CIMC and UCS Manager on an isolated network
Disable IPMI over LAN and Serial over LAN if unused
Disable HTTP, SNMPv1 and v2c, and unused services
Replace self-signed CIMC and UCSM certificates
CONTROL ADMIN ACCESS
Sign Intersight admins in with SSO and Duo MFA
Authenticate UCSM and CIMC admins centrally
Give each team a narrow Intersight role
Set claimed servers to Intersight-only control
Keep one break-glass local admin in a vault
MONITOR AND DETECT
Send CIMC, UCSM and Intersight logs to Splunk
Alert on admin logins and policy changes
Track advisories and drift in Intersight
Alert on KVM and virtual media sessions
Review accounts and roles every quarter

=== Slide 18 ===
Security ApplianceProtection

=== Slide 19 ===
[TABLE]
ENVIRONMENT | CONTROLS TO CHECK
Firewall | Patch for ArcaneDoor and the 2025 exploited flaws. Block ASDM and SSH from the internet. Use AAA, not shared local accounts. Replace end-of-support 5500-X. Back up FMC with Backup Assure.
Remote Access | Enforce MFA on every connection. Enable threat detection to block password spraying. Lock default connection profiles. Check device posture before access.
Email gateway | Run Anti-Spam engine 3.13.3-118 or later. Keep admin and quarantine pages off the internet. Enforce SPF, DKIM and DMARC. Put admins on SSO with MFA.
Web Appliance | Restrict the admin interface to the management network. Authenticate users; no open proxy. Inspect HTTPS where policy allows. Run a current AsyncOS release.
[/TABLE]
Secure Security
Patch internet-facing appliances first. A compromised edge device puts the attacker inside.
Secure Email Gateway has had three exploited flaws since September.
Source: Cisco security advisories for CVE-2026-76461 (Sept), CVE-2026-76519 (Oct) and CVE-2026-131530 (Dec 2026)

=== Slide 20 ===
[TABLE]
SECURITY ADD-ON | HOW IT HELPS | ALSO PROTECTS
Duo | Enforces MFA on every VPN connection and every firewall and gateway admin login | Networking, Data Centre, Collaboration
ISE | Checks VPN user posture. Centralises firewall admin authentication. | Networking, Data Centre, Collaboration
Secure Access | Replaces the internet-facing VPN with zero trust access | Security only
Email Threat Defense | Protects Microsoft 365 mail in the cloud, alongside or instead of the gateway | Security only
XDR | Correlates firewall, email and endpoint alerts into one incident | Security only
Backup Assure | Backs up Firewall Management Center. Validates every backup so policy can be restored. | Networking, Data Centre, Collaboration
Splunk | Centralises firewall, VPN and email logs. Alerts on attack patterns. | Networking, Data Centre, Collaboration
[/TABLE]
Security Add-ons
Deploy these wherever the customer runs Cisco firewalls or gateways.
Move remote access to Secure Access and take the VPN off the internet-facing firewall.

=== Slide 21 ===
Security AppliancesChecklist

=== Slide 22 ===
Secure Every Firewall
Sources: Cisco Secure Firewall Threat Defense Hardening Guide 7.6; Cisco Firewall Best Practices; NSA Cisco Firepower Hardening Guide
PATCH AND LIFECYCLE
Upgrade to a fixed release for every open advisory
Check each image signature and compromise indicators
Replace ASA 5500-X models past end of support
Subscribe every model to Cisco PSIRT alerts
Back up FMC with Backup Assure and test a restore
LOCK DOWN MANAGEMENT
Use a dedicated management interface and network
Block ASDM, SSH and HTTPS on outside interfaces
Disable Telnet and HTTP; set TLS 1.2 as the minimum
Authenticate admins with ISE TACACS+ and Duo MFA
Keep one break-glass local account in a vault
HARDEN THE CONFIGURATION
Protect the firewall itself with a control-plane ACL
Remove any-any and unused rules; block by default
Filter outbound traffic as well as inbound
Use SNMPv3 only; turn off unused services
Encrypt stored passwords and the failover link
MONITOR AND DETECT
Turn on IPS, malware and Talos feeds on FTD
Enable threat detection for VPN password spraying
Sync time with NTP and send syslog to Splunk
Alert on admin logins, config changes and reboots
Review rules and admin accounts every quarter

=== Slide 23 ===
Secure Every Remote Access VPN
Sources: Cisco guidance on password spray attacks against Remote Access VPN; Cisco Secure Firewall Threat Defense Hardening Guide 7.6
PATCH AND EXPOSURE
Upgrade to a fixed release for every VPN advisory
Disable clientless WebVPN if it is not in use
Block known bad sources with a control-plane ACL
Hide the connection profile list from the login page
Replace ASA models that lack VPN threat detection
AUTHENTICATE USERS
Require Duo MFA on every VPN connection
Use certificate authentication for managed devices
Sinkhole the DefaultRAGroup and DefaultWEBVPNGroup
Remove VPN access from users who no longer need it
Limit each user to one session at a time
CONTROL ACCESS
Check device posture with ISE before granting access
Give each group access only to the apps it needs
Disable posture checks on the default profiles
Set idle and maximum session timeouts
Set TLS 1.2 as the minimum; remove weak ciphers
MONITOR AND DETECT
Enable VPN threat detection to shun repeat failures
Alert on bursts of failed logins (syslog 113015)
Send VPN syslog and session records to Splunk
Investigate any unexpected reload of the headend
Review VPN users and profiles every quarter

=== Slide 24 ===
Secure Every Email Gateway
Sources: Cisco advisory cisco-sa-esa-code-inj-8zUTerfW (December 2026); Cisco hardening recommendations for Secure Email Gateway
PATCH AND LIFECYCLE
Update the Anti-Spam engine to 3.13.3-118 or later
Upgrade AsyncOS to a fixed release on every gateway
Check each gateway for Cisco's compromise indicators
Patch Secure Email and Web Manager as well
Back up the configuration off the appliance
LOCK DOWN MANAGEMENT
Separate the mail and management interfaces
Keep the admin portal and quarantine off the internet
Disable HTTP, FTP and Telnet on every interface
Sign in admins with SAML SSO and Duo MFA
Replace the default admin with named accounts
HARDEN MAIL POLICY
Allow only trusted hosts through the firewall
Verify SPF, DKIM and DMARC on inbound mail
Restrict relaying to your own domains and hosts
Enable file analysis and outbreak filters
Throttle unknown senders in the Host Access Table
MONITOR AND DETECT
Send mail and audit logs to Splunk
Alert on admin logins and configuration changes
Alert on quarantine releases and new content filters
Keep logs long enough to investigate an incident
Review admin accounts and mail policy every quarter

=== Slide 25 ===
Secure Every Web Appliance
Sources: Cisco Secure Web Appliance Best Practices; User Guide for AsyncOS 16.0 for Cisco Secure Web Appliance
PATCH AND LIFECYCLE
Upgrade AsyncOS to a supported, fixed release
Keep URL, reputation and malware engines updating
Replace S-Series hardware past end of support
Subscribe every appliance to Cisco PSIRT alerts
Back up the configuration off the appliance
LOCK DOWN MANAGEMENT
Manage only through the M1 management interface
Keep the admin portal off proxy interfaces
Disable HTTP, FTP and Telnet for management
Authenticate admins centrally and add Duo MFA
Replace the default admin with named accounts
HARDEN THE PROXY
Require user authentication; never run an open proxy
Use Kerberos, not NTLM or basic authentication
Decrypt HTTPS; pass through only trusted sites
Generate the decryption key on the appliance
Drop connections with invalid server certificates
MONITOR AND DETECT
Send access logs to Splunk in W3C format
Track the share of HTTPS traffic decrypted
Alert on malware blocks and policy bypass attempts
Alert on admin logins and configuration changes
Review policies and bypass lists every quarter

=== Slide 26 ===
CollaborationProtection

=== Slide 27 ===
[TABLE]
ENVIRONMENT | CONTROLS TO CHECK
Call Manager (On-Prem) | Bar overseas and premium calls. Use mixed mode for encrypted calls. Put admins on SSO with MFA. Lock voicemail PINs and transfers. Back up with Backup Assure.
Webex Calling (Cloud) | Put Control Hub admins on SSO with MFA; keep full admins to a few. Block overseas and premium calls in outgoing permissions. Set voicemail PIN rules.
Webex Dedicated Instance | Bar overseas and premium calls in the dial plan. Put admins on SSO with MFA. Lock voicemail PINs. Harden PSTN gateways.
Webex Contact Centre | Allow transfers to approved numbers only. Put agents and admins on SSO with MFA. Pause recording for card payments. Narrow admin roles.
Cisco Video Devices | Set an admin passphrase; never leave it blank. Disable web and SSH access if unused. Enable 802.1X. Keep firmware current.
Calling Edge (Gateways) | Block unknown callers with call policy. Enable intrusion protection. Open only required firewall ports. Trust carrier addresses only on CUBE.
[/TABLE]
Secure Collaboration
Check Expressway and CUBE first. They face the internet.
Cisco patches the Webex cloud. On-prem servers and devices are the customer's job, or ours.

=== Slide 28 ===
[TABLE]
SECURITY ADD-ON | HOW IT HELPS | ALSO PROTECTS
Duo | Enforces SSO and MFA for Webex users and for Unified CM and Control Hub admins | Networking, Data Centre, Security
ISE | Profiles phones and video devices and keeps them on their own network segment | Networking, Data Centre, Security
Control Hub Pro Pack | Adds collaboration restrictions, Hybrid Data Security and bring your own key for Webex | Collaboration only
Extended Security Pack | Scans files shared in Webex for malware | Collaboration only
Backup Assure | Backs up Call Manager, Unity Connection and UCCX. Validates every backup. | Networking, Data Centre, Security
Splunk | Analyses call records and admin logs. Alerts on unusual overseas calling. | Networking, Data Centre, Security
[/TABLE]
Secure Collaboration Add-ons
Deploy these for every Collaboration customer, on-prem or in Webex.
Splunk flags toll fraud as it happens, not when the phone bill arrives.

=== Slide 29 ===
Collaboration Service Checklist

=== Slide 30 ===
Secure Every Call Manager Cluster
Sources: Security Guide for Cisco Unified Communications Manager, Release 15; Cisco Collaboration Preferred Architecture
PATCH AND ENCRYPT
Upgrade CUCM, Unity and IM&P to a supported SU
Replace releases past end of software maintenance
Check every node against Cisco security advisories
Run mixed mode to encrypt signalling and media
Back up DRS to Backup Assure and test a restore
LOCK DOWN ADMIN ACCESS
Sign in admins with SSO and Duo MFA
Give each admin a named account and a narrow role
Restrict OS administration and CLI to named admins
Set credential policies with lockout on failure
Reach admin pages from management networks only
STOP TOLL FRAUD
Bar international and premium calls by default
Restrict each device with calling search spaces
Block off-net to off-net transfers and conferences
Turn off auto-registration of new phones
Set restriction tables and PIN rules in Unity
MONITOR AND DETECT
Send CDRs, audit logs and syslog to Splunk
Alert on overseas calls outside business hours
Alert on admin logins and dial plan changes
Watch for unknown or unregistered devices
Review admins and the dial plan every quarter

=== Slide 31 ===
Secure Every Webex Calling Organisation
Sources: Webex Help Center, Configure call permissions in Control Hub; Set up your organisation in Control Hub
SECURE SIGN-IN
Sign users in through SSO with Duo MFA
Sync users with SCIM so leavers lose access fast
Verify and claim every company domain
Set idle timeouts for Control Hub and web clients
Upload a new SAML certificate after CVE-2026-20184
CONTROL ADMIN ACCESS
Keep full administrators to two or three people
Use narrow roles such as User and device admin
Use location admins for site-level changes
Remove admin roles when people change jobs
Grant API integrations the fewest scopes possible
STOP TOLL FRAUD
Block international and premium calls by default
Allow overseas calls only for users who need them
Use authorisation codes for one-off overseas calls
Block forwarding and transfer to overseas numbers
Set voicemail PIN rules with lockout
MONITOR AND DETECT
Export admin and sign-in audit logs to Splunk
Alert on overseas call spikes and after-hours calls
Review call records for unusual destinations
Alert on new admins and calling permission changes
Review users, devices and permissions each quarter

=== Slide 32 ===
Secure Every Webex Dedicated Instance
Sources: Security Guide for Cisco Unified Communications Manager, Release 15; Webex Help Center
OWNERSHIP AND CONNECTIVITY
Agree which controls Cisco, partner and customer own
Approve Cisco upgrade windows without delay
Limit which on-prem networks can reach DI
Use TLS and SRTP on trunks to on-prem gateways
Secure any on-prem servers still linked to DI
LOCK DOWN ADMIN ACCESS
Sign in admins with SSO and Duo MFA
Give each admin a named account and a narrow role
Keep Control Hub full administrators to a few
Remove admin access the day people leave
Reach admin pages from management networks only
STOP TOLL FRAUD
Bar international and premium calls by default
Restrict each device with calling search spaces
Block off-net to off-net transfers and conferences
Turn off auto-registration of new phones
Set restriction tables and PIN rules in Unity
MONITOR AND DETECT
Send CDRs and admin audit logs to Splunk
Alert on overseas calls outside business hours
Alert on admin logins and dial plan changes
Act on Cisco maintenance and incident notices
Review admins and the dial plan every quarter

=== Slide 33 ===
Secure Every Webex Contact Centre
Sources: Webex Help Center, Set up security for Webex Contact Center; Webex Contact Center Setup and Administration Guide
SECURE SIGN-IN
Sign in agents and supervisors through SSO with MFA
Sync users with SCIM so leavers lose access fast
Keep full administrators to two or three people
Limit supervisors to the teams they manage
Set idle timeouts on the agent desktop
PROTECT CALL FLOWS
Transfer only to approved numbers in each flow
Restrict outdial to approved numbers and countries
Check caller input before any transfer or lookup
Let only named admins publish flows
Remove test entry points and unused numbers
PROTECT CUSTOMER DATA
Turn on pause and auto-resume for call recordings
Mask card and account numbers on digital channels
Restrict who can play and download recordings
Set retention periods for recordings and transcripts
Scope CRM and API integrations to least privilege
MONITOR AND DETECT
Export admin and sign-in audit logs to Splunk
Alert on flow, entry point and number changes
Watch for outdial spikes to new countries
Alert on bulk recording downloads
Review users, roles and flows every quarter

=== Slide 34 ===
Secure Every Cisco Video Device
Sources: RoomOS 11 API Reference Guide; Webex Help Center, Certificates on Board, Desk and Room Series devices
PATCH AND LIFECYCLE
Register to Control Hub for automatic updates
Update on-prem registered devices every quarter
Replace devices past end of software support
Remove unknown macros, extensions and integrations
Factory reset devices before reuse or disposal
LOCK DOWN ACCESS
Set an admin passphrase; never leave it blank
Lock the Settings menu behind the admin passphrase
Remove unused local user accounts
Turn off HTTP and allow HTTPS only when needed
Turn off SSH and SNMP unless they are in use
PROTECT THE ROOM
Turn off auto-answer so no one can listen in
Accept SIP calls only from the registrar
Authenticate to the network with 802.1X
Place devices on their own VLAN via ISE profiling
Turn off the PC port on desk devices if unused
MONITOR AND DETECT
Send device audit logs to Splunk
Alert on admin logins and configuration changes
Alert when devices go offline or reset
Check device health in Control Hub each week
Review device inventory and owners every quarter

=== Slide 35 ===
Secure Every Calling Edge
Sources: Cisco Guide to Harden Cisco Unified Border Element; Cisco Expressway Administrator Guide
PATCH AND LIFECYCLE
Upgrade Expressway to a supported, fixed release
Upgrade IOS XE on CUBE and Local Gateway routers
Check every edge node against Cisco advisories
Renew CA-signed certificates before they expire
Back up configs off the box and test a restore
LOCK DOWN THE EDGE
Open only the firewall ports Expressway needs
Turn on Expressway automated intrusion protection
Replace the default admin with named accounts
Reach admin pages from management networks only
Set TLS 1.2 minimum and disable unused protocols
STOP TOLL FRAUD
Block unknown callers from the PSTN with call policy
Keep the CUBE trusted list to carrier and CUCM IPs
Route known number ranges, not catch-all peers
Silently discard SIP from untrusted addresses
Encrypt SIP trunks with TLS and SRTP
MONITOR AND DETECT
Send Expressway and CUBE logs to Splunk
Alert on blocked addresses and failed logins
Alert on call spikes to overseas numbers
Alert on configuration and admin changes
Review call policy and dial peers every quarter
