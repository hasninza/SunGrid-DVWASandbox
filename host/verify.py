#!/usr/bin/env python3
"""Verify a VMware Workstation VM and its DVWA Host-Only endpoint.

Run on the Windows host:
  python host\verify.py --vmx "C:\path\to\SunGrid-DVWA-VM.vmx" --ip 192.168.56.10

The script is read-only. It does not change VMware or guest network settings.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path


def find_vmrun():
    found = shutil.which("vmrun")
    if found:
        return found
    roots = [
        os.environ.get("ProgramFiles"),
        os.environ.get("ProgramFiles(x86)"),
    ]
    for root in filter(None, roots):
        candidate = Path(root) / "VMware" / "VMware Workstation" / "vmrun.exe"
        if candidate.is_file():
            return str(candidate)
    return None


def run_vmrun(vmrun, args):
    return subprocess.run(
        [vmrun, "-T", "ws", *args],
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )


def read_vmware_adapters(vmx_path):
    adapters = {}
    pattern = re.compile(r'^(ethernet\d+)\.(present|connectionType|vnet)\s*=\s*(.*?)\s*$')
    with vmx_path.open("r", encoding="utf-8", errors="replace") as handle:
        for line in handle:
            match = pattern.match(line.strip())
            if match:
                adapter, key, value = match.groups()
                adapters.setdefault(adapter, {})[key] = value.strip().strip('"')
    return adapters


def main():
    parser = argparse.ArgumentParser(description="Verify SunGrid DVWA VMware lab")
    parser.add_argument("--vmx", required=True, help="Full path to the VMware .vmx file")
    parser.add_argument("--ip", required=True, help="Kali guest IPv4 address serving DVWA")
    args = parser.parse_args()

    vmx_path = Path(args.vmx).expanduser()
    if not vmx_path.is_file():
        print(f"[FAIL] VMX file not found: {vmx_path}")
        return 2

    print("SunGrid DVWA VMware Workstation host verification")
    print(f"VMX file: {vmx_path}")
    print(f"Guest IP: {args.ip}")
    print("-" * 48)
    failures = 0

    vmrun = find_vmrun()
    if not vmrun:
        print("[FAIL] vmrun.exe not found. Install VMware Workstation or add its folder to PATH.")
        return 2
    print(f"[PASS] VMware vmrun found: {vmrun}")

    listing = run_vmrun(vmrun, ["list"])
    if listing.returncode != 0:
        print("[FAIL] Could not list running VMware Workstation VMs.")
        print((listing.stderr or listing.stdout).strip())
        return 2

    target = os.path.normcase(os.path.abspath(str(vmx_path)))
    running_paths = [
        line.strip().strip('"')
        for line in listing.stdout.splitlines()
        if line.strip().lower().endswith(".vmx")
    ]
    is_running = any(
        os.path.normcase(os.path.abspath(path)) == target
        for path in running_paths
    )
    if is_running:
        print("[PASS] VM is running in VMware Workstation.")
    else:
        print("[FAIL] This VMX file is not listed as a running VM.")
        failures += 1

    try:
        adapters = read_vmware_adapters(vmx_path)
    except OSError as exc:
        print(f"[FAIL] Could not read VMX network settings: {exc}")
        return 2

    active_adapters = []
    for name, settings in sorted(adapters.items()):
        present = settings.get("present", "TRUE").upper() != "FALSE"
        if present:
            mode = settings.get("connectionType", "not specified")
            vnet = settings.get("vnet", "")
            active_adapters.append((name, mode, vnet))
            suffix = f", network={vnet}" if vnet else ""
            print(f"[INFO] {name}: mode={mode}{suffix}")

    host_only = [item for item in active_adapters if item[1].lower() == "hostonly"]
    if host_only:
        print("[PASS] VMware Host-Only network adapter is configured.")
    else:
        print("[FAIL] No enabled VMware adapter is configured with connectionType=hostonly.")
        if not active_adapters:
            print("       No enabled ethernet adapters were found in the VMX file.")
        failures += 1

    url = f"http://{args.ip}/DVWA/login.php"
    try:
        request = urllib.request.Request(
            url, headers={"User-Agent": "SunGrid-Lab-Verifier/1.0"}
        )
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

    print("-" * 48)
    if failures:
        print(f"RESULT: NOT VERIFIED ({failures} check(s) failed)")
        return 1
    print("RESULT: ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except subprocess.TimeoutExpired:
        print("[FAIL] VMware vmrun command timed out.")
        sys.exit(2)
