"""Gabungkan klip: samakan keras suara, sambung dengan L-cut, tambah kartu penutup, lalu pasang musik.

Pakai (dipakai untuk semua gaya, bukan hanya realistis):
  1) Rakit tanpa musik dulu, untuk disetujui user:
     python rakit_realistis.py --keluaran rakitan.mp4 --baris1 "Hidup adalah perjuangan." \
            --baris2 "Jangan menyerah." adegan1.mp4 adegan2.mp4 adegan3.mp4
  2) Setelah disetujui dan musiknya ada, rakit ulang dengan klip dan teks yang sama, ditambah:
            --musik musik.mp3 [--musik-mulai 0] [--musik-db -3.5]

--musik memasang satu lagu di seluruh video, termasuk di bawah kartu penutup. Keras musik diatur
--musik-db dari target narasi (default -3,5 dB), lalu musik diturunkan otomatis sekitar 3 dB saat
ada suara (ducking), sehingga saat narator bicara musik ±6 dB di bawahnya: jelas terdengar, tidak
menutupi narasi. Musik dimulai dengan fade-in 0,8 detik dan diakhiri fade-out 3 detik. Musik harus
lebih panjang dari video; --musik-mulai melewati bagian awal lagu.

Di setiap sambungan, audio klip berikutnya dimulai sedikit lebih awal (--tumpang, default 0,6 detik)
di bawah ekor musik klip sebelumnya, yang dipudarkan dengan kurva lembut. Awal klip berikutnya yang
hampir senyap dibuang dari gambar, jadi potongan gambar jatuh tepat sebelum suaranya masuk dan tidak
ada lubang senyap di sambungan. Tumpang dikurangi otomatis kalau ucapan klip sebelumnya berakhir
terlalu dekat dengan ujung klip. --tumpang 0 = sambung biasa.

Tanpa --baris1, tidak ada kartu penutup. Tidak ada label apa pun yang ditempel di layar.
Semua klip harus punya fps dan rasio yang sama; ukuran yang berbeda diperkecil ke ukuran terkecil.
File keluaran yang sudah ada tidak ditimpa.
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
SILENT_DB = -35.0   # di bawah ini dianggap senyap (awal klip sebelum suara masuk)
SPEECH_DB = -20.0   # di atas ini dianggap ucapan (musik latar Omni biasanya -25 sampai -40)
FONTS = ["C:/Windows/Fonts/georgiab.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"]


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", check=True)


def probe(path):
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
               "-show_entries", "stream=width,height,r_frame_rate,nb_read_frames", "-of", "json", path]).stdout
    s = json.loads(out)["streams"][0]
    return s["width"], s["height"], s["r_frame_rate"], int(s["nb_read_frames"])


def loudness(path, start=0.0, seconds=None):
    cut = ["-ss", f"{start:.3f}"] + (["-t", f"{seconds:.3f}"] if seconds else [])
    log = run(["ffmpeg", "-hide_banner", "-nostats", *cut, "-i", path, "-vn", "-af", "ebur128",
               "-f", "null", "-"]).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])


def duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).stdout
    return float(out.strip())


def levels(path, start, seconds, window):
    """Daftar (detik dari awal klip, dB RMS) per jendela."""
    n = int(48000 * window)
    log = run(["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{max(start, 0):.3f}", "-t", f"{seconds:.3f}",
               "-i", path, "-vn", "-af",
               f"aformat=sample_rates=48000:channel_layouts=mono,asetnsamples=n={n}:p=0,"
               "astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level",
               "-f", "null", "-"]).stderr
    out, t = [], 0.0
    for line in log.splitlines():
        m = re.search(r"pts_time:([\d.]+)", line)
        if m:
            t = float(m.group(1)) + max(start, 0)
        m = re.search(r"RMS_level=(\S+)", line)
        if m:
            out.append((t, -120.0 if "inf" in m.group(1) else float(m.group(1))))
    return out


def plan_join(prev, prev_seconds, nxt, want, fps):
    """Kembalikan (frame tumpang, frame awal senyap klip berikutnya yang dibuang dari gambar)."""
    if want <= 0:
        return 0, 0
    tail = levels(prev, prev_seconds - 1.5, 1.5, 0.05)
    speech_end = max((t + 0.05 for t, db in tail if db > SPEECH_DB), default=prev_seconds - 1.5)
    overlap = min(want, max(0.0, prev_seconds - speech_end - 0.1))
    head = levels(nxt, 0, overlap + 0.2, 0.02)
    first_sound = next((t for t, db in head if db > SILENT_DB), overlap + 0.2)
    lead = min(max(0.0, first_sound - 0.04), overlap)
    k = round(overlap * fps)
    return k, min(round(lead * fps), k)


def esc(path):
    return path.replace("\\", "/").replace(":", "\\:")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("klip", nargs="+")
    ap.add_argument("--keluaran", required=True)
    ap.add_argument("--baris1")
    ap.add_argument("--baris2")
    ap.add_argument("--font")
    ap.add_argument("--tumpang", type=float, default=0.6, help="detik tumpang audio di setiap sambungan (0 = sambung biasa)")
    ap.add_argument("--musik", help="file musik untuk seluruh video (dipasang setelah rakitan disetujui)")
    ap.add_argument("--musik-mulai", type=float, default=0.0, help="detik di lagu tempat musik mulai dipakai")
    ap.add_argument("--musik-db", type=float, default=-3.5, help="keras musik relatif terhadap narasi, sebelum ducking")
    args = ap.parse_args()

    if os.path.exists(args.keluaran):
        sys.exit(f"sudah ada, tidak ditimpa: {args.keluaran}")
    if args.musik and not os.path.exists(args.musik):
        sys.exit(f"musik tidak ditemukan: {args.musik}")
    info = [probe(p) for p in args.klip]
    if len({i[2] for i in info}) != 1:
        sys.exit(f"fps klip berbeda: {[i[2] for i in info]}")
    if len({round(i[0] / i[1], 3) for i in info}) != 1:
        sys.exit(f"rasio klip berbeda: {[i[:2] for i in info]}")
    width, height = min((i[:2] for i in info), key=lambda wh: wh[0] * wh[1])
    rate = info[0][2]
    num, den = map(int, rate.split("/"))
    fps = num / den
    frames = [i[3] for i in info]
    count = len(args.klip)

    joins = []
    for i in range(count - 1):
        k, h = plan_join(args.klip[i], frames[i] / fps, args.klip[i + 1], args.tumpang, fps)
        joins.append((k, h))
        print(f"sambungan {i + 1}->{i + 2}: tumpang audio {k / fps:.2f} s, "
              f"gambar klip {i + 2} mulai dari {h / fps:.2f} s, potongan gambar {(k - h) / fps:.2f} s sebelum ujung klip {i + 1}")

    parts, inputs, vlabels, alabels = [], [], "", ""
    start = 0.0
    for i, path in enumerate(args.klip):
        seconds = frames[i] / fps
        gain = TARGET_LUFS - loudness(path)
        first = joins[i - 1][1] if i > 0 else 0
        k_out, h_out = joins[i] if i < count - 1 else (0, 0)
        last = frames[i] - (k_out - h_out)
        inputs += ["-i", path]
        parts.append(f"[{i}:v]scale={width}:{height}:flags=lanczos,setsar=1,trim=start_frame={first}:end_frame={last},"
                     f"setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
        fade_in = 0.04 if i == 0 else 0.02
        if i == count - 1:
            fade_out = f"afade=t=out:st={seconds - 0.07:.6f}:d=0.07"
        elif k_out:
            fade_out = f"afade=t=out:st={seconds - k_out / fps:.6f}:d={k_out / fps:.6f}:curve=qsin"
        else:
            fade_out = f"afade=t=out:st={seconds - 0.04:.6f}:d=0.04"
        parts.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={gain:.2f}dB,apad,"
                     f"atrim=0:{seconds:.6f},asetpts=PTS-STARTPTS,afade=t=in:d={fade_in},{fade_out},"
                     f"adelay=delays={start * 1000:.3f}:all=1[a{i}]")
        vlabels += f"[v{i}]"
        alabels += f"[a{i}]"
        print(f"{os.path.basename(path)}: keras suara disesuaikan {gain:+.1f} dB")
        if i < count - 1:
            start += seconds - k_out / fps
    total = start + frames[-1] / fps

    parts.append(f"{vlabels}concat=n={count}:v=1:a=0[vm]")
    parts.append(f"{alabels}amix=inputs={count}:duration=longest:normalize=0,"
                 f"alimiter=limit=0.89:level=false,atrim=0:{total:.6f}[am]")

    with tempfile.TemporaryDirectory() as tmp:
        if args.baris1:
            font = args.font or next((f for f in FONTS if os.path.exists(f)), None)
            if not font:
                sys.exit("font tidak ditemukan, beri --font")
            last_png = os.path.join(tmp, "akhir.png")
            run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.5", "-i", args.klip[-1], "-update", "1", last_png])
            inputs += ["-loop", "1", "-framerate", rate, "-t", str(CARD_SECONDS), "-i", last_png]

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
            parts.append(f"[{count}:v]scale={width}:{height}:flags=lanczos,setsar=1,split[tajam][k];"
                         f"[k]gblur=sigma=14,eq=brightness=-0.22:saturation=0.85,"
                         f"format=yuva420p,fade=t=in:st=0:d=0.8:alpha=1[kabur];[tajam][kabur]overlay=format=auto"
                         f"{texts},format=yuv420p[vc]")
            parts.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{CARD_SECONDS}[ac]")
            parts.append("[vm][am][vc][ac]concat=n=2:v=1:a=1[v][an]")
            total += CARD_SECONDS
        else:
            parts.append("[vm]null[v]")
            parts.append("[am]anull[an]")

        if args.musik:
            available = duration(args.musik) - args.musik_mulai
            if available < total - 0.05:
                sys.exit(f"musik terlalu pendek: tersisa {available:.1f} s dari detik {args.musik_mulai}, "
                         f"video {total:.1f} s. Buat musik yang lebih panjang atau kurangi --musik-mulai.")
            gain = TARGET_LUFS + args.musik_db - loudness(args.musik, args.musik_mulai, total)
            idx = len([x for x in inputs if x == "-i"])
            inputs += ["-ss", f"{args.musik_mulai:.3f}", "-t", f"{total:.3f}", "-i", args.musik]
            parts.append(f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,asetpts=PTS-STARTPTS,"
                         f"volume={gain:.2f}dB,equalizer=f=2000:t=q:w=1:g=-2,"
                         f"afade=t=in:d=0.8,afade=t=out:st={max(0.0, total - 3):.6f}:d=3,apad,atrim=0:{total:.6f}[mus]")
            parts.append("[an]asplit[suara][kunci]")
            parts.append("[mus][kunci]sidechaincompress=threshold=0.03:ratio=1.2:attack=30:release=500:knee=4[redam]")
            parts.append("[suara][redam]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89:level=false[a]")
            print(f"musik: {os.path.basename(args.musik)} disesuaikan {gain:+.1f} dB, "
                  f"dipakai dari detik {args.musik_mulai:.1f} sepanjang {total:.1f} s")
        else:
            parts.append("[an]anull[a]")

        subprocess.run(["ffmpeg", "-v", "error", *inputs, "-filter_complex", ";".join(parts),
                        "-map", "[v]", "-map", "[a]", "-r", rate, "-c:v", "libx264", "-preset", "medium",
                        "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                        "-movflags", "+faststart", args.keluaran], check=True)
    print(f"selesai: {args.keluaran}")


if __name__ == "__main__":
    main()
