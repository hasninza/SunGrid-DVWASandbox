# SunGrid-DVWA-Sandbox

VMware-based DVWA lab for SunGrid Solar Task 1: Vulnerability Assessment and Hardening of the SunGrid Solar Internal Portal. DVWA is intentionally vulnerable; use it only in an isolated, authorized lab.

## Layout
- `host/verify.py`: read-only Windows-host verifier for VMware Workstation; checks VM running state, VMX network adapter mode, and the DVWA HTTP endpoint.
- `host/Verify.cmd`: Windows command wrapper for the host verifier.
- `guest/install-dvwa.sh`: installs the DVWA stack in the Ubuntu guest and configures UFW.
- `guest/verify-guest.sh`: read-only local service/endpoint checks.
- `config/settings.json`: project VM/snapshot settings.
- `review/scope-and-safety.md`: authorization and safety boundaries.
- `evidence/`: screenshots and verification records.

## Validation status
- DVWA login page: manually confirmed to open in the Windows browser using the Kali guest IP.
- Browser screenshot: `evidence/dvwa-browser.png`.
- Automated VMware verification: the recorded result summary reports VM running — **PASS**, Host-Only adapter — **PASS**, DVWA endpoint — **PASS**, and overall **ALL CHECKS PASSED**.
- The file `evidence/verification-output.txt` contains the result summary, not a complete raw terminal transcript. Retain the unedited Windows-host terminal output if full execution evidence is required.
- See `evidence/README.md` for evidence status and platform notes.

## Platform note
This repository's current verifier is for VMware Workstation, not VirtualBox. If the task requires VirtualBox specifically, confirm with the supervisor whether VMware is acceptable or recreate the lab in VirtualBox. VMware evidence must not be presented as VirtualBox evidence.

## Verification

### VMware host checks (Windows)
From the repository root, run:

```powershell
python host\verify.py --vmx "C:\path\to\your\VM\SunGrid-DVWA-VM.vmx" --ip 192.168.56.10
```

Replace the example VMX path and IP with the actual values for your lab. The script checks that the VM is running, reads enabled VMware ethernet adapter settings from the VMX file, checks for `connectionType=hostonly`, and requests `/DVWA/login.php`. It is read-only and does not change VM settings.

### Guest checks (inside the Ubuntu guest)
```bash
sudo bash guest/verify-guest.sh
```
This checks Apache/MariaDB active state, DVWA configuration, the local login endpoint, and UFW status. It does not prove Host-Only isolation.

## Safety
Use an isolated network configuration approved for the task. Bridged networking exposes the lab to the physical network and must not be used. If NAT is used, do not describe it as Host-Only isolation. Do not test external, corporate, physical LAN, host, or other VM targets. Do not commit secrets.
