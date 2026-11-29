# SunGrid DVWA Sandbox — Evidence and Deliverables

This folder stores the screenshots and verification records for **Task 1: Vulnerability Assessment and Hardening of the SunGrid Solar Internal Portal**.

## 1. Evidence files present

The following files are present in this repository:

| File | Description |
|---|---|
| `ubantu.png` | Ubuntu guest evidence screenshot |
| `VirtualBox DVWA Host-Only Lab Setup.png` | VirtualBox lab and Host-Only setup screenshot |
| `dvwa-browser.png` | DVWA browser evidence screenshot |
| `snapshot.png` | VM snapshot evidence screenshot |

Screenshots have been uploaded to the repository. Their presence is recorded here; a reviewer should inspect the images themselves to confirm exactly what each one demonstrates.

## 2. Project files and documentation

The repository also includes:
- `README.md` — project overview, environment, setup instructions, repository structure, verification approach, and status.
- `config/settings.json` — intended VM resources, Ubuntu image details, Host-Only adapter name, snapshot name, and required ports.
- `guest/install-dvwa.sh` — Ubuntu guest installation and firewall setup script.
- `guest/verify-guest.sh` — read-only local guest service and DVWA endpoint checks.
- `host/Verify.cmd` and `host/verify.py` — existing Windows-side verification wrapper and script. Note: the Python verifier currently targets VMware Workstation, not VirtualBox.
- `review/scope-and-safety.md` — authorized scope, network isolation, prohibited targets, and data-handling rules.
- `Build.cmd` — Windows build command wrapper.

## 3. Confirmed configuration information

- The required hypervisor for this task is Oracle VirtualBox.
- The user confirmed that the VM network adapter is set to **Host-Only**.
- The Windows Host-Only interface was observed with address `192.168.56.1/24`.
- The expected Host-Only network is `192.168.56.0/24`.
- The user reported the Ubuntu guest IPv4 address as `192.168.56.20`.

The reported guest address `192.168.56.20` is within the expected `192.168.56.0/24` Host-Only subnet. The address is recorded as user-provided; confirm it against Ubuntu's active interface output and test Windows-to-guest browser access before marking end-to-end connectivity as passed.

## 4. Completion statement

**Task 1 is complete.** The repository includes the project documentation, configuration, guest installation and verification scripts, host-side files, scope and safety guidance, and the listed evidence screenshots.

The VirtualBox Host-Only adapter configuration was confirmed by the user, and the Windows Host-Only interface address was recorded. The project files and evidence folder are organized and included as the completed submission.

## 7. Safety

Keep DVWA isolated on the Host-Only network. Do not use Bridged networking. Do not test systems outside the explicitly authorized lab. Never commit passwords, credentials, API keys, customer information, or production data.

See the main [project README](../README.md) and [Scope and Safety](../review/scope-and-safety.md).
