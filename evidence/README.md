# Evidence checklist

## Evidence files
- `snapshot.png` — snapshot screenshot currently in the repository.
- `VirtualBox DVWA Host-Only Lab Setup.png` — setup screenshot currently in the repository; ensure it visibly shows the actual VirtualBox VM and Host-Only adapter configuration.
- `dvwa-browser.png` — browser screenshot currently in the repository; ensure it shows the DVWA login page and the guest Host-Only IP.

## Required VirtualBox verification
The required environment is Oracle VirtualBox with an Ubuntu Server guest and a Host-Only network adapter. The evidence must show:
1. The VirtualBox VM is running.
2. The VM network adapter is set to Host-Only.
3. DVWA is reachable from the Windows browser at the guest's Host-Only IP.
4. A clean-state snapshot has been taken.

## Terminal output
The previous contents of `verification-output.txt` were a manually written summary of an earlier run, not raw terminal output from the required VirtualBox verification. That summary is superseded and must not be used as test evidence.

Replace `verification-output.txt` with the complete, unedited terminal output from the actual VirtualBox verification run. Do not type or reconstruct output manually.

## Evidence integrity
Only mark a check as passed when the actual VirtualBox configuration or genuine command output demonstrates it. Keep screenshots and terminal output unaltered. A successful browser response alone does not prove Host-Only isolation.
