#!/usr/bin/env python3
"""Read-only verifier for the SunGrid DVWA VirtualBox lab.

Run on the Windows host:
  py -3 host\verify.py --vm "SunGrid-DVWA-VM" --ip 192.168.56.20

Checks VirtualBox VM metadata, enabled adapter attachment types, the expected
Host-Only subnet, VM running state, and the DVWA HTTP endpoint. It does not
change VirtualBox settings or prove that no external route exists.
"""
import argparse
import ipaddress
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path


def find_vboxmanage(explicit_path=None):
    if explicit_path:
        candidate = Path(explicit_path).expanduser()
        if candidate.is_file():
            return str(candidate)
        raise FileNotFoundError(f"VBoxManage not found at: {candidate}")

    from_path = shutil_which("VBoxManage") or shutil_which("VBoxManage.exe")
    if from_path:
        return from_path

    roots = [os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)")]
    for root in filter(None, roots):
        candidate = Path(root) / "Oracle" / "VirtualBox" / "VBoxManage.exe"
        if candidate.is_file():
            return str(candidate)
    raise FileNotFoundError("VBoxManage.exe not found. Install Oracle VirtualBox or pass --vboxmanage.")


def shutil_which(command):
    # Avoid a third-party dependency; use the Windows PATH lookup.
    import shutil
    return shutil.which(command)


def run_command(command):
    return subprocess.run(command, capture_output=True, text=True, timeout=25, check=False)


def parse_machine_readable(output):
    values = {}
    for line in output.splitlines():
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"')
    return values


def main():
    parser = argparse.ArgumentParser(description="Verify the SunGrid DVWA VirtualBox lab")
    parser.add_argument("--vm", default="SunGrid-DVWA-VM", help="VirtualBox VM name (default: SunGrid-DVWA-VM)")
    parser.add_argument("--ip", default="192.168.56.20", help="Ubuntu guest IPv4 address (default: 192.168.56.20)")
    parser.add_argument("--subnet", default="192.168.56.0/24", help="Expected Host-Only subnet")
    parser.add_argument("--vboxmanage", help="Optional full path to VBoxManage.exe")
    args = parser.parse_args()

    try:
        guest_ip = ipaddress.ip_address(args.ip)
        network = ipaddress.ip_network(args.subnet, strict=False)
    except ValueError as exc:
        print(f"[FAIL] Invalid IP/subnet: {exc}")
        return 2

    print("SunGrid DVWA VirtualBox host verification")
    print(f"VM: {args.vm}")
    print(f"Guest IP: {guest_ip}")
    print(f"Expected Host-Only subnet: {network}")
    print("-" * 54)

    if guest_ip not in network:
        print(f"[FAIL] Guest IP {guest_ip} is outside {network}.")
        return 1
    print(f"[PASS] Guest IP belongs to {network} (address supplied by operator; not read from guest).")

    try:
        vboxmanage = find_vboxmanage(args.vboxmanage)
    except FileNotFoundError as exc:
        print(f"[FAIL] {exc}")
        return 2
    print(f"[PASS] VBoxManage found: {vboxmanage}")

    info = run_command([vboxmanage, "showvminfo", args.vm, "--machinereadable"])
    if info.returncode != 0:
        print("[FAIL] Could not read VirtualBox VM information.")
        print((info.stderr or info.stdout).strip())
        return 2
    settings = parse_machine_readable(info.stdout)
    print("[PASS] VirtualBox VM information was read.")

    enabled_adapters = []
    host_only_adapters = []
    for index in range(1, 9):
        if settings.get(f"nic{index}", "").lower() in ("", "none"):
            continue
        attachment = settings.get(f"nic{index}", "").lower()
        enabled_adapters.append((index, attachment, settings.get(f"hostonlyadapter{index}", "")))
        extra = f", interface={settings.get(f'hostonlyadapter{index}', '')}" if attachment == "hostonly" else ""
        print(f"[INFO] Adapter {index}: {attachment}{extra}")
        if attachment == "hostonly":
            host_only_adapters.append(index)

    failures = 0
    if host_only_adapters:
        print("[PASS] At least one enabled VirtualBox adapter uses Host-Only attachment.")
    else:
        print("[FAIL] No enabled VirtualBox adapter uses Host-Only attachment.")
        failures += 1

    non_hostonly = [(i, mode) for i, mode, _ in enabled_adapters if mode != "hostonly"]
    if non_hostonly:
        print("[WARN] Other enabled adapters are present: " + ", ".join(f"Adapter {i}={mode}" for i, mode in non_hostonly))
        print("[WARN] Confirm these are disabled for final isolation; this script does not change VM settings.")
    else:
        print("[PASS] No other enabled adapter attachment types were detected.")

    listing = run_command([vboxmanage, "list", "runningvms"])
    if listing.returncode == 0:
        running = any(re.search(r'^"' + re.escape(args.vm) + r'"\s', line.strip()) for line in listing.stdout.splitlines())
        if running:
            print("[PASS] VM is listed as running.")
        else:
            print("[FAIL] VM is not listed as running.")
            failures += 1
    else:
        print("[FAIL] Could not list running VirtualBox VMs.")
        failures += 1

    url = f"http://{guest_ip}/DVWA/login.php"
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "SunGrid-Lab-Verifier/1.0"})
        with urllib.request.urlopen(request, timeout=8) as response:
            if 200 <= response.status < 400:
                print(f"[PASS] DVWA endpoint responded: {url} (HTTP {response.status})")
            else:
                print(f"[FAIL] DVWA endpoint returned HTTP {response.status}: {url}")
                failures += 1
    except urllib.error.HTTPError as exc:
        print(f"[FAIL] DVWA endpoint returned HTTP {exc.code}: {url}")
        failures += 1
    except Exception as exc:
        print(f"[FAIL] DVWA endpoint not reachable: {url} ({exc})")
        failures += 1

    print("-" * 54)
    if failures:
        print(f"RESULT: NOT VERIFIED ({failures} check(s) failed)")
        return 1
    print("RESULT: CHECKS PASSED (review warnings and confirm guest IP from Ubuntu).")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except subprocess.TimeoutExpired:
        print("[FAIL] VirtualBox command timed out.")
        sys.exit(2)
