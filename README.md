
readme_content = '''# AttentionTracker — Windows Metadata Activity Tracker

A lightweight, privacy-first Windows tracker that measures focused vs distracted time by monitoring the active window's process and title—no screenshots, no network calls, fully local.

---

## Why

Awareness drives behavior change. This tool provides clear, actionable analytics about how time is spent across apps and browser tabs, distinguishing deep work from distractions.

---

## Features

- ✅ **Real-time classification**: focused, distracted, neutral, unknown
- 🔒 **Privacy-first**: captures only metadata (process name, window title, PID)
- 🌐 **Browser-aware**: recognizes focused platforms (Coursera, Udemy, GitHub, docs) vs distractions (YouTube Shorts, Instagram)
- 📊 **CSV logs** for analysis and dashboards
- 📈 **Daily summaries** with focus ratio and productivity score
- ⚡ **Lightweight** and stable on Windows

---

## Tech Stack

- **Python 3.10+** on Windows
- **pywin32** (GetForegroundWindow, GetWindowText, GetWindowThreadProcessId)
- **psutil** for process info
- **pandas** for analytics

---

## How It Works

1. Polls the active window handle and reads the window title and owning process.
2. Applies simple, editable rules to classify the activity.
3. Logs each sample to CSV with timestamp and classification.
4. Analytics script aggregates logs into daily insights.

---

## Installation

### 1. Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
.\.\.venv\Scripts\\activate
```

### 2. Install dependencies:

```bash
pip install --upgrade pip setuptools wheel
pip install pywin32 psutil pandas
```

### 3. Verify modules:

```bash
python -c "import win32gui, win32process, psutil, pandas as pd; print('OK')"
```

---

## Repository Structure

```
.
├─ activity_tracker.py      # Main tracker (run first)
├─ activity_analytics.py    # Analytics generator (run after data is collected)
├─ README.md                # This file
└─ activity_log.csv         # Generated at runtime
```

---

## Quick Start

### 1. Start tracking:

```bash
python activity_tracker.py
```

**What it does:**
- Samples active window every 5 seconds (configurable)
- Writes to `activity_log.csv`
- Console shows live classification with emojis

### 2. Generate analytics (after some time has elapsed):

```bash
python activity_analytics.py
```

**What it generates:**
- Summary statistics, time breakdown, productivity score
- Hourly patterns
- Exports `daily_summary.csv`

---

## Configuration

Open `activity_tracker.py` and adjust:

### Sampling interval:

```python
SAMPLE_INTERVAL = 5  # seconds
```

### Focused applications:

```python
FOCUSED_APPS = {
    'pycharm64.exe', 'code.exe', 'devenv.exe', 'idea64.exe',
    'notepad++.exe', 'sublime_text.exe',
    'cmd.exe', 'powershell.exe', 'windowsterminal.exe',
    'excel.exe', 'winword.exe', 'powerpnt.exe',
    'notion.exe', 'obsidian.exe', 'onenote.exe',
    'tableau.exe', 'powerbi.exe'
}
```

### Focused keywords (window titles):

```python
FOCUSED_KEYWORDS = [
    'documentation', 'tutorial', 'learning', 'course',
    'stackoverflow', 'github', 'gitlab', 'jupyter',
    'vs code', 'visual studio', 'pycharm', 'intellij',
    'microsoft learn', 'coursera', 'udemy', 'leetcode'
]
```

### Distracted keywords (window titles):

```python
DISTRACTED_KEYWORDS = [
    'youtube', 'youtube shorts', 'youtube music',
    'instagram', 'facebook', 'twitter', 'tiktok',
    'reddit - popular', 'netflix', 'prime video', 'hotstar',
    'whatsapp web', 'telegram web', 'snapchat',
    'movie', 'song', 'music', 'trailer'
]
```

### Browser processes (handled by title keywords):

```python
DISTRACTED_APPS = {'msedge.exe', 'chrome.exe', 'firefox.exe', 'brave.exe'}
```

**Classification logic for browsers:**
- If title matches focused keywords → **focused**
- If title matches distracted keywords → **distracted**
- Otherwise → **neutral**

---

## Example Console Output

```
[14:30:15] 🟢 FOCUSED      | code.exe              | main.py - Visual Studio Code
[14:30:20] 🟢 FOCUSED      | chrome.exe            | Coursera | Deep Learning
[14:30:25] 🔴 DISTRACTED   | brave.exe             | YouTube - Music Video
[14:30:30] ⚪ NEUTRAL      | explorer.exe          | Documents
```

**Legend:**
- 🟢 **FOCUSED** — Coding, documentation, learning
- 🔴 **DISTRACTED** — Social media, entertainment
- ⚪ **NEUTRAL** — Other activities
- ⚫ **UNKNOWN** — Unable to classify

---

## Analytics Preview

- Classification distribution with bars
- Time spent per state (hours/minutes/seconds)
- **Productivity score** = focus% − distraction%
- Top apps by samples
- Hourly pattern breakdown
- `daily_summary.csv` export

---

## Running in Background

### Use `pythonw` (no console):

```batch
@echo off
pythonw activity_tracker.py
```

### Auto-start on login:

1. Press `Win + R` → type `shell:startup` → press Enter
2. Add a shortcut to the batch file in this folder

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError: win32gui` | Run: `pip install pywin32` |
| AccessDenied for some PIDs | Expected for system processes; script handles it and logs "Unknown" |
| Browser misclassification | Add domain/title cues to `FOCUSED_KEYWORDS` or `DISTRACTED_KEYWORDS` |
| Unicode in titles | Files are opened with UTF-8; if needed, adjust encoding |

---

## Roadmap

- [ ] Per-user rule profiles and domain whitelists
- [ ] URL enrichment via browser extension for precise domain detection
- [ ] Weekly reports, alerts, and streaks
- [ ] Optional ML model over labeled data
- [ ] Cross-platform support (Linux, macOS)

---

## Privacy

- ✅ No screenshots; only window/process metadata
- ✅ No network calls; data stays local
- ✅ CSV logs can be deleted anytime

---

## Contributing

Issues and PRs are welcome. 

**Ideas for contribution:**
- Chrome/Edge extension for URL tracking
- Web dashboard for real-time visualization
- ML-based classification
- Packaging as an installer

---

## License

**MIT License.** Use freely for personal or commercial projects.

---

## Contact

Open to discussing design trade-offs and extending this into a production-grade focus analytics tool.

**Suitable roles:** ML/AI Engineering, Full‑stack, Platform Engineering.

---

## Screenshots

### Console Output
![Console Output](https://via.placeholder.com/800x400.png?text=Console+Output+Example)

### Analytics Report
![Analytics](https://via.placeholder.com/800x400.png?text=Analytics+Report+Example)

---

**⭐ Star this repo if you find it useful!**
'''

# Save to file
with open('README.md', 'w', encoding='utf-8') as f:
    f.write(readme_content)

print("✅ README.md file created successfully!")
print("\n📁 File saved as: README.md")
print("\n✨ This file is ready to upload to GitHub")
print("   Copy the contents or upload the file directly.")