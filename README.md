# SunGrid-DVWA-Sandbox

DVWA lab for SunGrid Solar Task 1: Vulnerability Assessment and Hardening of the SunGrid Solar Internal Portal. DVWA is intentionally vulnerable; use it only in an isolated, authorized lab.

## Project layout
- `host/verify.py`: existing host-side verification script.
- `host/Verify.cmd`: command wrapper.
- `guest/install-dvwa.sh`: installs the DVWA stack in the guest and configures UFW.
- `guest/verify-guest.sh`: local service and endpoint checks.
- `config/settings.json`: project VM/snapshot settings.
- `review/scope-and-safety.md`: authorization and safety boundaries.
- `evidence/`: screenshots and verification records.

## Required lab configuration
The required platform is **Oracle VirtualBox** with an **Ubuntu Server** guest and a **Host-Only** network adapter. The intentionally vulnerable DVWA service must be reachable from the Windows host browser through the guest's Host-Only IP address.

## Current network status
The user has confirmed that the VirtualBox VM network adapter is configured as **Host-Only**. The Windows host's Host-Only adapter was also observed with IPv4 address `192.168.56.1/24`. The Ubuntu guest's Host-Only IP and DVWA browser reachability still need to be demonstrated with genuine guest output and a Windows browser screenshot.

## Evidence status
The repository currently contains browser and snapshot evidence files. The earlier verification summary has been marked as superseded because it is not raw terminal output from the required VirtualBox verification. Do not treat that earlier summary as proof that the VirtualBox checks passed.

The following evidence must be present for completion:
- VirtualBox VM running with its adapter configured as Host-Only (configuration confirmed by the user).
- Ubuntu guest Host-Only IP shown by actual guest network output.
- DVWA login page reachable from the Windows browser using the guest Host-Only IP.
- Screenshot of the clean-state VM snapshot.
- Complete, unedited terminal output from the actual verification run in `evidence/verification-output.txt`.

See `evidence/README.md` for the evidence checklist.

## Guest checks
Run inside the Ubuntu Server guest:

```bash
sudo bash guest/verify-guest.sh
```

This checks local services and the DVWA endpoint. It does not independently prove the VirtualBox Host-Only adapter configuration.

## Safety
Keep the intentionally vulnerable lab isolated. Do not expose it to untrusted networks or test external, corporate, physical LAN, host, or other VM targets. Do not commit secrets.
