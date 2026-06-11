<div align="center">

# 🎵 brain-beats

**A procedural lo-fi beat generator built from scratch.**  
No samples. No DAW. Just math making music.

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=flat-square)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

</div>

---

## What is this?

I wanted to understand how music is actually generated at the signal level. So I built a beat generator that creates lo-fi loops procedurally — sine waves, simple rhythm patterns, chord progressions — all synthesised in pure Python and exported as `.wav` files.

No samples. No external audio libraries. Just Python's `wave` module and math.

> It won't sound like Nujabes. But it sounds like something, and I made it from scratch.

---

## How it works

```
Scale / key selection
      │
      ▼
Generate chord progression (I–IV–V–vi patterns)
      │
      ▼
Synthesise notes as sine waves with ADSR envelope
      │
      ▼
Layer kick + snare + hi-hat patterns
      │
      ▼
Export to .wav
```

---

## Usage

```bash
python beats.py                         # generate a random lo-fi loop
python beats.py --key C --scale minor   # specific key + scale
python beats.py --bpm 85 --bars 8       # custom tempo + length
python beats.py --seed 42               # reproducible output
```

---

## Files

```
brain-beats/
├── beats.py       ← main generator (run this)
├── synth.py       ← sine wave synthesis + ADSR
├── rhythm.py      ← drum pattern generator
├── theory.py      ← scales, chords, progressions
└── requirements.txt  ← (empty — stdlib only)
```

---

## Built by

[@AadhhyaSharma](https://github.com/AadhhyaSharma) — 15-year-old builder from Jaipur 🇮🇳  
Built to understand audio synthesis and music theory from first principles.
