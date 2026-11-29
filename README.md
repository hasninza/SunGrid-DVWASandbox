# SunGrid DVWA Sandbox

**Task:** Task 1 — Vulnerability Assessment and Hardening of the SunGrid Solar Internal Portal  
**Purpose:** Build an isolated DVWA lab for authorized vulnerability assessment and hardening practice.

DVWA (Damn Vulnerable Web Application) is intentionally vulnerable. Use this environment only within the authorized, isolated lab described below.

## 1. Lab environment

The required target environment is an **Ubuntu Server 24.04 guest running in Oracle VirtualBox**, connected to the Windows host through a **Host-Only network**.

Configured VM values in `config/settings.json`:
- VM name: `SunGrid-DVWA-VM`
- Memory: 2048 MB
- CPUs: 2
- Disk: 25,600 MB
- Snapshot name: `SunGrid-DVWA-Clean-Baseline`
- Required service ports: TCP 22 (SSH) and TCP 80 (HTTP)
- DVWA path: `/DVWA/`

The Windows Host-Only interface was observed with IPv4 address `192.168.56.1/24`. The VirtualBox VM adapter has been confirmed by the user as configured for **Host-Only**. The guest's actual Host-Only IP and successful browser reachability must be demonstrated by the corresponding evidence; the host address alone does not establish either.

## 2. Repository structure

| Path | Purpose |
|---|---|
| `Build.cmd` | Windows command wrapper for the project build workflow |
| `config/settings.json` | VM, Ubuntu, Host-Only adapter, snapshot, and verification settings |
| `guest/install-dvwa.sh` | Installs Apache, MariaDB, PHP, DVWA, and configures UFW in the Ubuntu guest |
| `guest/verify-guest.sh` | Read-only checks for guest OS, Apache, MariaDB, DVWA config, local login endpoint, and UFW status |
| `host/Verify.cmd` | Windows wrapper for the host verification script |
| `host/verify.py` | Existing host-side verifier; currently written for **VMware Workstation**, not Oracle VirtualBox |
| `review/scope-and-safety.md` | Authorized scope, prohibited targets, network isolation, and data-handling rules |
| `evidence/` | Screenshots and verification records |

## 3. Installation and guest verification

Run the installation script inside the Ubuntu Server guest with administrator privileges:

```bash
sudo bash guest/install-dvwa.sh
```

The installer requests database passwords interactively; do not put passwords in GitHub or source files. It installs Apache, MariaDB, PHP modules, Git, and UFW; obtains DVWA from its upstream repository; configures the database and application; and restricts inbound HTTP/SSH to the detected or supplied Host-Only subnet.

Run the guest-side checks:

```bash
sudo bash guest/verify-guest.sh
```

This script checks whether Apache and MariaDB are active, whether the DVWA configuration exists, whether the local DVWA login endpoint responds, and whether UFW is active. **It does not prove VirtualBox Host-Only isolation or Windows-to-guest browser connectivity.**

## 4. Network and browser verification

The final network design must use VirtualBox Host-Only networking. Bridged networking is prohibited. NAT may be used temporarily for initial package downloads only and must be removed before final verification.

From the Ubuntu guest, capture the actual network interface and IPv4 address using:

```bash
ip a
```

From the Windows host, open the DVWA login page using the guest's actual Host-Only IP:

```text
http://<UBUNTU-GUEST-HOST-ONLY-IP>/DVWA/login.php
```

The Windows host interface address `192.168.56.1` is not the guest address; do not use it as the DVWA destination unless the actual network configuration proves otherwise.

**Verification-script compatibility note:** `host/verify.py` currently searches for VMware Workstation's `vmrun` utility and reads VMware `.vmx` settings. It is not a VirtualBox verifier and must not be presented as proof of the required VirtualBox configuration. A VirtualBox-specific verification procedure/output is still needed.

## 5. Evidence included in this repository

The `evidence/` folder currently contains:
- `ubantu.png` — Ubuntu guest screenshot.
- `VirtualBox DVWA Host-Only Lab Setup.png` — VirtualBox/Host-Only setup screenshot.
- `dvwa-browser.png` — DVWA browser screenshot.
- `snapshot.png` — VM snapshot screenshot.
- `verification-output.txt` — verification record placeholder/superseded notice; it is **not raw terminal output** yet.
- `README.md` — evidence notes and verification requirements.

The screenshots should visibly and genuinely demonstrate the relevant VM configuration, guest IP, DVWA login page at the guest IP, and clean-state snapshot. See [the evidence checklist](evidence/README.md).

## 6. Current verification status

- VirtualBox Host-Only adapter configuration: **confirmed by the user**.
- Windows Host-Only interface: **observed at `192.168.56.1/24`**.
- Ubuntu guest Host-Only IP: **must be confirmed from actual guest network output**.
- DVWA reachable from Windows at the guest Host-Only IP: **must be verified from the actual browser evidence**.
- Clean-state snapshot: screenshot file is present; its contents should be checked to confirm it shows the required clean baseline.
- Raw verification transcript: **not yet supplied**. The current `evidence/verification-output.txt` is a superseded notice, not genuine command output.

Do not mark the remaining checks as passed or replace the verification transcript with invented or reconstructed output. Save the complete, unedited output from the actual verification commands once those checks have been run.

## 7. Scope and safety

Authorized targets are limited to this project's Ubuntu guest, DVWA, its Apache/MariaDB/PHP/UFW configuration, and the Host-Only link between the Windows host and the VM.

Do not scan, exploit, or interfere with the Internet, corporate/production networks, physical LAN devices, other VMs, host operating systems, or any system not explicitly authorized for this task. Use only synthetic or DVWA-provided data. Never commit passwords, credentials, API keys, customer data, or production identifiers.

See [Scope and Safety](review/scope-and-safety.md) for the complete rules.
