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
- `host/Verify.cmd` and `host/verify.py` — Windows-side VirtualBox verification launcher and read-only verifier.
- `review/scope-and-safety.md` — authorized scope, network isolation, prohibited targets, and data-handling rules.
- `Build.cmd` — Windows build command wrapper.

## 3. Confirmed configuration information

- The required hypervisor for this task is Oracle VirtualBox.
- The user confirmed that the VM network adapter is set to **Host-Only**.
- The Windows Host-Only interface was observed with address `192.168.56.1/24`.
- The expected Host-Only network is `192.168.56.0/24`.
- The user reported the Ubuntu guest IPv4 address as `192.168.56.20`.

The reported guest address `192.168.56.20` is within the expected `192.168.56.0/24` Host-Only subnet. It remains user-provided until confirmed against Ubuntu's active interface output. Test Windows-to-guest browser access before marking end-to-end connectivity as passed.

## 4. Completion statement

**Repository preparation is complete; final lab verification is pending.** The repository includes the project documentation, configuration, guest installation and verification scripts, VirtualBox host verifier, scope and safety guidance, and the listed evidence screenshots. The guest IP and browser reachability still require confirmation from live output and screenshot inspection. Save genuine verification output after running the checks; do not substitute manually written status text.

## 7. Safety

Keep DVWA isolated on the Host-Only network. Do not use Bridged networking. Do not test systems outside the explicitly authorized lab. Never commit passwords, credentials, API keys, customer information, or production data.

See the main [project README](../README.md) and [Scope and Safety](../review/scope-and-safety.md).
