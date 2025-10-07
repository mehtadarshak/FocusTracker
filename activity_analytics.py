
"""
Activity Analytics Generator
Processes activity_log.csv to generate focus vs distraction insights
"""

import csv
import pandas as pd
from datetime import datetime, timedelta
from collections import defaultdict
import os

LOG_FILE = "activity_log.csv"

def load_activity_data():
    """Load activity log into pandas DataFrame."""
    if not os.path.exists(LOG_FILE):
        print(f"❌ Error: {LOG_FILE} not found!")
        print("Run activity_tracker.py first to collect data.")
        return None

    try:
        df = pd.read_csv(LOG_FILE)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return None


def generate_summary_stats(df):
    """Generate overall summary statistics."""
    print("=" * 80)
    print("ACTIVITY SUMMARY")
    print("=" * 80)

    # Time range
    start_time = df['timestamp'].min()
    end_time = df['timestamp'].max()
    duration = end_time - start_time

    print(f"
📅 Tracking Period:")
    print(f"   Start: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"   End:   {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"   Duration: {duration}")

    # Total samples
    total_samples = len(df)
    print(f"
📊 Total Samples: {total_samples}")

    # Classification breakdown
    print(f"
🎯 Activity Classification:")
    classification_counts = df['classification'].value_counts()

    for classification, count in classification_counts.items():
        percentage = (count / total_samples) * 100
        bar_length = int(percentage / 2)  # Scale to 50 chars max
        bar = '█' * bar_length

        emoji = {'focused': '🟢', 'distracted': '🔴', 
                'neutral': '⚪', 'unknown': '⚫'}.get(classification, '⚫')

        print(f"   {emoji} {classification.upper():12} : {count:5} samples "
              f"({percentage:5.1f}%) {bar}")

    return classification_counts


def generate_time_breakdown(df, sample_interval=5):
    """Calculate time spent in each state (assuming 5-second intervals)."""
    print(f"
⏱️  Time Breakdown (assuming {sample_interval}s sampling):")

    classification_counts = df['classification'].value_counts()

    for classification, count in classification_counts.items():
        seconds = count * sample_interval
        hours = seconds / 3600
        minutes = (seconds % 3600) / 60

        emoji = {'focused': '🟢', 'distracted': '🔴', 
                'neutral': '⚪', 'unknown': '⚫'}.get(classification, '⚫')

        print(f"   {emoji} {classification.upper():12} : "
              f"{int(hours):2}h {int(minutes):2}m ({seconds:5} seconds)")


def generate_top_applications(df):
    """Show top applications by time spent."""
    print(f"
🏆 Top Applications:")

    app_counts = df['process_name'].value_counts().head(10)

    for idx, (app, count) in enumerate(app_counts.items(), 1):
        print(f"   {idx:2}. {app:30} : {count:4} samples")


def generate_productivity_score(df):
    """Calculate a simple productivity score."""
    print(f"
💯 Productivity Metrics:")

    total = len(df)
    focused = len(df[df['classification'] == 'focused'])
    distracted = len(df[df['classification'] == 'distracted'])

    if total > 0:
        focus_ratio = (focused / total) * 100
        distraction_ratio = (distracted / total) * 100

        # Simple productivity score: focused% - distracted%
        productivity_score = focus_ratio - distraction_ratio

        print(f"   Focus Ratio:       {focus_ratio:.1f}%")
        print(f"   Distraction Ratio: {distraction_ratio:.1f}%")
        print(f"   Productivity Score: {productivity_score:+.1f}")

        if productivity_score > 50:
            print(f"   Status: 🌟 Excellent! Highly productive session")
        elif productivity_score > 20:
            print(f"   Status: ✅ Good! More focused than distracted")
        elif productivity_score > 0:
            print(f"   Status: ⚠️  Fair - Room for improvement")
        else:
            print(f"   Status: ❌ Poor - More distractions than focus")


def generate_hourly_breakdown(df):
    """Show activity breakdown by hour of day."""
    print(f"
🕐 Hourly Activity Pattern:")

    df['hour'] = df['timestamp'].dt.hour
    hourly_focused = df[df['classification'] == 'focused'].groupby('hour').size()
    hourly_distracted = df[df['classification'] == 'distracted'].groupby('hour').size()

    hours = sorted(set(df['hour']))

    for hour in hours:
        focused_count = hourly_focused.get(hour, 0)
        distracted_count = hourly_distracted.get(hour, 0)
        total_count = len(df[df['hour'] == hour])

        focus_bar = '🟢' * int(focused_count / 5)
        distract_bar = '🔴' * int(distracted_count / 5)

        print(f"   {hour:02d}:00 - {hour:02d}:59 | "
              f"Focus: {focused_count:3} {focus_bar:20} | "
              f"Distract: {distracted_count:3} {distract_bar}")


def export_daily_summary(df):
    """Export a daily summary CSV."""
    df['date'] = df['timestamp'].dt.date

    daily_summary = []

    for date in df['date'].unique():
        day_data = df[df['date'] == date]

        summary = {
            'date': date,
            'total_samples': len(day_data),
            'focused': len(day_data[day_data['classification'] == 'focused']),
            'distracted': len(day_data[day_data['classification'] == 'distracted']),
            'neutral': len(day_data[day_data['classification'] == 'neutral']),
            'unknown': len(day_data[day_data['classification'] == 'unknown']),
        }

        if summary['total_samples'] > 0:
            summary['focus_percentage'] = (summary['focused'] / summary['total_samples']) * 100
            summary['productivity_score'] = summary['focus_percentage'] - (
                summary['distracted'] / summary['total_samples'] * 100)

        daily_summary.append(summary)

    summary_df = pd.DataFrame(daily_summary)
    summary_df.to_csv('daily_summary.csv', index=False)
    print(f"
💾 Exported: daily_summary.csv")


def main():
    """Main analytics function."""
    print()
    df = load_activity_data()

    if df is None:
        return

    # Generate all analytics
    generate_summary_stats(df)
    generate_time_breakdown(df)
    generate_productivity_score(df)
    generate_top_applications(df)
    generate_hourly_breakdown(df)
    export_daily_summary(df)

    print("
" + "=" * 80)
    print("Analysis complete!")
    print("=" * 80)


if __name__ == "__main__":
    main()
