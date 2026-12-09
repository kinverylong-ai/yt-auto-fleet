<div align="center">

# ⚡ YT Auto Fleet

**Autonomous Multi-Channel YouTube Automation Fleet Orchestrator on GitHub Actions**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tech Stack](https://img.shields.io/badge/Stack-GitHub%20Actions-CI%2FCD-2088FF.svg)](#-architecture)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](#-contributing)
[![Maintained](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](#)
[![GitHub Stars](https://img.shields.io/github/stars/kinverylong-ai/yt-auto-fleet?style=social)](https://github.com/kinverylong-ai/yt-auto-fleet)

<p align="center">
  <a href="#-overview">Overview</a> •
  <a href="#-architecture">Architecture</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-playbook--specifications">Playbook</a> •
  <a href="#-contributing">Contributing</a> •
  <a href="#-license">License</a>
</p>

`youtube-automation` • `github-actions` • `cloud-rendering` • `content-automation` • `multimodal-ai` • `video-fleet` • `gemini-api` • `ffmpeg`

---

</div>

## 📌 Overview

**YT Auto Fleet** is a battle-tested, production-grade intelligence skill and automation playbook engineered for modern development teams and autonomous AI coding agents (Claude Code, Cursor, Antigravity, Gemini CLI, Windsurf).

Autonomous multi-channel YouTube automation fleet orchestrator on GitHub Actions with Gemini Multimodal AI judging & FFmpeg quality gates.

---

## 🏛 Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                 YT-AUTO-FLEET CLOUD ORCHESTRATION ARCHITECTURE              │
├─────────────────────┬───────────────────────────┬───────────────────────────┤
│ 1. 24/7 GHA Matrix  │ 2. Multimodal AI Judge    │ 3. Production Delivery    │
│ 16 slot schedule    │ Gemini 1.5 Pro QA (>=85)  │ Automated YouTube upload  │
│ 100% cloud execution│ Black-screen detection    │ Telegram telemetry alerts │
└─────────────────────┴───────────────────────────┴───────────────────────────┘
```

---

## ⚡ Quick Start

### Installation for AI Coding Agents

#### Option A: Claude Code / Antigravity CLI
Clone or install directly into your skills directory:
```bash
mkdir -p ~/.agents/skills/yt-auto-fleet
curl -sSL https://raw.githubusercontent.com/kinverylong-ai/yt-auto-fleet/main/SKILL.md -o ~/.agents/skills/yt-auto-fleet/SKILL.md
```

#### Option B: Standalone Git Clone
```bash
git clone https://github.com/kinverylong-ai/yt-auto-fleet.git
cd yt-auto-fleet
```

---

## 📖 Playbook & Specifications

# 🎬 yt-auto-fleet — YouTube Automation Fleet Master Skill

## 1. The Cardinal Rule: 100% GHA Cloud Execution Only

> [!CRITICAL]
> **NO LOCAL SCHEDULING OR RENDERING**:
> The YouTube automation fleet runs **strictly and exclusively in the cloud on GitHub Actions (GHA)** runners (`ubuntu-latest`).
> - **NEVER** run `python run_generate.py` on the local Android/Termux device.
> - **NEVER** install or run background cron jobs, `daemon.py`, or `yt-auto-cron` locally.
> - Local mobile/Termux environments sleep, freeze, and get killed by Android battery optimizations. GitHub Actions runs 24/7 in Microsoft Azure/GitHub cloud without interruptions.

---

## 2. Multi-Channel Fleet Matrix

The automation fleet spans 5 specialized YouTube channels across 5 GitHub repositories:

| Channel | Repository | Niche & Focus | Daily Slots (UTC) | Daily Slots (IST) |
| :--- | :--- | :--- | :--- | :--- |
| **Ch 1** | `your-org/yt-auto-ch1` | **Science & Frontier Tech** | `04:30`, `12:00`, `21:00` | 10:00 AM, 05:30 PM, 02:30 AM |
| **Ch 2** | `your-org/yt-auto-ch2` | **Nature & Extreme Biology** | `06:00`, `13:30`, `22:30` | 11:30 AM, 07:00 PM, 04:00 AM |
| **Ch 3** | `your-org/yt-auto-ch3` | **Tactical Warfare & History** | `01:30`, `15:00`, `19:30` | 07:00 AM, 08:30 PM, 01:00 AM |
| **Ch 4** | `your-org/yt-auto-ch4` | **Mysteries & Anomalies** | `00:00`, `07:30`, `16:30` | 05:30 AM, 01:00 PM, 10:00 PM |
| **Ch 5** | `your-org/yt-auto-ch5` | **Megaprojects & Engineering**| `03:00`, `10:30`, `18:00` | 08:30 AM, 04:00 PM, 11:30 PM |

### Weekly Long-Form Video Rotation (Slot 07: 09:00 UTC / 14:30 IST):
- **Monday**: Ch 1 (`yt-auto`)
- **Tuesday**: Ch 2 (`yt-auto-ch2`)
- **Wednesday**: Ch 5 (`yt-auto-ch5`)
- **Thursday**: Ch 3 (`yt-auto-ch3`)
- **Friday**: Ch 4 (`yt-auto-ch4`)

---

## 3. Native GHA Cloud Scheduling (`schedule:`)

All scheduling is embedded directly inside `.github/workflows/generate_short.yml` and `.github/workflows/generate_long.yml` in each repository:

```yaml
name: Generate Short Video

on:
  workflow_dispatch:
  schedule:
    - cron: '<M> <H> * * *'
```

Every slot has at least **1.5 hours of separation** across the fleet to avoid runner contention and API quota choke.

---

## 4. Operational CLI Tools

This skill equips agents with pre-built helper CLIs:

### 1. Audit Fleet Health & Today's Schedule
Inspect all 5 channels, check completed vs missed slots, verify local device is clean:
```bash
python3 /root/.agents/skills/yt-auto-fleet/scripts/audit_fleet.py
```
To automatically dispatch any missed slots on GHA:
```bash
python3 /root/.agents/skills/yt-auto-fleet/scripts/audit_fleet.py --dispatch-missed
```

### 2. Trigger Any Slot or Channel on GHA
Dispatch a specific slot (01-16) or channel (1-5):
```bash
# Trigger by slot number
python3 /root/.agents/skills/yt-auto-fleet/scripts/trigger_slot.py --slot 04

# Trigger by channel number
python3 /root/.agents/skills/yt-auto-fleet/scripts/trigger_slot.py --channel 1

# Trigger long-form video
python3 /root/.agents/skills/yt-auto-fleet/scripts/trigger_slot.py --channel 1 --long
```

### 3. Direct GitHub Actions Inspection
```bash
# List latest runs on any channel
gh run list --repo your-org/yt-auto-ch1 --limit 3

# View logs for a run
gh run view <RUN_ID> --repo your-org/yt-auto-ch1 --log
```

---

## 5. Quality Assurance Gates (MANDATORY)

Never bypass quality gates during automated runs:

1. **FFmpeg Black Frame Detection**:
   - Filter: `blackdetect=d=0.8:pix_th=0.10`
   - If dead frames > 0.8s exist, video upload is aborted immediately.
2. **Gemini Multimodal Judge AI** (`pipeline/judge.py`):
   - Threshold: **≥ 85/100**
   - Automatically retries up to 6 times with newly discovered topics if score < 85.
   - Key cooldowns handled via shared key pool (`_shared_pool.get_available_key()`).
3. **Synthetic Media Policy Compliance**:
   - Mandates YouTube's `containsSyntheticMedia: True` disclosure flag on all uploads.

---

## 6. Audio Engineering & BGM Standards

- **Baseline Music Volume**: `volume=0.25` in `pipeline/phase7_assemble.py` (~ -12dB baseline).
- **SFX Level**: `volume=0.26`
- **Dynamic Sidechain Ducking**: `sidechaincompress=threshold=0.08:ratio=3.5:attack=25:release=250` (music dips smoothly by ~5dB during speech, swells during pauses).
- **Topic Music Matcher** (`pipeline/phase6_music.py`): 30 curated CC-BY studio tracks dynamically scored against script keywords with anti-repetition tracking.

---

## 7. Troubleshooting Runbook

| Symptom | Root Cause | Immediate Fix |
| :--- | :--- | :--- |
| **Slot missed** | Device was sleep or GHA cron delayed | Run `python3 /root/.agents/skills/yt-auto-fleet/scripts/audit_fleet.py --dispatch-missed` |
| **GHA Run failed at B-roll** | Cloud IP rate-limited on YouTube/Internet Archive | Check Cloudflare WARP proxy status (`warp-cli status`) in runner logs |
| **Local daemon reappeared** | `.bashrc` or crontab auto-healer | Ensure `/root/.bashrc` has no `ensure_running.sh` and `/root/yt-auto-cron` files are chmod -x |
| **Git push rejected (non-fast-forward)** | GHA runner committed pipeline state | Run `git pull --rebase origin main` then `git push origin main:main` |
| **Judge AI timed out** | Gemini API cooldown | Verify `pipeline/judge.py` line 28 returns `_shared_pool.get_available_key()` |

---

## 🎯 Keywords & Search Intent (SEO / AEO)

`youtube-automation`, `github-actions`, `cloud-rendering`, `content-automation`, `multimodal-ai`, `video-fleet`, `gemini-api`, `ffmpeg`, `automation`, `devops`, `ci-cd`, `video-generation`, `serverless`

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/kinverylong-ai/yt-auto-fleet/issues).

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'feat: Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See [`LICENSE`](LICENSE) for more information.

<div align="center">
  <sub>Engineered with precision for autonomous agents and elite developers.</sub>
</div>
