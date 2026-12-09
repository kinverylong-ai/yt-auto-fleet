#!/usr/bin/env python3
"""
trigger_slot.py — CLI tool to dispatch any slot or workflow on GitHub Actions.
"""
import argparse
import subprocess
import sys

SLOT_MAP = {
    "01": ("your-org/yt-auto-ch4", "generate_short.yml", "Ch4 Short #1 (00:00 UTC / 05:30 IST)"),
    "02": ("your-org/yt-auto-ch3", "generate_short.yml", "Ch3 Short #1 (01:30 UTC / 07:00 IST)"),
    "03": ("your-org/yt-auto-ch5", "generate_short.yml", "Ch5 Short #1 (03:00 UTC / 08:30 IST)"),
    "04": ("your-org/yt-auto-ch1",     "generate_short.yml", "Ch1 Short #1 (04:30 UTC / 10:00 IST)"),
    "05": ("your-org/yt-auto-ch2", "generate_short.yml", "Ch2 Short #1 (06:00 UTC / 11:30 IST)"),
    "06": ("your-org/yt-auto-ch4", "generate_short.yml", "Ch4 Short #2 (07:30 UTC / 13:00 IST)"),
    "07": ("auto",                    "generate_long.yml",  "Weekly Long Video (09:00 UTC / 14:30 IST)"),
    "08": ("your-org/yt-auto-ch5", "generate_short.yml", "Ch5 Short #2 (10:30 UTC / 16:00 IST)"),
    "09": ("your-org/yt-auto-ch1",     "generate_short.yml", "Ch1 Short #2 (12:00 UTC / 17:30 IST)"),
    "10": ("your-org/yt-auto-ch2", "generate_short.yml", "Ch2 Short #2 (13:30 UTC / 19:00 IST)"),
    "11": ("your-org/yt-auto-ch3", "generate_short.yml", "Ch3 Short #2 (15:00 UTC / 20:30 IST)"),
    "12": ("your-org/yt-auto-ch4", "generate_short.yml", "Ch4 Short #3 (16:30 UTC / 22:00 IST)"),
    "13": ("your-org/yt-auto-ch5", "generate_short.yml", "Ch5 Short #3 (18:00 UTC / 23:30 IST)"),
    "14": ("your-org/yt-auto-ch3", "generate_short.yml", "Ch3 Short #3 (19:30 UTC / 01:00 IST)"),
    "15": ("your-org/yt-auto-ch1",     "generate_short.yml", "Ch1 Short #3 (21:00 UTC / 02:30 IST)"),
    "16": ("your-org/yt-auto-ch2", "generate_short.yml", "Ch2 Short #3 (22:30 UTC / 04:00 IST)"),
}

CHANNEL_MAP = {
    "1": "your-org/yt-auto-ch1",
    "2": "your-org/yt-auto-ch2",
    "3": "your-org/yt-auto-ch3",
    "4": "your-org/yt-auto-ch4",
    "5": "your-org/yt-auto-ch5",
}


def dispatch(repo: str, workflow: str = "generate_short.yml", ref: str = "main"):
    print(f"🚀 Dispatching {workflow} on {repo} (ref: {ref})...")
    cmd = ["gh", "workflow", "run", workflow, "--repo", repo, "--ref", ref]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode == 0:
        print(f"✅ SUCCESS: Triggered {workflow} on {repo}")
    else:
        print(f"❌ ERROR: Failed to trigger {workflow} on {repo}: {res.stderr.strip()}")
    return res.returncode == 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Trigger YouTube fleet workflow on GitHub Actions.")
    parser.add_argument("--slot", type=str, help="Slot number (01-16)")
    parser.add_argument("--channel", type=str, help="Channel number (1-5)")
    parser.add_argument("--long", action="store_true", help="Trigger long-form video instead of short")
    parser.add_argument("--ref", type=str, default="main", help="Git ref/branch to run (default: main)")
    args = parser.parse_args()

    if args.slot:
        slot_key = args.slot.zfill(2)
        if slot_key not in SLOT_MAP:
            print(f"Invalid slot {args.slot}. Choose 01-16.")
            sys.exit(1)
        repo, wf, desc = SLOT_MAP[slot_key]
        print(f"Slot {slot_key}: {desc}")
        dispatch(repo, wf, ref=args.ref)
    elif args.channel:
        if args.channel not in CHANNEL_MAP:
            print(f"Invalid channel {args.channel}. Choose 1-5.")
            sys.exit(1)
        repo = CHANNEL_MAP[args.channel]
        wf = "generate_long.yml" if args.long else "generate_short.yml"
        dispatch(repo, wf, ref=args.ref)
    else:
        print("Specify --slot (01-16) or --channel (1-5)")
        sys.exit(1)
