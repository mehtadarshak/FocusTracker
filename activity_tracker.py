
"""
Windows Activity Tracker - Metadata Approach
Tracks active window and process to classify focused vs distracted work
"""

import win32gui
import win32process
import psutil
import time
import csv
from datetime import datetime
import os

# ============= CONFIGURATION =============
SAMPLE_INTERVAL = 5  # seconds between samples
LOG_FILE = "activity_log.csv"

# Classification rules
FOCUSED_APPS = {
    'pycharm64.exe', 'code.exe', 'devenv.exe', 'idea64.exe',  # IDEs
    'notepad++.exe', 'sublime_text.exe', 'atom.exe',  # Editors
    'cmd.exe', 'powershell.exe', 'windowsterminal.exe',  # Terminals
    'excel.exe', 'winword.exe', 'powerpnt.exe',  # Office
    'tableau.exe', 'powerbi.exe',  # BI Tools
    'notion.exe', 'obsidian.exe', 'onenote.exe',  # Note-taking
}

FOCUSED_KEYWORDS = [
    'documentation', 'tutorial', 'learning', 'course',
    'stackoverflow', 'github', 'gitlab', 'jupyter',
    'vs code', 'visual studio', 'pycharm', 'intellij',
    'microsoft learn', 'coursera', 'udemy', 'leetcode'
]

DISTRACTED_APPS = {
    'msedge.exe', 'chrome.exe', 'firefox.exe',  # Browsers (need URL check)
}

DISTRACTED_KEYWORDS = [
    'youtube shorts', 'instagram', 'facebook', 'twitter', 'tiktok',
    'reddit - popular', 'netflix', 'prime video', 'hotstar',
    'whatsapp web', 'telegram web', 'snapchat',
    'movie', 'song', 'game', 'gaming',
    'instagram', 'facebook', 'twitter', 'tiktok',
    'reddit - popular', 'netflix', 'prime video', 'hotstar',
    'whatsapp web', 'telegram web', 'snapchat','spotify','hulu','disney+',
    'pinterest','tumblr','9gag','bilibili','dailymotion',
    'twitch','vimeo','quora','medium','buzzfeed','imdb', 'rottentomatoes',
    'flipkart','amazon shopping','ebay','aliexpress','etsy',
    'craigslist','wish','shopify','walmart',
    'lyrics','karaoke','guitar','piano','drum','music video',
    'recipe','cooking','food blog','travel blog','vacation','holiday',
    'fashion','makeup','beauty','fitness','workout','yoga','meditation',
    'sports news','live score','cricket','football','nba','nfl','mlb',
    'hockey','tennis','golf','esports','fifa','olympics',
    'weather','news','politics','celebrity gossip','movie reviews'
    'trailer', 'memes', 'funny videos', 'comedy show',
    'shopping', 'sale', 'discount', 'coupon', 'deal',
    'travel', 'flight', 'hotel', 'booking', 'vacation',
    'sports', 'live score', 'match', 'tournament', 'highlights',
    'food', 'recipe', 'restaurant', 'cooking', 'menu'
]

# ============= CORE FUNCTIONS =============

def get_active_window_info():
    """
    Get information about the currently active window.
    Returns: dict with process_name, window_title, pid, state
    """
    try:
        # Get foreground window handle
        hwnd = win32gui.GetForegroundWindow()
        
        # Handle NULL window (can happen during window switching)
        if hwnd == 0:
            return None
            
        # Get window title
        window_title = win32gui.GetWindowText(hwnd)
        
        # Get process ID
        _, pid = win32process.GetWindowThreadProcessId(hwnd)
        
        # Get process name using psutil
        try:
            process = psutil.Process(pid)
            process_name = process.name()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            process_name = "Unknown"
            
        return {
            'process_name': process_name,
            'window_title': window_title,
            'pid': pid,
            'hwnd': hwnd
        }
        
    except Exception as e:
        print(f"Error getting window info: {e}")
        return None


