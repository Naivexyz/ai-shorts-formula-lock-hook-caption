#!/usr/bin/env python3
"""Lock Hook, Caption & Retention - AI Shorts Formula.

Writes the full formula to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, no network. Self-validates structure and exits 1 on failure.
"""

import os
import sys

ENTRY = """LOCK HOOK, CAPTION & RETENTION - AI SHORTS FORMULA
A repeatable 30-second faceless Short system: one hook, one caption
system, one retention map. Rerun it tomorrow with a new topic.

============================================================
A. THE HOOK - FIRST 2 SECONDS (LOCK 1)
============================================================
Template - fill the blanks, never improvise the structure:
  Frame 0.0s: a phone screen, a number on it, no face on camera.
  First spoken line (0.0-1.2s, max 10 words, must contain a number
  and a contradiction):
    "My AI made money while I slept - here is the receipt."
  Open loop planted by 2.0s: state the RESULT, withhold the HOW.
    Say what happened and how much. Do NOT say how it was done.
    The how is the reason to keep watching.
Hook rules that are not negotiable:
  1. The first word is a number, a time, or "I" - never "Hey guys".
  2. One visual change per 0.5s in the first 2s (zoom, cut, number
     pops in). A static frame in second 1 is a swipe.
  3. No intro, no logo, no "welcome back". The Short starts
     mid-sentence, mid-action.
  4. If the hook line takes longer than 2.0s to say, cut words
     until it fits. Shorter beats cleverer.

============================================================
B. THE CAPTION SYSTEM (LOCK 2)
============================================================
Style: word-by-word captions (karaoke pop), 1-3 words per frame,
synced to the voice with at most 0.08s drift. Never full-sentence
blocks - a wall of text is a swipe.
Font and placement (1080 x 1920 canvas):
  - Font: Anton Bold, or Montserrat ExtraBold if Anton is missing.
  - Size: 96-110 pt, all caps, white fill (#FFFFFF).
  - Stroke: black outline 8-12 px, no drop shadow, no background box.
  - Position: centre, lower third, baseline around y = 1300 px.
    Never below y = 1550 px (the like/comment bar covers it) and
    never in the right rail (x > 850 px).
Highlight rule - exactly ONE word per caption chunk, in yellow
(#FFD60A): the number, the money word, or the surprise verb.
  Examples: "$14.20", "SLEPT", "FAILED". Everything else stays white.
  If two words compete, highlight the number. Numbers are the hook.
Why it works: 70-80% of Shorts watch muted or half-muted. Captions
carry the story when the sound is off, and the yellow word is the
eye's landing point on every cut.

============================================================
C. THE RETENTION STRUCTURE - SECOND-BY-SECOND BEAT MAP (LOCK 3)
============================================================
30-second map. Every beat has a job and a timestamp:
  0:00-0:02  HOOK - result + number, loop opened.
  0:02-0:06  SETUP - one sentence: what the agent is, what it was
             told to do. No backstory older than this Short.
  0:06-0:12  FIRST PAYOFF - the first concrete thing it did,
             with a timestamp and a number.
  0:12-0:18  SECOND PAYOFF - the next step, bigger number.
  0:18-0:24  TWIST - the one thing that went wrong (see below).
             This is the re-hook that saves the second half.
  0:24-0:28  FINAL NUMBER - balance now, stated twice: once as a
             number on screen, once spoken.
  0:28-0:30  LOOP-BACK - end on the frame the Short started with
             (the phone) and ask the question tomorrow's Short
             answers. The viewer leaves mid-loop, so they return.
Re-hooks land at 0:08, 0:15 and 0:22. Each one is a new number, a
new question, or a contradiction ("It worked - until it didn't").
Cut rules: no shot longer than 2.5s; cut on every sentence boundary;
B-roll changes every 1.5-2.0s; zoom in 105-110% on every re-hook.
Retention math to check before posting: if the average view duration
is under 15s, the twist came too late - move it to 0:15. If viewers
leave at 0:02, the hook had no number - add one. If the 0:22 re-hook
loses more than 30% of the remaining viewers, the twist was not
surprising enough - make the failure bigger, not the win.

============================================================
D. TOOLCHAIN + EXACT SETTINGS
============================================================
  Script: draft in Claude or ChatGPT. Target 120-150 words for 30s
          (about 4.5 words per second). Read it aloud once; if it
          runs over 32s, cut adjectives, never cut numbers.
  Voice:  ElevenLabs, voice "Adam" (or "Bella" for a female read).
          Stability 45%, similarity boost 75%, speed 1.05x.
          Alternative: CapCut text-to-speech, "Energetic Male".
          No monotone default voice - it costs 20% retention.
  Captions: CapCut auto-captions, then switch to word-by-word mode,
          or Whisper (base model) + manual sync to 0.08s.
          Apply the Anton / 96-110 pt / yellow-highlight preset above.
  Edit:   CapCut desktop, 1080 x 1920, 30 fps. Export H.264,
          12 Mbps, audio -14 LUFS. Cover frame = the 0.0s frame
          with the balance number visible.
  Post:   title under 60 characters, first line repeats the hook
          number. 3 hashtags max: 1 topic, 1 format (#Shorts),
          1 niche. Post at the same hour every day.

============================================================
E. WORKED EXAMPLE - "I Let My AI Farm a Testnet While I Slept"
============================================================
30 seconds, faceless, phone + screen recordings only.
Beat 1 - 0:00-0:06 (phone alarm 06:00, wallet moved overnight):
  Frame: phone alarm ringing 06:00, then wallet screen.
  Line: "06:00. I woke up $14.20 richer. I did not touch a thing."
  Caption highlight: "$14.20". Loop opened: how?
Beat 2 - 0:06-0:18 (what the agent did, one line each):
  02:00 - "02:00. The agent claimed the testnet faucet: 50 tokens."
  03:30 - "03:30. It swapped half for the staking token."
  05:00 - "05:00. It staked everything before I woke up."
  Each line gets its own screen recording and a timestamp burned
  in top-left, 48 pt, white. Re-hook at 0:15: "It staked
  everything - while I was asleep."
Beat 3 - 0:18-0:24 (the one thing that went wrong):
  Line: "One swap failed. Gas spiked and ate $0.80 of it."
  Visual: the failed transaction, red "FAILED" stamp, 2.0s hold.
  This is the twist: the Short is honest, so the win is believable.
Final beat - 0:24-0:30 (balance now + tomorrow's question):
  Line: "Balance now: $14.20 profit, testnet only. Tomorrow: can
  it survive a real gas spike? Same time. Same phone."
  Final frame: the phone, same as 0:00. Loop closed, next loop opened.

============================================================
F. HOW THE THREE LOCKS CARRY INTO THE NEXT SHORT
============================================================
  - Hook lock: tomorrow's hook is today's final question, answered
    in the first 2s ("Yesterday I asked if it survives a gas spike.
    It did not."). The series is one long open loop.
  - Caption lock: same font, size, yellow rule, placement in every
    Short. Viewers recognise the series in 0.5s without reading
    the channel name.
  - Retention lock: same 30s beat map, same re-hook timestamps
    (0:08 / 0:15 / 0:22), same loop-back ending. The viewer learns
    the rhythm once and trusts every episode to pay off.
  - One change per episode, never three: a new number, a new tool,
    or a new failure. Change the story, never the system.
"""

