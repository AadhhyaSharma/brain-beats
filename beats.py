#!/usr/bin/env python3
"""brain-beats — procedural lo-fi beat generator."""
import argparse, wave, struct, math, random, os

SAMPLE_RATE = 44100

def sine(freq, dur, vol=0.3, sr=SAMPLE_RATE):
    n = int(sr * dur)
    return [vol * math.sin(2 * math.pi * freq * i / sr) for i in range(n)]

SCALES = {
    "major": [0,2,4,5,7,9,11],
    "minor": [0,2,3,5,7,8,10],
    "pentatonic": [0,2,4,7,9],
}
BASE_FREQ = {"C":261.63,"D":293.66,"E":329.63,"F":349.23,"G":392.00,"A":440.00,"B":493.88}

def note_freq(root, semitone):
    return BASE_FREQ[root] * (2 ** (semitone / 12))

def generate(key="C", scale="minor", bpm=85, bars=4, seed=None):
    if seed: random.seed(seed)
    sc = SCALES[scale]
    beat = 60.0 / bpm
    samples = []
    for _ in range(bars * 4):
        degree = random.choice(sc)
        freq = note_freq(key, degree)
        s = sine(freq, beat * 0.8)
        samples.extend(s)
        samples.extend([0.0] * int(SAMPLE_RATE * beat * 0.2))
    return samples

def save_wav(samples, path):
    with wave.open(path, "w") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SAMPLE_RATE)
        data = struct.pack(f"<{len(samples)}h", *[int(s * 32767) for s in samples])
        wf.writeframes(data)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--key",   default="C",     choices=list(BASE_FREQ))
    p.add_argument("--scale", default="minor", choices=list(SCALES))
    p.add_argument("--bpm",   type=int, default=85)
    p.add_argument("--bars",  type=int, default=4)
    p.add_argument("--seed",  type=int, default=None)
    p.add_argument("--output",default="beat.wav")
    a = p.parse_args()
    samples = generate(a.key, a.scale, a.bpm, a.bars, a.seed)
    save_wav(samples, a.output)
    dur = len(samples) / SAMPLE_RATE
    print(f"Generated {dur:.1f}s lo-fi loop → {a.output}")

if __name__ == "__main__":
    main()
