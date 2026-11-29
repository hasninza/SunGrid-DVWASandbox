# Evidence checklist

## Evidence already committed
- `snapshot.png` — VirtualBox snapshot evidence.
- `VirtualBox DVWA Host-Only Lab Setup.png` — setup screenshot (review it to confirm the Host-Only adapter settings are clearly visible).

These screenshots may show different VirtualBox tabs/windows. Keep the original screenshots; do not combine, fabricate, or alter evidence to imply checks that were not performed.

## Still required for Criterion 3
- `verification-output.txt` — complete, real output from the Windows host verifier for the running VM and its actual Host-Only IP.
- `dvwa-browser.png` — screenshot of the DVWA login page opened in the Windows browser using that same Host-Only IP.

## Important: run host verification on Windows
The `host/verify.py` script belongs to this project repository. It is not part of the DVWA web application directory (for example, `/var/www/html/DVWA`). Do not run it from inside the DVWA installation folder or from the Kali/Ubuntu guest unless that machine is actually the VirtualBox host managing `SunGrid-DVWA-VM`.

On the Windows machine where VirtualBox manages the original VM:
1. Open the cloned `SunGrid-DVWASandbox` repository folder in File Explorer.
2. Open PowerShell in that repository root (the folder containing `host` and `evidence`).
3. Confirm the VM is registered with `VBoxManage list vms` and is running.
4. Run the verifier with the VM's actual Host-Only IP:
   `python host\verify.py --vm SunGrid-DVWA-VM --ip <GUEST-IP>`
5. Save the complete, unedited terminal output as `evidence/verification-output.txt`.

## Capture steps
1. Boot `SunGrid-DVWA-VM` in VirtualBox and confirm it is running with its final Host-Only adapter configuration.
2. On Windows, open a terminal at the repository root and run, using the actual guest Host-Only IP:
   `python host\verify.py --vm SunGrid-DVWA-VM --ip <GUEST-IP>`
3. Save the complete real terminal output, including any failures, as `evidence/verification-output.txt`. Do not edit the output to make checks pass.
4. Open `http://<GUEST-IP>/DVWA/login.php` in the Windows browser. Capture the loaded login page as `evidence/dvwa-browser.png`.
5. Confirm the terminal output and browser screenshot show the same VM/IP and that the screenshots accurately represent the real setup.
6. Commit and push the new evidence files before submitting.

**Status:** The two required evidence files above are not present yet. They can only be created from the live VM and host/browser session; repository documentation or a snapshot alone cannot substitute for them.
