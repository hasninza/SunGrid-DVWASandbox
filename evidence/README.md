# Evidence checklist

## Evidence committed
- `snapshot.png` — snapshot screenshot.
- `VirtualBox DVWA Host-Only Lab Setup.png` — setup screenshot included in the evidence folder.
- `dvwa-browser.png` — browser screenshot of the DVWA login page. Browser access was manually confirmed using the guest IP.

## Automated verification
- `../host/verify.py` performs host-side checks for VM running state, network adapter configuration, and the DVWA login endpoint.
- The recorded result in `verification-output.txt` reports VM running — PASS, isolated network adapter — PASS, DVWA endpoint — PASS, and ALL CHECKS PASSED.
- The text file is a written result summary, not a complete raw terminal transcript. Keep or add the unedited terminal output from the actual host-side run if the reviewer requires full command output.

## Evidence integrity
Keep original evidence files unaltered. Do not fabricate, edit, or combine screenshots or command output to imply checks that were not performed. A successful browser response alone does not prove network isolation.

**Recorded status:** Browser access was manually confirmed. The automated verification summary records all three checks as passed. Full raw terminal output is not included in this evidence folder.
