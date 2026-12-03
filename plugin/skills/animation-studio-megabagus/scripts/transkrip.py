"""Transkripsi ucapan klip secara offline untuk memeriksa urutan dan pengulangan.

Pakai:  python transkrip.py klip.mp4 [klip2.mp4 ...]
Butuh:  ffmpeg, numpy, faster-whisper dengan model "small" yang sudah ada di cache.
Tidak mengunduh apa pun; kalau model belum ada, minta izin user sebelum mengunduh.
"""
import os
import subprocess
import sys

os.environ.setdefault("HF_HUB_OFFLINE", "1")

import numpy as np
from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4, local_files_only=True)

for path in sys.argv[1:]:
    # decode lewat ffmpeg: decoder bawaan faster-whisper bisa gagal di sebagian versi PyAV
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
        capture_output=True, check=True).stdout
    segments, _ = model.transcribe(np.frombuffer(raw, dtype=np.float32), language="id", word_timestamps=True)
    print(os.path.basename(path))
    for s in segments:
        print(f"  {s.start:5.2f}-{s.end:5.2f}  {s.text.strip()}")
