# Retiring Outdated Customer Replies Across Teams (Including Offline Laptops)

When a promotion expires, a refund window changes, or a compliance disclosure is updated, deleting a canned reply in one helpdesk tab does not guarantee old wording is out of circulation.

Four real failure modes hit support-ops and CX teams every week:

1. **A teammate laptop was offline during the edit.** While Wi-Fi is off, any desktop or browser expander has to rely on its local cache. If your tool hides which devices are behind, an agent coming back from a flight or weekend keeps pasting expired terms.
2. **Dormant local copies resurrect after reconnect.** Older local snippet caches (e.g. a teammate who saved `/promo` before joining the shared library) often re-upload or fall back to stale text the moment the shared entry disappears.
3. **Personal edits quietly shadow shared updates.** An agent who tweaked `/refund` for VIP accounts keeps typing the old 30-day policy after you change the team template to 14 days — unless the tool surfaces an explicit `Team updated` or `Team retired` alert.
4. **Helpdesks, email clients, and desktop apps drift apart.** Retiring a macro in Intercom or Zendesk leaves the old wording alive in Gmail, Outlook, Slack, and Mac/Windows text expanders.

## Two-Device Verification Checklist (2 Minutes)

Run this exact check on any team text expander before rolling it out to support agents:

- [ ] **Device 1 (Owner)** shares `/promo` and `/refund` with **Device 2 (Teammate)**.
- [ ] **Put Device 2 offline (Wi-Fi off).** Confirm `/promo` still expands from local cache so work does not break when a connection drops.
- [ ] **Withdraw `/promo` on Device 1** with a retirement note and optional replacement shortcut (e.g. `/promo-q1`). Confirm the team admin screen flags Device 2 as **Behind** against the new library version.
- [ ] **Reconnect Device 2 after time offline.** Confirm:
  - `/promo` stops expanding immediately (stays plain text).
  - Any dormant pre-connect local copy of `/promo` is suppressed rather than resurrected.
  - Any deliberate personal edit on `/refund` is preserved (never silently deleted) with a visible `Team updated` / `Team retired` alert and a 1-click option to keep it as `/refund-mine` or `/refund-archived`.
  - Device 2 flips from **Behind** to **Up to date** on the team admin page.

## Interactive Two-Device Withdrawal Proof

Test all four states right in your browser (side by side or across two real browser tabs via BroadcastChannel), or run the same check free on 2 real devices (up to 3 people free, no card required):

- **Interactive Two-Device Proof Lab:** https://slashtype.co/retire-outdated-team-replies?utm_source=github&utm_medium=team-snippet-packs
- **20-Reply Customer Support Pack:** https://slashtype.co/support-reply-snippets?utm_source=github&utm_medium=team-snippet-packs
- **Team Plans ($99/yr flat Team Starter · $240/yr flat up to 25 computers):** https://slashtype.co/teams?utm_source=github&utm_medium=team-snippet-packs
