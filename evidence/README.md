# Evidence checklist

## Evidence committed
- `snapshot.png` — snapshot screenshot.
- `VirtualBox DVWA Host-Only Lab Setup.png` — previously supplied setup screenshot; its VirtualBox label does not establish the current VMware configuration.
- `dvwa-browser.png` — browser screenshot file committed. The user has confirmed that the DVWA login page opens in the Windows browser using the Kali guest IP.

Keep original evidence files unaltered. Do not combine, fabricate, or edit evidence to imply checks that were not performed.

## Still required for complete verification
- `verification-output.txt` — currently a status record, not successful automated test output. Replace it only with complete, genuine output from a VMware-compatible host verification after running that check.
- Evidence that the final VM network configuration meets the required isolation mode. A working browser connection by itself does not prove Host-Only isolation.

## VMware note
The current `host/verify.py` script uses `VBoxManage` and checks VirtualBox VM settings. It is not a VMware verifier. Do not run it as proof of VMware VM state or network mode. A VMware-compatible check must inspect the actual VMware VM and its network configuration.

## Browser check
The user has manually confirmed that the DVWA login page opens in the Windows browser using the Kali guest IP. The committed browser screenshot is listed above. Ensure the screenshot visibly shows the login page and the address/IP used.

**Status:** Browser access is manually confirmed. Automated host verification and proof of the required network isolation mode remain pending.
