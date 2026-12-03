"""Gabungkan klip gaya realistis: samakan keras suara, lalu tambah kartu penutup.

Pakai:
  python rakit_realistis.py --keluaran hasil.mp4 --baris1 "Hidup adalah perjuangan." \
         --baris2 "Jangan menyerah." adegan1.mp4 adegan2.mp4 adegan3.mp4

Tanpa --baris1, tidak ada kartu penutup. Tidak ada label apa pun yang ditempel di layar.
Semua klip harus punya ukuran dan fps yang sama. File keluaran yang sudah ada tidak ditimpa.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

TARGET_LUFS = -16.0
CARD_SECONDS = 3.5
FONTS = ["C:/Windows/Fonts/georgiab.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"]


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", check=True)


def probe(path):
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
               "-show_entries", "stream=width,height,r_frame_rate,nb_read_frames", "-of", "json", path]).stdout
    s = json.loads(out)["streams"][0]
    return s["width"], s["height"], s["r_frame_rate"], int(s["nb_read_frames"])


def loudness(path):
    log = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af", "ebur128", "-f", "null", "-"]).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])


def esc(path):
    return path.replace("\\", "/").replace(":", "\\:")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("klip", nargs="+")
    ap.add_argument("--keluaran", required=True)
    ap.add_argument("--baris1")
    ap.add_argument("--baris2")
    ap.add_argument("--font")
    args = ap.parse_args()

    if os.path.exists(args.keluaran):
        sys.exit(f"sudah ada, tidak ditimpa: {args.keluaran}")
    info = [probe(p) for p in args.klip]
    if len({i[:3] for i in info}) != 1:
        sys.exit(f"ukuran atau fps klip berbeda: {[i[:3] for i in info]}")
    width, height, rate, _ = info[0]
    num, den = map(int, rate.split("/"))
    fps = num / den

    parts, inputs, labels = [], [], ""
    for i, path in enumerate(args.klip):
        seconds = info[i][3] / fps
        gain = TARGET_LUFS - loudness(path)
        fade = 0.07 if i == len(args.klip) - 1 else 0.04
        inputs += ["-i", path]
        parts.append(f"[{i}:v]setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v{i}]")
        parts.append(f"[{i}:a]volume={gain:.2f}dB,alimiter=limit=0.89:level=false,apad,atrim=0:{seconds:.6f},"
                     f"asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={seconds - fade:.6f}:d={fade},"
                     f"aformat=sample_rates=48000:channel_layouts=stereo[a{i}]")
        labels += f"[v{i}][a{i}]"
        print(f"{os.path.basename(path)}: keras suara disesuaikan {gain:+.1f} dB")

    count = len(args.klip)
    with tempfile.TemporaryDirectory() as tmp:
        if args.baris1:
            font = args.font or next((f for f in FONTS if os.path.exists(f)), None)
            if not font:
                sys.exit("font tidak ditemukan, beri --font")
            last = os.path.join(tmp, "akhir.png")
            run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.5", "-i", args.klip[-1], "-update", "1", last])
            inputs += ["-loop", "1", "-framerate", rate, "-t", str(CARD_SECONDS), "-i", last]

            short = min(width, height)
            size = round(short * 42 / 720)  # cukup kecil agar aman di layar ponsel yang ramping
            texts = ""
            for n, (text, color, delay) in enumerate(
                    [(args.baris1, "0xF7E7C4", 0.5), (args.baris2, "0xFFC46B", 1.2)]):
                if not text:
                    continue
                file = os.path.join(tmp, f"baris{n}.txt")
                with open(file, "w", encoding="utf-8", newline="") as fh:
                    fh.write(text)
                y = round(height * 0.442) + n * round(size * 1.57)
                texts += (f",drawtext=fontfile='{esc(font)}':textfile='{esc(file)}':fontsize={size}:fontcolor={color}"
                          f":shadowcolor=0x00000099:shadowx=2:shadowy=3:x=(w-text_w)/2:y={y}"
                          f":alpha='clip((t-{delay})/0.6,0,1)'")
            parts.append(f"[{count}:v]setsar=1,split[tajam][k];[k]gblur=sigma=14,eq=brightness=-0.22:saturation=0.85,"
                         f"format=yuva420p,fade=t=in:st=0:d=0.8:alpha=1[kabur];[tajam][kabur]overlay=format=auto"
                         f"{texts},format=yuv420p[v{count}]")
            parts.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{CARD_SECONDS}[a{count}]")
            labels += f"[v{count}][a{count}]"
            count += 1

        parts.append(f"{labels}concat=n={count}:v=1:a=1[v][a]")
        subprocess.run(["ffmpeg", "-v", "error", *inputs, "-filter_complex", ";".join(parts),
                        "-map", "[v]", "-map", "[a]", "-r", rate, "-c:v", "libx264", "-preset", "medium",
                        "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                        "-movflags", "+faststart", args.keluaran], check=True)
    print(f"selesai: {args.keluaran}")


if __name__ == "__main__":
    main()
