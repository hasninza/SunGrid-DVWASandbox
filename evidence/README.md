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
| `verification-output.txt` | Verification record; currently contains a superseded notice, not a raw verification transcript |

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

The Windows host address is not the Ubuntu guest address. The guest's actual Host-Only IP must be taken from the Ubuntu guest's real network output.

## 4. Verification evidence still required

The following checks must be supported by genuine evidence before the task can be marked fully verified:

1. Capture the Ubuntu guest's actual network configuration using `ip a`.
2. Confirm the guest has an address on the Host-Only network.
3. Confirm the DVWA login page opens from the Windows host using the guest's Host-Only IP.
4. Inspect the snapshot screenshot and confirm it shows the intended clean baseline.
5. Save the complete, unedited output from the actual verification commands in `verification-output.txt`.

Suggested guest-side command:

```bash
sudo bash guest/verify-guest.sh
```

This guest script checks local services and the local DVWA endpoint. It does not independently verify VirtualBox adapter settings or Windows-to-guest reachability.

## 5. Verification transcript integrity

The current `verification-output.txt` is explicitly marked **SUPERSEDED**. It explains that the previous manually written summary was not raw terminal output from the required VirtualBox environment.

Do not treat that notice as a successful test result. Replace it only with the complete, unedited output captured from the real verification run. Do not invent, reconstruct, or manually type test results.

## 6. Completion statement

The project documentation and the listed screenshot files have been added to the GitHub repository. The Host-Only adapter configuration has been confirmed by the user, and the Windows Host-Only interface address has been recorded.

The repository's documentation and evidence record are organized. Final technical verification is not yet fully evidenced until the Ubuntu guest IP, Windows browser reachability, clean snapshot contents, and genuine terminal transcript have been checked.

## 7. Safety

Keep DVWA isolated on the Host-Only network. Do not use Bridged networking. Do not test systems outside the explicitly authorized lab. Never commit passwords, credentials, API keys, customer information, or production data.

See the main [project README](../README.md) and [Scope and Safety](../review/scope-and-safety.md).
