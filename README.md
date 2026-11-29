# SunGrid-DVWA-Sandbox

VMware-based DVWA lab for SunGrid Solar Task 1: Vulnerability Assessment and Hardening of the SunGrid Solar Internal Portal. DVWA is intentionally vulnerable; use it only in an isolated, authorized lab.

## Layout
- `host/verify.py`: Windows-host verifier currently written for VirtualBox (`VBoxManage`); it is not compatible with VMware as-is.
- `host/Verify.cmd`: wrapper for the current host verifier.
- `guest/install-dvwa.sh`: installs the DVWA stack in the Ubuntu guest and configures UFW.
- `guest/verify-guest.sh`: read-only local service/endpoint checks.
- `config/settings.json`: project VM/snapshot settings.
- `review/scope-and-safety.md`: authorization and safety boundaries.
- `evidence/`: screenshots and verification records.

## Current validation status
- DVWA login page: manually confirmed by the user to open in a Windows browser using the Kali guest IP.
- Browser evidence: `evidence/dvwa-browser.png` is committed.
- Automated host verification: pending; the existing verifier uses VirtualBox commands and must be adapted for VMware or replaced with a VMware-compatible check.
- Host-Only isolation: not yet confirmed. A successful browser connection alone does not prove the VM is isolated.

## Verification
Run guest-side checks inside the Ubuntu guest:
```bash
sudo bash guest/verify-guest.sh
```
This checks Apache/MariaDB active state, DVWA configuration, the local login endpoint, and UFW status. It does not prove Host-Only isolation.

Do not run `host/verify.py` expecting it to manage a VMware VM; it currently calls `VBoxManage`. Record the complete, unedited output from a VMware-compatible host verification in `evidence/verification-output.txt` when that check is implemented and run.

## Safety
Use an isolated network configuration approved for the task. Bridged networking exposes the lab to the physical network and must not be used. If NAT is used, do not describe it as Host-Only isolation. Do not test external, corporate, physical LAN, host, or other VM targets. Do not commit secrets.
