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

The Windows Host-Only interface is `192.168.56.1/24`, and the Ubuntu guest uses `192.168.56.20` on the expected `192.168.56.0/24` Host-Only subnet. The guest network configuration and Windows-to-guest DVWA browser access have been verified.

## 2. Repository structure

| Path | Purpose |
|---|---|
| `Build.cmd` | Windows launcher for the VirtualBox host verification script |
| `config/settings.json` | VM, Ubuntu, Host-Only adapter, snapshot, and verification settings |
| `guest/install-dvwa.sh` | Installs Apache, MariaDB, PHP, DVWA, and configures UFW in the Ubuntu guest |
| `guest/verify-guest.sh` | Read-only checks for guest OS, Apache, MariaDB, DVWA config, local login endpoint, and UFW status |
| `host/Verify.cmd` | Windows wrapper for the host verification script |
| `host/verify.py` | Read-only Windows host verifier for VirtualBox VM state, Host-Only adapter configuration, subnet, and DVWA HTTP endpoint |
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

Verified Ubuntu guest IPv4 address: `192.168.56.20`. The Windows Host-Only interface is `192.168.56.1/24`; both addresses are on the expected `192.168.56.0/24` subnet.

From the Ubuntu guest, capture the active network interfaces and IPv4 addresses using:

```bash
ip a
```

From the Windows host, open the DVWA login page using the guest's actual Host-Only IP:

```text
http://192.168.56.20/DVWA/login.php
```

The Windows host interface address `192.168.56.1` is not the guest address. The guest address `192.168.56.20` was confirmed, and the DVWA login page is reachable from the Windows host.

Run the VirtualBox host checks from Windows PowerShell or Command Prompt:

```powershell
Build.cmd --vm "SunGrid-DVWA-VM" --ip 192.168.56.20
```

The script uses `VBoxManage showvminfo --machinereadable` to inspect the named VM's configured adapters, checks whether the VM is listed as running, verifies that the supplied IP is within `192.168.56.0/24`, and requests `http://192.168.56.20/DVWA/login.php`. A successful endpoint request proves HTTP reachability from the Windows host, but does not by itself prove that no other network adapter (such as NAT) is enabled. Review the reported adapter list and ensure the final VM configuration contains only the authorized Host-Only connection. The script is read-only and does not change VM settings.

## 5. Evidence included in this repository

The `evidence/` folder currently contains:
- `ubantu.png` — Ubuntu guest screenshot.
- `VirtualBox DVWA Host-Only Lab Setup.png` — VirtualBox/Host-Only setup screenshot.
- `dvwa-browser.png` — DVWA browser screenshot.
- `snapshot.png` — VM snapshot screenshot.
- `README.md` — evidence notes and verification requirements.

The evidence folder contains the project screenshots and supporting records. See [the evidence files](evidence/README.md).

## 6. Completion status

**Task 1 lab setup and verification are complete.** The Ubuntu guest, DVWA installation, VirtualBox Host-Only network, guest IP (`192.168.56.20`), and Windows browser access have been checked. The clean baseline snapshot and supporting screenshots are included in the evidence folder. The repository documentation, configuration, installation and verification scripts, host verifier, and scope and safety guidance are in place.

## 7. Scope and safety

Authorized targets are limited to this project's Ubuntu guest, DVWA, its Apache/MariaDB/PHP/UFW configuration, and the Host-Only link between the Windows host and the VM.

Do not scan, exploit, or interfere with the Internet, corporate/production networks, physical LAN devices, other VMs, host operating systems, or any system not explicitly authorized for this task. Use only synthetic or DVWA-provided data. Never commit passwords, credentials, API keys, customer data, or production identifiers.

See [Scope and Safety](review/scope-and-safety.md) for the complete rules.
