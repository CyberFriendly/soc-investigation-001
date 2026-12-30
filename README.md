# Who else gets your invoices?
**Luke James Dolan · Cyber Friendly · Investigation 001**

[Read the four-page case study](Investigation-001.pdf)

I used to worry about whether I could pay a supplier. This exercise asks how I’d know I was paying the right one.

## Decision
High priority, moderate confidence of account compromise. The strongest evidence is the sequence in session B. A successful sign-in at 09:14 UTC was followed by a forwarding rule three minutes later and a 1.8 GB download four minutes after that. The London session has a different ID. A VPN could explain the location change. A legitimate migration might explain both actions.

| Evidence | What I’d check |
|---|---|
| Three failures from the same IP and account before success | Device history, MFA details and approved VPN exits. Call the user independently. |
| Forwarding to copy@example.net | Confirm approval, rule conditions and message traces. Creation alone cannot prove delivery. |
| 1,800,000,000 bytes downloaded | Inspect file names, sensitivity and destination device. Volume alone cannot establish theft. |

## Response
Preserve logs and rule details while coordinating containment. Restrict the suspected account and revoke sessions promptly. Disable unauthorised rules, reset credentials and review MFA methods and app permissions. Check other accounts for the same destination. Ask finance to verify changed payment details using known phone numbers. Restore access after verifying ownership and monitor for recurrence.

## Reproduce the case
Run from this folder with Python 3.9+ and no external packages.

```sh
python3 investigate.py
python3 -m unittest -v
```

Compare the output with [findings.json](findings.json). Change the rule session in [events.csv](events.csv) to C and rerun the script. The alert disappears because the session link is missing. That gap would still merit review.

The script flags a forwarding rule within ten minutes of a successful login for the same user and session. It counts failures from that user and IP in the preceding ten minutes and sums subsequent same-session downloads within the original window. The window is illustrative. Separate sessions or delayed actions can escape it. Each matching rule yields a separate finding, so do not sum overlapping results.

All seven events are synthetic. IPs are documentation addresses, city labels are fictional and sessions are normalised across sources. No live systems are queried. The supplier email is hypothetical.

[Microsoft incident response guidance](https://learn.microsoft.com/en-us/defender-office-365/responding-to-a-compromised-email-account)
