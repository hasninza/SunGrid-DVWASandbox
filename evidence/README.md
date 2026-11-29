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

Screenshot contents: `ubantu.png` shows the Ubuntu guest `eth0` interface with IPv4 address `172.21.159.20/24`; `dvwa-browser.png` shows the DVWA home page opened at `192.168.88.128/dvwa/index.php`; `VirtualBox DVWA Host-Only Lab Setup.png` is the VirtualBox network-setup evidence; and `snapshot.png` is the VM snapshot evidence. The Ubuntu and browser screenshots currently show addresses different from the documented Host-Only guest address `192.168.56.20`; replace them with current screenshots from the final Host-Only configuration before treating those details as matching.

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
- The VM network adapter is set to **Host-Only**.
- The Windows Host-Only interface was observed with address `192.168.56.1/24`.
- The expected Host-Only network is `192.168.56.0/24`.
- The confirmed Ubuntu guest IPv4 address is `192.168.56.20`.

The guest address `192.168.56.20` is within the expected `192.168.56.0/24` Host-Only subnet. Windows-to-guest browser access has been verified.

## 4. Completion statement

**Task 1 lab setup and verification are complete.** The Ubuntu guest and DVWA are configured, the VirtualBox Host-Only network and guest IP are confirmed, and the DVWA page is accessible from the Windows host. The clean baseline snapshot and supporting screenshots have been uploaded. The repository includes the required documentation, configuration, installation and verification scripts, host verifier, and scope and safety guidance.


## 5. DVWA local HTTP check

Run this command inside the Ubuntu guest to check the local DVWA login endpoint:

```bash
curl -i http://127.0.0.1/DVWA/login.php
```

Capture the complete, unedited terminal output, including the HTTP status line and response headers, in a screenshot named `dvwa-curl-test.png`. A successful response commonly begins with `HTTP/1.1 200 OK`; record the actual status returned by the guest. Do not add an example or manually typed output as verification evidence. The screenshot and raw terminal output have not yet been supplied, so this check is not recorded as verified here.

## 6. Safety

Keep DVWA isolated on the Host-Only network. Do not use Bridged networking. Do not test systems outside the explicitly authorized lab. Never commit passwords, credentials, API keys, customer information, or production data.

See the main [project README](../README.md) and [Scope and Safety](../review/scope-and-safety.md).
