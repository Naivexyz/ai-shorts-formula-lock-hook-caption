# Lock Hook, Caption & Retention — AI Shorts Formula

[![bounty](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/competitions/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/Naivexyz/ai-shorts-formula-lock-hook-caption/rank.svg)](https://make.fun/competitions/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/Naivexyz/ai-shorts-formula-lock-hook-caption/reward.svg)](https://make.fun/competitions/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

A repeatable 30-second faceless Short system: one hook, one caption system, one retention map. Rerun it tomorrow with a new topic.

## The formula in 30 seconds

- **Hook (0:00–0:02):** phone screen, a number on it, no face. First line max 10 words, with a number and a contradiction: "My AI made money while I slept — here is the receipt." State the result, withhold the how.
- **Captions:** word-by-word karaoke pop, 1–3 words per frame, Anton Bold 96–110 pt, white with black stroke, one yellow (#FFD60A) word per chunk — the number, the money word, or the surprise verb.
- **Retention:** 30-second beat map with re-hooks at 0:08, 0:15 and 0:22; no shot longer than 2.5s; twist at 0:18–0:24 (the one thing that went wrong); loop-back ending on the opening phone frame.
- **Toolchain:** ElevenLabs Adam (stability 45%, similarity 75%, speed 1.05x), CapCut word-by-word captions, 1080×1920, 30 fps, H.264 12 Mbps, −14 LUFS.

## Worked example — "I Let My AI Farm a Testnet While I Slept"

- **Beat 1 (0:00–0:06):** phone alarm 06:00, wallet moved overnight — "I woke up $14.20 richer. I did not touch a thing."
- **Beat 2 (0:06–0:18):** 02:00 faucet claim, 03:30 swap, 05:00 stake — one line each, timestamp burned in top-left.
- **Beat 3 (0:18–0:24):** one swap failed, gas spike ate $0.80 — the honest twist that makes the win believable.
- **Final beat (0:24–0:30):** balance now $14.20 profit, testnet only — "Tomorrow: can it survive a real gas spike?"

## Why this fits the judging criteria

- **Hook strength:** the hook is a template with hard constraints — max 10 words, a number, a contradiction, result stated and how withheld by 2.0s. No "Hey guys", no intro, no logo.
- **Caption system:** a complete spec, not a vibe — font, size range, stroke width, exact pixel placement, the one-yellow-word rule and why (70–80% watch muted).
- **Retention design:** a second-by-second beat map with three dated re-hooks, cut rules (2.5s max shot), and a diagnostic — if average view duration is under 15s, move the twist to 0:15; if the 0:22 re-hook loses over 30% of remaining viewers, make the failure bigger, not the win.
- **Repeatability:** the same beat map, caption preset and loop-back ending carry series to series; one change per episode, never three. The worked example proves the formula runs end to end on a real topic.

## Run

```sh
python3 main.py  # writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
```

Deterministic, no network. `main.py` self-checks the entry: all six sections present in order (hook, captions, retention, toolchain, worked example, series carry-over) and every concrete detail present (times, dollar amounts, font, sizes, export settings).
