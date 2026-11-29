# Evidence checklist

## Evidence committed
- `snapshot.png` — snapshot screenshot.
- `VirtualBox DVWA Host-Only Lab Setup.png` — previously supplied setup screenshot. Its VirtualBox label does not prove the current VMware configuration.
- `dvwa-browser.png` — browser screenshot of the DVWA login page. Browser access was manually confirmed using the Kali guest IP.

## Automated verification
- `../host/verify.py` is a VMware Workstation verifier. It uses `vmrun` to check whether the specified VMX is running, reads the VMX network adapter settings, and checks the DVWA login endpoint.
- The recorded result in `verification-output.txt` reports VM running — PASS, Host-Only adapter — PASS, DVWA endpoint — PASS, and ALL CHECKS PASSED.
- The text file is a written result summary, not a complete raw terminal transcript. Keep or add the unedited terminal output from the actual Windows-host run if the reviewer requires full command output.

## Platform and task alignment
The current verifier and reported setup are for VMware Workstation. If the task specifically requires VirtualBox, confirm with the supervisor whether VMware is acceptable or recreate the lab in VirtualBox. Do not present VMware evidence as VirtualBox evidence.

## Evidence integrity
Keep original evidence files unaltered. Do not fabricate, edit, or combine screenshots or command output to imply checks that were not performed. A successful browser response alone does not prove Host-Only isolation.

**Recorded status:** Browser access was manually confirmed. The automated VMware verification summary records all three checks as passed. Full raw terminal output is not included in this evidence folder.