# Section headers must appear in this order (A, B, C, D, E, F).
REQUIRED_SECTIONS = [
    "A. THE HOOK",
    "B. THE CAPTION SYSTEM",
    "C. THE RETENTION STRUCTURE",
    "D. TOOLCHAIN",
    "E. WORKED EXAMPLE",
    "F. HOW THE THREE LOCKS",
]

# Concrete details the formula must contain (numbers, times, settings).
REQUIRED_DETAILS = [
    "06:00", "02:00", "03:30", "05:00", "$14.20", "$0.80",
    "Anton", "96-110", "#FFD60A", "1080 x 1920", "30 fps",
    "12 Mbps", "-14 LUFS", "ElevenLabs", "CapCut",
    "0:08", "0:15", "0:22", "2.5s", "0.08s", "70-80%",
    "120-150 words", "45%", "75%", "1.05x",
]


def validate(text):
    """Self-check: sections in order, all concrete details present,
    non-empty, and within a sane length for an entry. Returns an
    error string or None."""
    if not text.strip():
        return "entry is empty"
    if len(text) > 12000:
        return f"entry is {len(text)} chars, exceeds 12000"
    last = -1
    for section in REQUIRED_SECTIONS:
        pos = text.find(section)
        if pos < 0:
            return f"missing section: {section}"
        if pos < last:
            return f"sections out of order at: {section}"
        last = pos
    for detail in REQUIRED_DETAILS:
        if detail not in text:
            return f"missing concrete detail: {detail}"
    return None


def main():
    text = ENTRY.strip() + "\n"
    err = validate(text)
    if err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