def classify_activity(window_info):
    """
    Classify activity as 'focused', 'distracted', or 'neutral'
    based on process name and window title.
    """
    if not window_info:
        return 'unknown'
    
    process_name = window_info['process_name'].lower()
    window_title = window_info['window_title'].lower()
    
    # Check if it's a focused application (non-browser)
    if process_name in {app.lower() for app in FOCUSED_APPS}:
        return 'focused'

    # Check if process is a browser
    if process_name in {app.lower() for app in DISTRACTED_APPS}:
        # For browsers, inspect window title for focus or distraction keywords
        if any(keyword in window_title for keyword in FOCUSED_KEYWORDS):
            return 'focused'
        if any(keyword in window_title for keyword in DISTRACTED_KEYWORDS):
            return 'distracted'
        # If none matched, consider neutral
        return 'neutral'

    # Check for focused keywords in window title (non-browser)
    if any(keyword in window_title for keyword in FOCUSED_KEYWORDS):
        return 'focused'

    # Check for distracted keywords in window title (non-browser)
    if any(keyword in window_title for keyword in DISTRACTED_KEYWORDS):
        return 'distracted'

    # Default fallback
    return 'neutral'



def initialize_log_file():
    """Create CSV file with headers if it doesn't exist."""
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([
                'timestamp', 'process_name', 'window_title', 
                'pid', 'state', 'classification'
            ])
        print(f"Created log file: {LOG_FILE}")


def log_activity(window_info, classification):
    """Append activity record to CSV log."""
    try:
        with open(LOG_FILE, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            if window_info:
                writer.writerow([
                    timestamp,
                    window_info['process_name'],
                    window_info['window_title'],
                    window_info['pid'],
                    'active',
                    classification
                ])
            else:
                writer.writerow([
                    timestamp, '', '', '', 'no_window', 'unknown'
                ])
                
    except Exception as e:
        print(f"Error logging activity: {e}")


def print_status(window_info, classification):
    """Print current activity status to console."""
    timestamp = datetime.now().strftime('%H:%M:%S')
    
    if window_info:
        state_emoji = {
            'focused': '🟢',
            'distracted': '🔴',
            'neutral': '⚪',
            'unknown': '⚫'
        }
        
        emoji = state_emoji.get(classification, '⚫')
        print(f"[{timestamp}] {emoji} {classification.upper():12} | "
              f"{window_info['process_name']:20} | {window_info['window_title'][:50]}")
    else:
        print(f"[{timestamp}] ⚫ UNKNOWN      | No active window")


# ============= MAIN TRACKING LOOP =============

def main():
    """Main tracking loop."""
    print("=" * 80)
    print("Windows Activity Tracker - Metadata Approach")
    print("=" * 80)
    print(f"Sample Interval: {SAMPLE_INTERVAL} seconds")
    print(f"Log File: {LOG_FILE}")
    print("Classification Legend:")
    print("  🟢 FOCUSED     - Coding, documentation, learning")
    print("  🔴 DISTRACTED  - Social media, entertainment")
    print("  ⚪ NEUTRAL     - Other activities")
    print("  ⚫ UNKNOWN     - Unable to classify")
    print("Press Ctrl+C to stop tracking")
    print("=" * 80)
    print()
    
    # Initialize log file
    initialize_log_file()
    
    try:
        while True:
            # Get current window info
            window_info = get_active_window_info()
            
            # Classify the activity
            classification = classify_activity(window_info)
            
            # Log to file
            log_activity(window_info, classification)
            
            # Print status
            print_status(window_info, classification)
            
            # Wait for next sample
            time.sleep(SAMPLE_INTERVAL)
            
    except KeyboardInterrupt:
        print(" " + "=" * 80)
        print("Tracking stopped by user")
        print(f"Logs saved to: {LOG_FILE}")
        print("=" * 80)


if __name__ == "__main__":
    main()
