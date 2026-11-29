# SunGrid-DVWA-Sandbox

Isolated DVWA lab for SunGrid Solar Task 1: Vulnerability Assessment and Hardening of the SunGrid Solar Internal Portal. DVWA is intentionally vulnerable; use it only in an isolated, authorized lab.

## Layout
- `host/verify.py`: read-only host-side verifier; checks VM running state, network adapter configuration, and the DVWA HTTP endpoint.
- `host/Verify.cmd`: command wrapper for the host verifier.
- `guest/install-dvwa.sh`: installs the DVWA stack in the guest and configures UFW.
- `guest/verify-guest.sh`: read-only local service/endpoint checks.
- `config/settings.json`: project VM/snapshot settings.
- `review/scope-and-safety.md`: authorization and safety boundaries.
- `evidence/`: screenshots and verification records.

## Validation status
- DVWA login page: manually confirmed to open in the Windows browser using the guest IP.
- Browser screenshot: `evidence/dvwa-browser.png`.
- Automated verification: the recorded result summary reports VM running — **PASS**, isolated network adapter — **PASS**, DVWA endpoint — **PASS**, and overall **ALL CHECKS PASSED**.
- The file `evidence/verification-output.txt` contains the result summary, not a complete raw terminal transcript. Retain the unedited terminal output if full execution evidence is required.
- See `evidence/README.md` for the evidence checklist and limitations.

## Verification

### Host checks (Windows)
From the repository root, run the host verifier with the actual VM configuration file and guest IP:

```powershell
python host\verify.py --vmx "C:\path\to\your\VM\SunGrid-DVWA-VM.vmx" --ip 192.168.56.10
```

Replace the example path and IP with the actual values for your lab. The script checks whether the VM is running, reads enabled network adapter settings, checks the isolated network mode, and requests `/DVWA/login.php`. It is read-only and does not change VM settings.

### Guest checks
```bash
sudo bash guest/verify-guest.sh
```
This checks Apache/MariaDB active state, DVWA configuration, the local login endpoint, and UFW status. It does not independently prove network isolation.

## Safety
Use an isolated network configuration approved for the task. Do not expose the intentionally vulnerable lab to untrusted networks. Do not test external, corporate, physical LAN, host, or other VM targets. Do not commit secrets.
