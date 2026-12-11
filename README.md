# Thunder SOC Toolkit — Hybrid USB Edition

## What is included
- `main.py`: updated hybrid dashboard based on your uploaded v2(2) source.
- `requirements.txt`: Python dependency for running from source.
- `build_windows.bat`: builds a one-file Windows EXE using PyInstaller.

## Build the portable EXE
1. On your development Windows computer, place this folder somewhere writable.
2. Install Python 3.10 or newer if it is not already installed.
3. Double-click `build_windows.bat`.
4. The script installs PyInstaller and the project dependency on the BUILD computer.
5. When successful, find `dist\Thunder_SOC_Toolkit.exe`.
6. Copy that EXE to your USB drive.
7. On another Windows 10/11 computer, open the USB drive and double-click the EXE.

The target computer does not need Python, pip, or a separate psutil installation. PyInstaller bundles the Python runtime and required libraries. A one-file EXE extracts bundled runtime files into a temporary directory when it starts; this is not a Python installation.

## Important limitations
- This package contains a build script, not a prebuilt EXE. The EXE must be built on Windows. It has not been built or tested in this environment.
- USB insertion does not automatically launch the program. Open the USB drive and double-click the EXE; Windows commonly blocks USB autorun.
- Microsoft Defender scanning depends on Defender being installed, available, and enabled on the target PC.
- Some Windows event logs, device information, and system operations may require Administrator rights.
- SmartScreen or antivirus software may warn about unsigned or newly built executables. Only run software you built and trust.
- The toolkit is intended for systems you own or are authorized to assess.
- Port scanning remains limited to localhost in the supplied source.
- Phishing checks are offline heuristics, not live reputation checks.
- The built-in AI Security Assistant is rule-based and is not connected to a generative AI service.
- The USB and file monitors report device/file changes; they do not prove that a change is malicious.

## Existing modules retained
1. System Analyzer
2. Process Analyzer
3. Suspicious Process Detector
4. Network Analyzer
5. Port Scanner
6. USB Analyzer
7. USB Security Monitor
8. File Integrity Monitor
9. Malware Scanner (Microsoft Defender based)
10. Startup Analyzer
11. Phishing Analyzer (offline heuristic)
12. Event Log Analyzer
13. AI Security Assistant (local rule-based)
14. USB Deployment & Reports

## Validation status
- Python syntax compilation: performed when this package was generated.
- Existing module method presence: checked against the uploaded source.
- GUI interaction test: not performed here.
- Windows EXE build: not performed here; run `build_windows.bat` on Windows.
- Second-computer USB test: still required.
