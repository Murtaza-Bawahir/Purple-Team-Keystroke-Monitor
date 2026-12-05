# Purple-Team-Keystroke-Monitor

A Linux endpoint security lab built in Python that pairs a user-space keyboard event simulation (`pynput`) with a real-time Blue Team process-inspection agent (`psutil`) to demonstrate how keystroke hooks operate and how endpoint defenders detect them.

> **Disclaimer:** This project was developed strictly for educational cybersecurity research and authorized lab testing. Never deploy keystroke monitoring software on any system without explicit written authorization.

## Project Overview

1. **Isolated Lab Setup:** Built inside a dedicated Python virtual environment (`venv`) on Kali Linux to contain dependencies and test logs.
2. **Input Hook Simulation (`keylogger.py`):** Demonstrates user-space X11 keyboard event listening via `pynput`, logging standard characters, formatting special keys (`Space`, `Enter`, `Tab`), recording session timestamps, and providing a clean `Esc` exit trigger.
3. **Blue Team Endpoint Detector (`detector.py`):** Scans active Linux processes (`/proc`) via `psutil` to detect unauthorized input-hooking activity across three indicators:
   * **Loaded Memory Libraries:** Flags running processes loading input-hooking modules (`pynput`, `evdev`, `Xlib`, `keyboard`, `pyxhook`).
   * **Hardware Device Handles:** Checks open file descriptors for direct access to `/dev/input/event*` nodes.
   * **Command-Line Inspection:** Scans execution arguments for suspicious keylogging or listener keywords.

## Tech Stack

* **Language:** Python 3
* **Libraries:** `pynput` (X11 input event monitoring), `psutil` (process & memory inspection)
* **Environment:** Kali Linux (X11 display session)


## Installation & Usage

```bash
# 1. Clone the repository
git clone [https://github.com/Murtaza-Bawahir/Purple-Team-Keystroke-Monitor.git](https://github.com/Murtaza-Bawahir/Purple-Team-Keystroke-Monitor.git)
cd Purple-Team-Keystroke-Monitor

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
