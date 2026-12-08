# IT Helpdesk & Mac Sysadmin Support Macros

13 clear employee-facing IT replies for Jira Service Management, ServiceNow, Zendesk, Slack, and email. Keep MDM, VPN, SSO, and macOS update steps uniform across your IT desk.

- **Audience:** Internal IT teams, Mac sysadmins (Jamf / Kandji / Mosyle), and MSP technicians
- **Live browser preview & 1-click import:** [Import into Slashtype](https://slashtype.co/app/import?pack=it-helpdesk-mac-admin) | [Preview on slashtype.co](https://slashtype.co/snippet-packs/it-helpdesk-mac-admin)
- **Files in this folder:** [`raycast.json`](./raycast.json), [`espanso.yml`](./espanso.yml), [`textexpander.csv`](./textexpander.csv)

## Shortcuts

### `/mdmenroll` - MDM profile enrollment steps
```text
Hi [first name],

Please complete your Mac device enrollment under System Settings > General > Device Management:
1. Double-click the [Company] MDM profile and click Enroll
2. Enter your Mac login password when prompted
3. Reply here once Self Service appears in your Applications folder

Thanks,
[Your name] (IT)
```

### `/ssoreset` - SSO / Okta password & MFA reset
```text
Hi [first name],

I have triggered a one-time SSO/MFA reset after verifying your identity on our call. Open the reset link within 15 minutes, enroll Okta Verify / Authenticator on your phone, and test signing in at [SSO URL].

Best,
[Your name] (IT)
```

### `/vpnfix` - VPN connection troubleshooting
```text
Hi [first name],

If VPN is stuck connecting on your Mac:
1. Quit [Tailscale / Cloudflare WARP / GlobalProtect] from the top menu bar
2. Toggle Wi-Fi off for 5 seconds and back on
3. Reopen the VPN app and click Sign In via SSO

If it still fails, send a screenshot of the status window.

Thanks,
[Your name]
```

### `/macupdate` - Required macOS security update notice
```text
Hi [first name],

Your Mac needs the latest macOS security update ([version]) before [deadline date]. Save your open work, open System Settings > General > Software Update, and click Update Now (takes ~15 minutes).

Thanks,
[Your name] (IT)
```

### `/newmac` - New-hire Mac welcome & day-one checklist
```text
Welcome aboard, [first name]!

Your MacBook is shipped (tracking: [tracking URL]). On Day 1:
1. Sign in to Wi-Fi during Setup Assistant so MDM configures your apps automatically
2. Open 1Password / SSO from your email invite
3. Join #[it-help] in Slack if anything asks for admin approval

Best,
[Your name]
```

### `/accessgrant` - Software access request approved
```text
Hi [first name],

Your access to [tool / role] has been approved by [approver] and provisioned via SSO. Sign out and back in to your Okta/SSO dashboard and you will see the tile live.

Best,
[Your name]
```

### `/phishcheck` - Phishing report verdict
```text
Hi [first name],

Thanks for reporting that message before clicking. Confirmed: it is an external phishing attempt. We have blocked the sender domain across Workspace/Exchange and purged matching copies. You can safely delete it.

Thanks,
[Your name] (Security / IT)
```

### `/diskfull` - Free up Mac disk space fast
```text
Hi [first name],

Your Mac startup disk is above 90%. To reclaim space safely:
1. Empty Trash and clear old `.dmg` / `.zip` installers from Downloads
2. Open System Settings > General > Storage to review Large Files
3. If you run Xcode or Docker, reply here and I will share the safe cache prune command.

Best,
[Your name]
```

### `/offboard` - Hardware return shipping label (offboarding)
```text
Hi [first name],

Attached is a prepaid [FedEx / UPS] return label for your company MacBook and charger. Please drop the boxed laptop at any staffed location by [date] and keep the drop-off receipt.

Wishing you all the best,
[Your name]
```

### `/printerfix` - Office printer IP setup on Mac
```text
Hi [first name],

To add the office printer on macOS:
1. Connect to the `[Office-Corp]` Wi-Fi network
2. Open System Settings > Printers & Scanners > Add Printer > IP tab
3. Enter address `[printer IP]` with AirPrint / IPP protocol and click Add.

Best,
[Your name]
```

### `/2fareset` - 2FA hardware key / passkey enrollment
```text
Hi [first name],

I have cleared your lost authenticator device after live video verification. Please register your replacement passkey or YubiKey under Security > Multi-Factor Authentication right now before closing your browser.

Best,
[Your name]
```

### `/brewfix` - Fix Xcode Command Line Tools / Homebrew after macOS upgrade
```text
After a major macOS upgrade, run `xcode-select --install` in Terminal (or `sudo rm -rf /Library/Developer/CommandLineTools && xcode-select --install` if Git/Homebrew reports a missing SDK), then `brew doctor`.
```

### `/ticketclose` - Close resolved IT ticket
```text
Hi [first name],

Marking ticket #[ticket ID] resolved since everything looks healthy on your Mac. Reply directly to this thread anytime if it pops back up and the ticket will reopen automatically.

Best,
[Your name] (IT)
```

---
Licensed under [CC BY 4.0](../../LICENSE) by [Slashtype](https://slashtype.co). Sync across 5 Macs for [$39 once](https://slashtype.co/pricing) or 25 team Macs for [$240/yr flat](https://slashtype.co/teams).
