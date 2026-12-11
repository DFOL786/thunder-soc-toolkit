
import tkinter as tk
from tkinter import ttk, messagebox
import psutil
import platform
import socket
import subprocess
import json
import re
import os
import hashlib
import shutil
import sys
import urllib.parse
from pathlib import Path
from tkinter import filedialog, simpledialog
from datetime import datetime


# ==========================================
# THUNDER SOC TOOLKIT
# Main Application
# ==========================================

APP_NAME = "THUNDER SOC TOOLKIT | HYBRID"

BG_COLOR = "#ffffff"
PANEL_COLOR = "#f5f5f5"
GREEN = "#000000"
TEXT_COLOR = "#000000"
MUTED = "#444444"
RED = "#cc0000"


class ThunderSOC:

    def __init__(self, root):

        self.root = root
        self.root.title(APP_NAME)
        self.root.geometry("1100x720")
        self.root.minsize(900, 600)
        self.root.configure(bg=BG_COLOR)

        # USB Security Monitor state
        self.usb_monitor_running = False
        self.usb_monitor_job = None
        self.usb_known_devices = {}
        self.usb_monitor_button = None

        # File Integrity Monitor state
        self.file_monitor_running = False
        self.file_monitor_job = None
        self.file_monitor_folder = None
        self.file_baseline = {}
        self.file_monitor_button = None

        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        self.create_styles()
        self.create_header()
        self.create_dashboard()
        self.create_output_area()
        self.create_footer()

    # ======================================
    # STYLES
    # ======================================

    def create_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=BG_COLOR,
            foreground=TEXT_COLOR,
            fieldbackground=BG_COLOR,
            rowheight=28
        )

        style.configure(
            "Treeview.Heading",
            background="#eeeeee",
            foreground=TEXT_COLOR,
            font=("Arial", 10, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", "#dddddd")],
            foreground=[("selected", "#000000")]
        )

    # ======================================
    # HEADER
    # ======================================

    def create_header(self):
        header = tk.Frame(self.root, bg="#ffffff", height=76)
        header.pack(fill="x", side="top")
        header.pack_propagate(False)
        brand = tk.Frame(header, bg="#ffffff")
        brand.pack(side="left", padx=24, pady=12)
        tk.Label(brand, text="THUNDER SOC", bg="#ffffff", fg="#111827",
                 font=("Arial", 19, "bold")).pack(anchor="w")
        tk.Label(brand, text="SECURITY OPERATIONS TOOLKIT", bg="#ffffff", fg="#64748b",
                 font=("Arial", 8, "bold")).pack(anchor="w", pady=(2, 0))
        right = tk.Frame(header, bg="#ffffff")
        right.pack(side="right", padx=24)
        tk.Label(right, text="LOCAL DEFENSIVE MONITORING  |  WINDOWS",
                 bg="#ffffff", fg="#475569", font=("Arial", 9, "bold")).pack()
        tk.Frame(self.root, bg="#e2e8f0", height=1).pack(fill="x")


    def create_dashboard(self):
        shell = tk.Frame(self.root, bg="#f1f5f9")
        shell.pack(fill="both", expand=True)
        sidebar = tk.Frame(shell, bg="#111827", width=225)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)
        tk.Label(sidebar, text="WORKSPACE", bg="#111827", fg="#94a3b8",
                 font=("Arial", 8, "bold")).pack(anchor="w", padx=18, pady=(22, 10))
        nav = [
            ("Dashboard / Overview", self.system_scan),
            ("System Analyzer", self.system_scan),
            ("Process Analyzer", self.process_scan),
            ("Suspicious Processes", self.suspicious_process_scan),
            ("Network Analyzer", self.network_scan),
            ("Port Scanner", self.port_scan),
            ("USB Analyzer", self.usb_scan),
            ("USB Security Monitor", self.toggle_usb_monitor),
            ("File Integrity Monitor", self.toggle_file_monitor),
            ("Malware Scanner", self.malware_scan),
            ("Startup Analyzer", self.startup_analyzer),
            ("Phishing Analyzer", self.phishing_analyzer),
            ("Event Log Analyzer", self.security_logs_scan),
            ("AI Security Assistant", self.ai_security_assistant),
            ("USB Deployment & Reports", self.usb_deployment_and_reports),
        ]
        self.module_buttons = {}
        for label, command in nav:
            btn = tk.Button(sidebar, text="  " + label, command=command,
                            anchor="w", bg="#111827", fg="#e2e8f0",
                            activebackground="#263449", activeforeground="#ffffff",
                            relief="flat", bd=0, padx=12, pady=7,
                            font=("Arial", 9), cursor="hand2")
            btn.pack(fill="x", padx=8, pady=1)
            self.module_buttons[label] = btn
            if label == "USB Security Monitor":
                self.usb_monitor_button = btn
            elif label == "File Integrity Monitor":
                self.file_monitor_button = btn
        tk.Frame(sidebar, bg="#334155", height=1).pack(fill="x", padx=14, pady=14)
        tk.Button(sidebar, text="  Clear Analysis Output", command=self.clear_output,
                  anchor="w", bg="#111827", fg="#fca5a5", activebackground="#263449",
                  activeforeground="#ffffff", relief="flat", padx=12, pady=8,
                  font=("Arial", 9), cursor="hand2").pack(fill="x", padx=8)
        tk.Label(sidebar, text="THUNDER SOC  |  v3 HYBRID", bg="#111827", fg="#64748b",
                 font=("Arial", 8)).pack(side="bottom", anchor="w", padx=16, pady=14)

        self.workspace = tk.Frame(shell, bg="#f1f5f9")
        self.workspace.pack(side="left", fill="both", expand=True)
        intro = tk.Frame(self.workspace, bg="#f1f5f9")
        intro.pack(fill="x", padx=24, pady=(20, 8))
        tk.Label(intro, text="Security Operations Dashboard", bg="#f1f5f9", fg="#0f172a",
                 font=("Arial", 20, "bold")).pack(anchor="w")
        tk.Label(intro, text="Choose a tool from the navigation panel to inspect this Windows system.",
                 bg="#f1f5f9", fg="#64748b", font=("Arial", 10)).pack(anchor="w", pady=(4, 0))
        cards = tk.Frame(self.workspace, bg="#f1f5f9")
        cards.pack(fill="x", padx=20, pady=10)
        summaries = [("14", "Security modules"), ("LOCAL", "Analysis mode"),
                     ("USB", "Portable deployment")]
        for value, caption in summaries:
            card = tk.Frame(cards, bg="#ffffff", highlightbackground="#e2e8f0", highlightthickness=1)
            card.pack(side="left", fill="x", expand=True, padx=5)
            tk.Label(card, text=value, bg="#ffffff", fg="#0f172a",
                     font=("Arial", 17, "bold")).pack(anchor="w", padx=14, pady=(10, 0))
            tk.Label(card, text=caption, bg="#ffffff", fg="#64748b",
                     font=("Arial", 9)).pack(anchor="w", padx=14, pady=(0, 10))


    def create_output_area(self):
        output_frame = tk.Frame(self.workspace, bg="#ffffff", highlightbackground="#e2e8f0", highlightthickness=1)
        output_frame.pack(fill="both", expand=True, padx=25, pady=(8, 18))
        top = tk.Frame(output_frame, bg="#ffffff")
        top.pack(fill="x", padx=14, pady=(12, 6))
        tk.Label(top, text="ANALYSIS CONSOLE", bg="#ffffff", fg="#0f172a",
                 font=("Arial", 11, "bold")).pack(side="left")
        tk.Label(top, text="LIVE LOCAL OUTPUT", bg="#ffffff", fg="#64748b",
                 font=("Arial", 8, "bold")).pack(side="right")
        self.output = tk.Text(output_frame, bg="#fbfdff", fg="#111827",
                              insertbackground="#111827", font=("Consolas", 10),
                              relief="flat", wrap="word", padx=14, pady=12)
        self.output.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.output.insert("end", "THUNDER SOC TOOLKIT INITIALIZED\n" + "=" * 48 +
                           "\nHybrid workspace ready. Select a module from the left navigation.\n\n"
                           "Notice: Findings are indicators for investigation, not automatic proof of compromise.\n")


    def create_footer(self):
        footer = tk.Label(self.root,
            text="THUNDER SOC TOOLKIT  |  DEFENSIVE USE ONLY  |  HYBRID INTERFACE",
            bg="#ffffff", fg="#64748b", font=("Arial", 8), pady=7)
        footer.pack(side="bottom", fill="x")


    def clear_output(self):

        self.output.delete("1.0", tk.END)

        self.write_output(
            "Terminal cleared.\n"
        )

    def write_output(self, text):

        self.output.insert(
            tk.END,
            str(text) + "\n"
        )

        self.output.see(tk.END)

        self.root.update_idletasks()

    def start_scan(self, title):

        self.output.delete("1.0", tk.END)

        self.write_output("=" * 65)
        self.write_output(f"THUNDER SOC | {title}")
        self.write_output("=" * 65)
        self.write_output(
            f"Scan Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        )
        self.write_output("")

    # ======================================
    # 1. SYSTEM ANALYZER
    # ======================================

    def system_scan(self):

        try:

            self.start_scan("SYSTEM ANALYZER")

            self.write_output("[+] SYSTEM INFORMATION")

            self.write_output(
                f"Operating System: {platform.system()}"
            )

            self.write_output(
                f"OS Version: {platform.version()}"
            )

            self.write_output(
                f"Computer Name: {platform.node()}"
            )

            self.write_output(
                f"Architecture: {platform.machine()}"
            )

            self.write_output(
                f"Processor: {platform.processor()}"
            )

            self.write_output("")

            self.write_output("[+] CPU INFORMATION")

            self.write_output(
                f"CPU Cores: {psutil.cpu_count(logical=False)}"
            )

            self.write_output(
                f"Logical CPUs: {psutil.cpu_count(logical=True)}"
            )

            self.write_output(
                f"CPU Usage: {psutil.cpu_percent(interval=1)}%"
            )

            self.write_output("")

            self.write_output("[+] MEMORY INFORMATION")

            memory = psutil.virtual_memory()

            self.write_output(
                f"Total RAM: {memory.total / (1024**3):.2f} GB"
            )

            self.write_output(
                f"Used RAM: {memory.used / (1024**3):.2f} GB"
            )

            self.write_output(
                f"Available RAM: {memory.available / (1024**3):.2f} GB"
            )

            self.write_output(
                f"Memory Usage: {memory.percent}%"
            )

            self.write_output("")

            self.write_output("[+] DISK INFORMATION")

            for partition in psutil.disk_partitions():

                try:

                    usage = psutil.disk_usage(
                        partition.mountpoint
                    )

                    self.write_output(
                        f"Drive: {partition.device}"
                    )

                    self.write_output(
                        f"Total: {usage.total / (1024**3):.2f} GB"
                    )

                    self.write_output(
                        f"Used: {usage.used / (1024**3):.2f} GB"
                    )

                    self.write_output(
                        f"Free: {usage.free / (1024**3):.2f} GB"
                    )

                    self.write_output(
                        f"Usage: {usage.percent}%"
                    )

                    self.write_output("-" * 40)

                except PermissionError:
                    continue

            self.write_output("\n[+] SYSTEM ANALYSIS COMPLETED")

        except Exception as error:

            messagebox.showerror(
                "System Analyzer Error",
                str(error)
            )

    # ======================================
    # 2. PROCESS ANALYZER
    # ======================================

    def process_scan(self):

        try:

            self.start_scan("PROCESS ANALYZER")

            processes = []

            for process in psutil.process_iter(
                ["pid", "name", "username", "memory_percent", "status"]
            ):

                try:

                    info = process.info

                    processes.append(info)

                except (
                    psutil.NoSuchProcess,
                    psutil.AccessDenied,
                    psutil.ZombieProcess
                ):

                    continue

            self.write_output(
                f"[+] Total Running Processes: {len(processes)}"
            )

            self.write_output("")
            self.write_output(
                f"{'PID':<10} {'PROCESS NAME':<30} {'MEMORY':<12} {'STATUS'}"
            )

            self.write_output("-" * 75)

            for process in processes:

                pid = process.get("pid", "N/A")

                name = process.get("name") or "Unknown"

                memory = process.get("memory_percent") or 0

                status = process.get("status") or "Unknown"

                self.write_output(
                    f"{pid:<10} {name[:28]:<30} "
                    f"{memory:.2f}%{'':<7} {status}"
                )

            self.write_output("")
            self.write_output("[+] PROCESS ANALYSIS COMPLETED")

        except Exception as error:

            messagebox.showerror(
                "Process Analyzer Error",
                str(error)
            )

    # ======================================
    # 3. NETWORK ANALYZER
    # ======================================

    def network_scan(self):

        try:

            self.start_scan("NETWORK ANALYZER")

            self.write_output("[+] HOST INFORMATION")

            hostname = socket.gethostname()

            self.write_output(
                f"Hostname: {hostname}"
            )

            try:

                local_ip = socket.gethostbyname(hostname)

                self.write_output(
                    f"Local IP: {local_ip}"
                )

            except socket.gaierror:

                self.write_output(
                    "Local IP: Unable to detect"
                )

            self.write_output("")
            self.write_output("[+] ACTIVE NETWORK CONNECTIONS")

            connections = psutil.net_connections(
                kind="inet"
            )

            self.write_output(
                f"Total Connections Detected: {len(connections)}"
            )

            self.write_output("")

            self.write_output(
                f"{'PROTOCOL':<10} {'LOCAL ADDRESS':<25} "
                f"{'REMOTE ADDRESS':<25} {'STATUS'}"
            )

            self.write_output("-" * 90)

            for connection in connections:

                protocol = (
                    "TCP" if connection.type == socket.SOCK_STREAM
                    else "UDP"
                )

                local_address = (
                    f"{connection.laddr.ip}:{connection.laddr.port}"
                    if connection.laddr else "N/A"
                )

                remote_address = (
                    f"{connection.raddr.ip}:{connection.raddr.port}"
                    if connection.raddr else "N/A"
                )

                status = connection.status or "N/A"

                self.write_output(
                    f"{protocol:<10} "
                    f"{local_address:<25} "
                    f"{remote_address:<25} "
                    f"{status}"
                )

            self.write_output("")
            self.write_output("[+] NETWORK ANALYSIS COMPLETED")

        except psutil.AccessDenied:

            self.write_output(
                "[!] Access denied. Try running the application "
                "as Administrator."
            )

        except Exception as error:

            messagebox.showerror(
                "Network Analyzer Error",
                str(error)
            )


    # ======================================
    # 4. USB PORT ANALYZER
    # ======================================

    def get_usb_devices(self):
        """Return currently detected USB-related Plug and Play devices."""

        if platform.system() != "Windows":
            raise OSError("USB monitoring currently supports Windows only.")

        powershell_command = (
            "Get-CimInstance Win32_PnPEntity | "
            "Where-Object { $_.PNPDeviceID -like 'USB*' } | "
            "Select-Object Name, Manufacturer, PNPDeviceID, Status | "
            "ConvertTo-Json -Compress"
        )

        result = subprocess.run(
            [
                "powershell.exe",
                "-NoProfile",
                "-Command",
                powershell_command
            ],
            capture_output=True,
            text=True,
            timeout=20
        )

        if result.returncode != 0:
            error_text = result.stderr.strip() or "PowerShell USB query failed."
            raise RuntimeError(error_text)

        output = result.stdout.strip()
        if not output:
            return {}

        devices = json.loads(output)
        if isinstance(devices, dict):
            devices = [devices]

        device_map = {}
        for device in devices:
            device_id = device.get("PNPDeviceID") or device.get("Name") or "Unknown device"
            device_map[device_id] = device

        return device_map

    def toggle_usb_monitor(self):
        """Start or stop periodic USB connection monitoring."""

        if self.usb_monitor_running:
            self.stop_usb_monitor()
            return

        if platform.system() != "Windows":
            messagebox.showerror(
                "USB Monitor",
                "The USB Security Monitor currently supports Windows only."
            )
            return

        self.start_scan("USB SECURITY MONITOR")
        self.write_output("[+] Starting USB connection monitoring...")
        self.write_output("[i] Checking every 3 seconds. This is device-change monitoring, not a malware scan.")

        try:
            self.usb_known_devices = self.get_usb_devices()
        except Exception as error:
            self.write_output(f"[!] Could not create initial USB snapshot: {error}")
            return

        self.usb_monitor_running = True
        if self.usb_monitor_button:
            self.usb_monitor_button.config(text="STOP USB MONITOR", bg="#f2cccc")

        self.write_output(f"[+] Baseline created: {len(self.usb_known_devices)} USB-related device(s) currently detected.")
        self.write_output("[i] Connect or remove a USB device to see an event.\n")
        self.usb_monitor_job = self.root.after(3000, self.check_usb_changes)

    def check_usb_changes(self):
        """Compare the current USB device list with the previous snapshot."""

        if not self.usb_monitor_running:
            return

        try:
            current_devices = self.get_usb_devices()
            previous_ids = set(self.usb_known_devices)
            current_ids = set(current_devices)

            added_ids = current_ids - previous_ids
            removed_ids = previous_ids - current_ids

            for device_id in sorted(added_ids):
                device = current_devices[device_id]
                self.write_output("[!] NEW USB DEVICE DETECTED")
                self.write_output(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                self.write_output(f"Name: {device.get('Name') or 'Unknown'}")
                self.write_output(f"Manufacturer: {device.get('Manufacturer') or 'Unknown'}")
                self.write_output(f"Status: {device.get('Status') or 'Unknown'}")
                self.write_output(f"Device ID: {device_id}")
                self.write_output("-" * 60)


            for device_id in sorted(removed_ids):
                old_device = self.usb_known_devices[device_id]
                self.write_output("[i] USB DEVICE REMOVED")
                self.write_output(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                self.write_output(f"Name: {old_device.get('Name') or 'Unknown'}")
                self.write_output(f"Device ID: {device_id}")
                self.write_output("-" * 60)


            if not added_ids and not removed_ids:
                self.write_output(f"[OK] No USB device changes detected at {datetime.now().strftime('%H:%M:%S')}")

            self.usb_known_devices = current_devices

        except Exception as error:
            self.write_output(f"[!] USB monitoring check failed: {error}")

        if self.usb_monitor_running:
            self.usb_monitor_job = self.root.after(3000, self.check_usb_changes)

    def stop_usb_monitor(self):
        self.usb_monitor_running = False

        if self.usb_monitor_job is not None:
            self.root.after_cancel(self.usb_monitor_job)
            self.usb_monitor_job = None

        if self.usb_monitor_button:
            self.usb_monitor_button.config(text="USB SECURITY MONITOR", bg="#eeeeee")

        self.write_output("[+] USB Security Monitor stopped.")

    # ======================================
    # 5. FILE INTEGRITY MONITOR
    # ======================================

    @staticmethod
    def calculate_file_hash(file_path):
        """Calculate a SHA-256 hash without loading the whole file into memory."""
        digest = hashlib.sha256()
        with open(file_path, "rb") as file_handle:
            for chunk in iter(lambda: file_handle.read(1024 * 1024), b""):
                digest.update(chunk)
        return digest.hexdigest()

    def create_file_snapshot(self, folder):
        """Create a map of relative file paths to SHA-256 hashes."""
        snapshot = {}
        skipped = 0

        for current_root, directories, files in os.walk(folder):
            # Avoid common system metadata folders where possible.
            directories[:] = [
                name for name in directories
                if name not in {"$RECYCLE.BIN", "System Volume Information"}
            ]

            for filename in files:
                full_path = os.path.join(current_root, filename)
                relative_path = os.path.relpath(full_path, folder)

                try:
                    snapshot[relative_path] = self.calculate_file_hash(full_path)
                except (OSError, PermissionError):
                    skipped += 1

        return snapshot, skipped

    def toggle_file_monitor(self):
        """Create a baseline and monitor a selected folder for file changes."""
        if self.file_monitor_running:
            self.stop_file_monitor()
            return

        folder = filedialog.askdirectory(
            title="Choose a folder to monitor for file changes"
        )
        if not folder:
            return

        self.start_scan("FILE INTEGRITY MONITOR")
        self.write_output(f"[+] Selected folder: {folder}")
        self.write_output("[i] Creating SHA-256 baseline. Large folders may take time...")

        try:
            baseline, skipped = self.create_file_snapshot(folder)
        except Exception as error:
            messagebox.showerror("File Integrity Monitor", str(error))
            return

        self.file_monitor_folder = folder
        self.file_baseline = baseline
        self.file_monitor_running = True

        if self.file_monitor_button:
            self.file_monitor_button.config(
                text="STOP FILE MONITOR",
                bg="#f2cccc"
            )

        self.write_output(f"[+] Baseline created: {len(baseline)} file(s).")
        if skipped:
            self.write_output(f"[!] {skipped} file(s) could not be read and were skipped.")
        self.write_output("[i] Monitoring every 5 seconds. This detects changes; it does not identify malware.")
        self.file_monitor_job = self.root.after(5000, self.check_file_integrity)

    def check_file_integrity(self):
        if not self.file_monitor_running or not self.file_monitor_folder:
            return

        try:
            current, skipped = self.create_file_snapshot(self.file_monitor_folder)
            old_paths = set(self.file_baseline)
            new_paths = set(current)

            added = sorted(new_paths - old_paths)
            deleted = sorted(old_paths - new_paths)
            changed = sorted(
                path for path in (old_paths & new_paths)
                if self.file_baseline[path] != current[path]
            )

            if not (added or deleted or changed):
                self.write_output(
                    f"[OK] No file changes detected at {datetime.now().strftime('%H:%M:%S')}."
                )
            else:
                self.write_output(f"\n[!] FILE CHANGES DETECTED — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                for path in added:
                    self.write_output(f"[NEW] {path}")
                for path in changed:
                    self.write_output(f"[MODIFIED] {path}")
                for path in deleted:
                    self.write_output(f"[DELETED] {path}")

            if skipped:
                self.write_output(f"[i] {skipped} file(s) could not be read during this check.")

            # Update the snapshot so each change is reported once.
            self.file_baseline = current

        except Exception as error:
            self.write_output(f"[!] File integrity check failed: {error}")

        if self.file_monitor_running:
            self.file_monitor_job = self.root.after(5000, self.check_file_integrity)

    def stop_file_monitor(self):
        self.file_monitor_running = False

        if self.file_monitor_job is not None:
            self.root.after_cancel(self.file_monitor_job)
            self.file_monitor_job = None

        if self.file_monitor_button:
            self.file_monitor_button.config(
                text="FILE INTEGRITY MONITOR",
                bg="#eeeeee"
            )

        self.write_output("[+] File Integrity Monitor stopped.")

    # ======================================
    # 6. SUSPICIOUS PROCESS DETECTOR
    # ======================================

    def suspicious_process_scan(self):
        """Flag process attributes that may deserve manual investigation."""
        self.start_scan("SUSPICIOUS PROCESS DETECTOR")
        self.write_output("[i] Heuristic review only: a flagged process is not proof of malware.")
        self.write_output("[i] No process will be terminated or modified.\n")

        flagged = []
        inspected = 0

        suspicious_locations = (
            "\\appdata\\local\\temp\\",
            "\\windows\\temp\\",
            "\\downloads\\"
        )

        try:
            for process in psutil.process_iter(
                ["pid", "name", "exe", "username", "memory_percent", "status"]
            ):
                try:
                    info = process.info
                    inspected += 1
                    name = info.get("name") or "Unknown"
                    exe = info.get("exe") or ""
                    reasons = []
                    normalized_path = exe.lower().replace("/", "\\")

                    if exe and any(location in normalized_path for location in suspicious_locations):
                        reasons.append("Executable launched from a temporary/download location")

                    if name.lower() in {"unknown", "temp.exe", "update.exe", "svchosts.exe"}:
                        reasons.append("Process name may imitate or obscure a legitimate process")

                    if exe and not os.path.exists(exe):
                        reasons.append("Executable path is unavailable or no longer exists")

                    if reasons:
                        flagged.append((info, reasons))

                except (
                    psutil.NoSuchProcess,
                    psutil.AccessDenied,
                    psutil.ZombieProcess
                ):
                    continue

            self.write_output(f"[+] Processes inspected: {inspected}")
            self.write_output(f"[!] Processes requiring review: {len(flagged)}\n")

            if not flagged:
                self.write_output("[OK] No processes matched the limited review rules.")
            else:
                for info, reasons in flagged:
                    self.write_output(f"PID: {info.get('pid', 'N/A')}")
                    self.write_output(f"Name: {info.get('name') or 'Unknown'}")
                    self.write_output(f"User: {info.get('username') or 'Unknown'}")
                    self.write_output(f"Executable: {info.get('exe') or 'Unavailable'}")
                    self.write_output(f"Memory: {info.get('memory_percent') or 0:.2f}%")
                    for reason in reasons:
                        self.write_output(f"  [REVIEW] {reason}")
                    self.write_output("-" * 65)

            self.write_output("\n[+] PROCESS REVIEW COMPLETED")
        except Exception as error:
            messagebox.showerror("Suspicious Process Detector", str(error))

    # ======================================
    # 7. LOCALHOST PORT SCANNER
    # ======================================

    def port_scan(self):
        """Check a small set of common TCP ports on this computer only."""
        self.start_scan("LOCALHOST PORT SCANNER")
        target = "127.0.0.1"
        common_ports = [
            20, 21, 22, 23, 25, 53, 80, 110, 135, 139,
            143, 443, 445, 3306, 3389, 5432, 5900, 6379,
            8000, 8080, 8443, 9000, 27017
        ]

        self.write_output(f"[+] Target: {target} (this computer only)")
        self.write_output("[i] Checking common TCP ports. No remote hosts are scanned.\n")
        open_ports = []

        for port in common_ports:
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                    sock.settimeout(0.20)
                    result = sock.connect_ex((target, port))
                    if result == 0:
                        try:
                            service = socket.getservbyport(port, "tcp")
                        except OSError:
                            service = "unknown"
                        open_ports.append((port, service))
            except OSError as error:
                self.write_output(f"[!] Could not check port {port}: {error}")

        if open_ports:
            self.write_output(f"[!] Open TCP ports found: {len(open_ports)}")
            for port, service in open_ports:
                self.write_output(f"OPEN  {port:<6} Service: {service}")
        else:
            self.write_output("[OK] No open ports found in the selected common-port list.")

        self.write_output("\n[i] Open ports may be required by legitimate applications.")
        self.write_output("[+] LOCALHOST PORT SCAN COMPLETED")

    # ======================================
    # 8. WINDOWS SECURITY LOGS ANALYZER
    # ======================================

    def security_logs_scan(self):
        """Read a limited number of recent Windows event log entries."""
        self.start_scan("WINDOWS SECURITY LOGS ANALYZER")

        if platform.system() != "Windows":
            self.write_output("[!] This analyzer currently supports Windows only.")
            return

        self.write_output("[i] Reading up to 10 recent events from each selected log.")
        self.write_output("[i] Security log access may require running PowerShell as Administrator.\n")

        for log_name in ("Security", "System", "Application"):
            self.write_output(f"\n===== {log_name.upper()} LOG =====")

            powershell_command = (
                f"Get-WinEvent -LogName '{log_name}' -MaxEvents 10 -ErrorAction Stop | "
                "Select-Object TimeCreated, Id, LevelDisplayName, ProviderName, "
                "Message | ConvertTo-Json -Compress"
            )

            try:
                result = subprocess.run(
                    [
                        "powershell.exe",
                        "-NoProfile",
                        "-Command",
                        powershell_command
                    ],
                    capture_output=True,
                    text=True,
                    timeout=25
                )

                if result.returncode != 0:
                    error_text = result.stderr.strip() or "Unable to read this event log."
                    self.write_output(f"[!] {error_text[:500]}")
                    continue

                raw_output = result.stdout.strip()
                if not raw_output:
                    self.write_output("[i] No events returned.")
                    continue

                events = json.loads(raw_output)
                if isinstance(events, dict):
                    events = [events]

                for event in events:
                    timestamp = event.get("TimeCreated") or "Unknown time"
                    event_id = event.get("Id", "N/A")
                    level = event.get("LevelDisplayName") or "Unknown"
                    provider = event.get("ProviderName") or "Unknown"
                    message = (event.get("Message") or "").replace("\r", " ").replace("\n", " ")
                    if len(message) > 350:
                        message = message[:350] + "..."

                    self.write_output(
                        f"Time: {timestamp} | Event ID: {event_id} | Level: {level}"
                    )
                    self.write_output(f"Source: {provider}")
                    self.write_output(f"Message: {message or 'No message available'}")
                    self.write_output("-" * 65)

            except subprocess.TimeoutExpired:
                self.write_output("[!] Query timed out for this log.")
            except json.JSONDecodeError:
                self.write_output("[!] Could not parse the event log response.")
            except Exception as error:
                self.write_output(f"[!] Could not read {log_name}: {error}")

        self.write_output("\n[+] WINDOWS EVENT LOG REVIEW COMPLETED")
        self.write_output("[i] Events provide context for investigation; they are not automatically malware verdicts.")

    # ======================================
    # 9. MALWARE SCANNER (MICROSOFT DEFENDER)
    # ======================================

    def malware_scan(self):
        """Run Microsoft Defender's custom scan on a user-selected path."""
        if platform.system() != "Windows":
            messagebox.showinfo(
                "Malware Scanner",
                "This scanner currently uses Microsoft Defender and supports Windows only."
            )
            return

        selected = messagebox.askyesnocancel(
            "Malware Scanner",
            "Choose Yes to scan a file, No to scan a folder, or Cancel to stop."
        )
        if selected is None:
            return

        target = (
            filedialog.askopenfilename(title="Select a file to scan")
            if selected
            else filedialog.askdirectory(title="Select a folder to scan")
        )
        if not target:
            return

        self.start_scan("MICROSOFT DEFENDER MALWARE SCANNER")
        self.write_output(f"[+] Target: {target}")
        self.write_output("[i] Starting a Microsoft Defender custom scan...")
        self.write_output("[i] Scan duration depends on target size.")

        # Use PowerShell's Defender cmdlet; do not treat a command response
        # as a clean bill of health if Defender is unavailable or disabled.
        ps_command = (
            "$ErrorActionPreference='Stop'; "
            f"Start-MpScan -ScanType CustomScan -ScanPath '{target.replace(chr(39), chr(39)*2)}'; "
            "Get-MpThreatDetection | "
            "Select-Object -First 10 ThreatName, ThreatID, InitialDetectionTime, "
            "Resources, ActionSuccess | ConvertTo-Json -Compress"
        )

        try:
            result = subprocess.run(
                ["powershell.exe", "-NoProfile", "-Command", ps_command],
                capture_output=True,
                text=True,
                timeout=900
            )

            if result.returncode != 0:
                self.write_output("[!] Microsoft Defender scan could not be completed.")
                self.write_output((result.stderr or result.stdout or "No details returned.")[:2000])
                self.write_output("[i] Check that Microsoft Defender is enabled and try running as Administrator.")
                return

            self.write_output("[+] Defender custom scan command completed.")
            raw = result.stdout.strip()
            if raw:
                try:
                    detections = json.loads(raw)
                    if isinstance(detections, dict):
                        detections = [detections]
                    if detections:
                        self.write_output(f"[!] Defender reported {len(detections)} recent detection record(s):")
                        for item in detections:
                            self.write_output(
                                f"Threat: {item.get('ThreatName', 'Unknown')} | "
                                f"ID: {item.get('ThreatID', 'N/A')} | "
                                f"Action successful: {item.get('ActionSuccess', 'Unknown')}"
                            )
                            self.write_output(f"Resources: {item.get('Resources', 'Unavailable')}")
                    else:
                        self.write_output("[i] No detection records were returned by this query.")
                except json.JSONDecodeError:
                    self.write_output(raw[:3000])
            else:
                self.write_output("[i] Defender returned no detection details.")
            self.write_output("[i] Review Windows Security > Virus & threat protection for the authoritative scan history.")
        except subprocess.TimeoutExpired:
            self.write_output("[!] Defender scan timed out in this application. Check Windows Security for scan status.")
        except Exception as error:
            messagebox.showerror("Malware Scanner Error", str(error))

    # ======================================
    # 10. WINDOWS STARTUP ANALYZER
    # ======================================

    def startup_analyzer(self):
        """List common Windows Run registry entries and Startup folder items."""
        self.start_scan("WINDOWS STARTUP ANALYZER")

        if platform.system() != "Windows":
            self.write_output("[!] Startup Analyzer currently supports Windows only.")
            return

        self.write_output("[i] Reviewing common startup locations.")
        self.write_output("[i] Entries are informational; an unfamiliar entry is not automatically malware.\n")

        try:
            import winreg
        except ImportError:
            self.write_output("[!] Windows registry access is unavailable on this platform.")
            return

        registry_locations = [
            (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", "HKCU Run"),
            (winreg.HKEY_LOCAL_MACHINE, r"Software\Microsoft\Windows\CurrentVersion\Run", "HKLM Run"),
            (winreg.HKEY_LOCAL_MACHINE, r"Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Run", "HKLM 32-bit Run")
        ]

        found = 0
        for hive, subkey, label in registry_locations:
            self.write_output(f"\n--- {label} ---")
            try:
                with winreg.OpenKey(hive, subkey) as key:
                    index = 0
                    while True:
                        try:
                            name, value, _ = winreg.EnumValue(key, index)
                            self.write_output(f"{name}: {value}")
                            found += 1
                            index += 1
                        except OSError:
                            break
            except FileNotFoundError:
                self.write_output("[i] Key not present.")
            except PermissionError:
                self.write_output("[!] Permission denied.")
            except OSError as error:
                self.write_output(f"[!] Could not read key: {error}")

        startup_dirs = [
            Path(os.environ.get("APPDATA", "")) / "Microsoft/Windows/Start Menu/Programs/Startup",
            Path(os.environ.get("PROGRAMDATA", "")) / "Microsoft/Windows/Start Menu/Programs/Startup"
        ]

        for folder in startup_dirs:
            self.write_output(f"\n--- Startup folder: {folder} ---")
            try:
                if folder.is_dir():
                    for item in folder.iterdir():
                        self.write_output(f"{item.name} | {item}")
                        found += 1
                else:
                    self.write_output("[i] Folder not found.")
            except PermissionError:
                self.write_output("[!] Permission denied.")

        self.write_output(f"\n[+] Startup entries listed: {found}")
        self.write_output("[i] Verify publisher, file path and digital signature before disabling anything.")

    # ======================================
    # 11. PHISHING ANALYZER
    # ======================================

    def phishing_analyzer(self):
        """Perform offline heuristic checks on a URL or pasted message."""
        value = simpledialog.askstring(
            "Phishing Analyzer",
            "Paste a URL or suspicious email/message text for offline analysis:",
            parent=self.root
        )
        if not value or not value.strip():
            return

        text_value = value.strip()
        lowered = text_value.lower()
        findings = []
        score = 0

        urls = re.findall(r"(?:https?://|www\.)[^\s<>'\"]+", text_value, flags=re.IGNORECASE)
        if not urls and re.search(r"\b[a-z0-9.-]+\.[a-z]{2,}\b", text_value, re.IGNORECASE):
            urls = re.findall(r"\b[a-z0-9.-]+\.[a-z]{2,}(?:/[^\s]*)?", text_value, flags=re.IGNORECASE)

        suspicious_terms = [
            "urgent", "verify your account", "account suspended", "password expires",
            "confirm your password", "wire transfer", "gift card", "payment failed",
            "limited time", "act now", "security alert", "click here"
        ]
        for term in suspicious_terms:
            if term in lowered:
                findings.append(f"Message contains pressure or credential/payment wording: '{term}'.")
                score += 1

        if re.search(r"\b(password|passcode| otp|one-time code|credit card|bank details)\b", lowered):
            findings.append("Message appears to request sensitive credentials or financial information.")
            score += 2

        if re.search(r"\b(bit\.ly|tinyurl\.com|t\.co|is\.gd|cutt\.ly)\b", lowered):
            findings.append("A known URL-shortening domain appears in the text.")
            score += 2

        for raw_url in urls:
            candidate = raw_url.rstrip(".,);]")
            parsed = urllib.parse.urlparse(
                candidate if "://" in candidate else "http://" + candidate
            )
            host = parsed.hostname or ""
            if parsed.scheme.lower() != "https":
                findings.append(f"URL does not use HTTPS: {candidate}")
                score += 1
            if "@" in parsed.netloc:
                findings.append(f"URL contains an @ symbol in its authority section: {candidate}")
                score += 2
            if host.startswith("xn--") or ".xn--" in host:
                findings.append(f"URL uses an internationalized/punycode hostname: {host}")
                score += 2
            if re.fullmatch(r"\d{1,3}(?:\.\d{1,3}){3}", host):
                findings.append(f"URL uses an IP address instead of a normal domain: {host}")
                score += 2
            if len(host) > 45:
                findings.append(f"Unusually long hostname: {host}")
                score += 1
            if host.count("-") >= 3:
                findings.append(f"Hostname contains several hyphens: {host}")
                score += 1

        self.start_scan("OFFLINE PHISHING HEURISTIC ANALYSIS")
        self.write_output("[i] No link was opened and no message was sent to an external service.")
        self.write_output(f"[+] URL-like strings found: {len(urls)}")
        self.write_output(f"[+] Heuristic indicator score: {score}")

        if findings:
            for finding in findings:
                self.write_output(f"[REVIEW] {finding}")
        else:
            self.write_output("[i] No configured warning patterns were detected.")

        if score >= 5:
            verdict = "HIGHER CONCERN — investigate carefully"
        elif score >= 2:
            verdict = "POTENTIAL RISK — verify independently"
        else:
            verdict = "FEW HEURISTIC FLAGS — not proof of safety"

        self.write_output(f"\nAssessment: {verdict}")
        self.write_output("[!] This is a basic offline heuristic, not a reputation lookup or a definitive phishing verdict.")
        self.write_output("[i] Do not enter credentials or open unexpected links while investigating.")

    # ======================================
    # 12. LOCAL AI-STYLE SECURITY ASSISTANT
    # ======================================

    def ai_security_assistant(self):
        """Provide local guided security explanations without external AI/API."""
        question = simpledialog.askstring(
            "AI Security Assistant",
            "Ask a cybersecurity question (e.g. 'What should I do about an unknown startup entry?'):",
            parent=self.root
        )
        if not question or not question.strip():
            return

        query = question.strip().lower()
        self.start_scan("LOCAL SECURITY ASSISTANT")
        self.write_output("[i] Local guidance mode. No external AI service or API key is connected.")
        self.write_output(f"\nQuestion: {question.strip()}\n")

        if any(word in query for word in ("phishing", "suspicious email", "fake email", "link")):
            advice = [
                "Do not click the link or open unexpected attachments.",
                "Verify the sender using a known, separate contact channel.",
                "Inspect the real destination domain; beware of look-alike spellings and shortened links.",
                "If credentials were entered, change them from the official site and enable MFA.",
                "Report the message through your organization's approved process."
            ]
        elif any(word in query for word in ("malware", "virus", "infected", "trojan")):
            advice = [
                "Disconnect the affected device from networks if active compromise is suspected.",
                "Run a full scan using Microsoft Defender or another trusted endpoint security product.",
                "Do not delete evidence or run unknown cleanup scripts.",
                "Record detection names, timestamps and affected file paths.",
                "Change important passwords from a known-clean device if account compromise is possible."
            ]
        elif any(word in query for word in ("process", "task manager", "cpu", "memory")):
            advice = [
                "Record the process name, PID, executable path, user and start time.",
                "Check whether the executable is digitally signed and from a trusted publisher.",
                "Compare the path and name with the legitimate software installation.",
                "Investigate unexpected network connections and persistence locations.",
                "Do not terminate system processes solely because their names are unfamiliar."
            ]
        elif any(word in query for word in ("usb", "flash drive", "removable")):
            advice = [
                "Do not open files automatically from an unknown USB device.",
                "Scan the device with updated endpoint protection before using its files.",
                "Check the device's origin and whether it is expected.",
                "Avoid enabling macros or running executable files from removable media.",
                "Use an organization's approved removable-media policy."
            ]
        elif any(word in query for word in ("port", "network", "connection", "firewall")):
            advice = [
                "Identify the application and process that owns the listening port.",
                "Confirm whether the service is required and properly configured.",
                "Restrict exposure with the host firewall and network segmentation.",
                "Do not expose administrative services to untrusted networks.",
                "Investigate unexpected remote connections using approved tools."
            ]
        elif any(word in query for word in ("log", "event", "event id", "windows")):
            advice = [
                "Correlate event IDs with timestamps, usernames, hostnames and source addresses.",
                "Look for repeated failures, unexpected privilege changes and new accounts.",
                "Compare events before and after the suspected incident.",
                "Preserve exported logs and avoid clearing event logs.",
                "Treat a single event as a lead, not a complete conclusion."
            ]
        else:
            advice = [
                "Define the asset, event and timeframe you are investigating.",
                "Collect relevant logs and preserve original evidence.",
                "Check changes to accounts, processes, startup entries and network connections.",
                "Use trusted security tools and verify findings with more than one source.",
                "Document what you observed, what you tested and what remains uncertain."
            ]

        for number, item in enumerate(advice, start=1):
            self.write_output(f"{number}. {item}")

        self.write_output("\n[i] This built-in assistant uses local topic rules. It is not a connected generative AI model.")
        self.write_output("[i] For live AI responses, a trusted model/API integration would need to be configured.")

    # ======================================
    # 13. USB DEPLOYMENT AND REPORT EXPORT
    # ======================================

    def usb_deployment_and_reports(self):
        """Create a portable project folder and text report on a selected drive."""
        destination = filedialog.askdirectory(
            title="Choose a destination folder or USB drive"
        )
        if not destination:
            return

        try:
            destination_path = Path(destination)
            package_dir = destination_path / "Thunder_SOC_Toolkit_Portable"
            package_dir.mkdir(parents=True, exist_ok=True)

            if getattr(sys, "frozen", False):
                app_copy = package_dir / "Thunder_SOC_Toolkit.exe"
                shutil.copy2(Path(sys.executable), app_copy)
                app_description = f"Application: {app_copy}"
            else:
                current_script = Path(__file__).resolve()
                script_copy = package_dir / "main.py"
                shutil.copy2(current_script, script_copy)
                app_description = f"Source application: {script_copy}"

            requirements = package_dir / "requirements.txt"
            requirements.write_text("psutil\n", encoding="utf-8")

            readme_text = (
                "THUNDER SOC TOOLKIT - PORTABLE PACKAGE\n"
                "=======================================\n\n"
                "Requirements:\n"
                "- Windows 10/11 recommended\n"
                "- If using the EXE build: no Python installation is required on the target PC.\n"
                "- If using source code: Python 3.10+ and psutil are required.\n\n"
                "Run the EXE by double-clicking Thunder_SOC_Toolkit.exe.\n\n"
                "Some modules require Windows features or Administrator permissions.\n"
                "The toolkit is for local defensive monitoring and investigation.\n"
            )
            (package_dir / "README.txt").write_text(readme_text, encoding="utf-8")

            report_text = self.output.get("1.0", tk.END).strip()
            if not report_text:
                report_text = "No analysis output was available when this report was generated."

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            report_path = package_dir / f"Thunder_SOC_Report_{timestamp}.txt"
            report_path.write_text(
                "THUNDER SOC TOOLKIT REPORT\n"
                f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
                + "=" * 60 + "\n\n"
                + report_text,
                encoding="utf-8"
            )

            self.start_scan("USB DEPLOYMENT AND REPORTS")
            self.write_output("[+] Portable package created successfully.")
            self.write_output(f"Package folder: {package_dir}")
            self.write_output(app_description)
            self.write_output(f"Requirements: {requirements}")
            self.write_output(f"Report: {report_path}")
            self.write_output("[i] Safely eject the USB drive before removing it.")
            if getattr(sys, "frozen", False):
                self.write_output("[+] Standalone EXE copied to the selected USB/folder.")
            else:
                self.write_output("[i] Source package copied. Build the standalone EXE with build_windows.bat first.")
        except Exception as error:
            messagebox.showerror("USB Deployment / Report Error", str(error))

    def show_exe_build_guide(self):
        messagebox.showinfo(
            "Portable EXE Build Guide",
            "To build the standalone Windows EXE, run build_windows.bat on a Windows development PC.\n\n"
            "The build PC needs Python and internet access to install PyInstaller.\n"
            "After a successful build, copy dist\\Thunder_SOC_Toolkit.exe to your USB drive.\n"
            "The target Windows PC does not need Python or pip.\n\n"
            "The EXE has not been built by this button. Use the supplied build script and test it on Windows."
        )

    def on_close(self):
        if self.usb_monitor_running:
            self.stop_usb_monitor()
        if self.file_monitor_running:
            self.stop_file_monitor()
        self.root.destroy()

    def usb_scan(self):

        self.start_scan("USB PORT ANALYZER")

        if platform.system() != "Windows":
            self.write_output("[!] USB analyzer currently supports Windows only.")
            return

        self.write_output("[+] DETECTING USB DEVICES")
        self.write_output("")

        try:

            devices = list(self.get_usb_devices().values())

            if not devices:
                self.write_output("[!] No USB devices detected.")
                return

            self.write_output(
                f"[+] USB DEVICES FOUND: {len(devices)}"
            )

            for index, device in enumerate(devices, start=1):

                name = device.get("Name") or "Unknown"
                manufacturer = device.get("Manufacturer") or "Unknown"
                device_id = device.get("PNPDeviceID") or "Unavailable"
                status = device.get("Status") or "Unknown"

                vid = re.search(
                    r"VID_([0-9A-F]{4})",
                    device_id,
                    re.IGNORECASE
                )

                pid = re.search(
                    r"PID_([0-9A-F]{4})",
                    device_id,
                    re.IGNORECASE
                )

                vendor_id = vid.group(1) if vid else "Unavailable"
                product_id = pid.group(1) if pid else "Unavailable"

                self.write_output(f"\nDEVICE #{index}")
                self.write_output(f"Name: {name}")
                self.write_output(f"Manufacturer: {manufacturer}")
                self.write_output(f"Vendor ID: {vendor_id}")
                self.write_output(f"Product ID: {product_id}")
                self.write_output(f"Status: {status}")
                self.write_output(f"Device ID: {device_id}")
                self.write_output("-" * 60)

            self.write_output("[+] USB ANALYSIS COMPLETED")

        except subprocess.TimeoutExpired:
            self.write_output("[!] USB detection timed out.")

        except json.JSONDecodeError:
            self.write_output("[!] Unable to read USB information.")

        except Exception as error:
            messagebox.showerror("USB Analyzer Error", str(error))



# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":

    root = tk.Tk()

    app = ThunderSOC(root)

    root.mainloop()
