import os
import psutil
from datetime import datetime

SUSPICIOUS_MODULES = ("pynput", "evdev", "xlib", "keyboard", "pyxhook")

def scan_processes():
    alerts = []
    current_pid = os.getpid()

    for proc in psutil.process_iter(["pid", "name", "cmdline", "username"]):
        try:
            pid = proc.info["pid"]
            if pid == current_pid:
                continue

            cmdline = " ".join(proc.info["cmdline"] or []).lower()
            reasons = []

            for mmap in proc.memory_maps():
                path_lower = mmap.path.lower()
                if any(mod in path_lower for mod in SUSPICIOUS_MODULES):
                    reasons.append(f"Loaded input-hooking library: {os.path.basename(mmap.path)}")
                    break

            for f in proc.open_files():
                if "/dev/input" in f.path:
                    reasons.append(f"Direct raw input device handle: {f.path}")

            if any(word in cmdline for word in ("keylog", "pynput", "listener")):
                reasons.append(f"Suspicious command line: {cmdline}")

            if reasons:
                alerts.append({
                    "pid": pid,
                    "name": proc.info["name"],
                    "user": proc.info["username"],
                    "reasons": reasons
                })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return alerts

if __name__ == "__main__":
    print(f"[*] Running Endpoint Keylogger Detection Scan at {datetime.now()}...\n")
    findings = scan_processes()

    if not findings:
        print("[+] Clean: No suspicious input-hooking processes detected.")
    else:
        for item in findings:
            print(f"[!] ALERT - PID: {item['pid']} | Process: {item['name']} | User: {item['user']}")
            for r in item["reasons"]:
                print(f"    -> {r}")
