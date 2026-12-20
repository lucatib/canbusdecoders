"""Legge un flusso video con ffmpeg e tiene i fotogrammi più nitidi.

Esempi:
  python cattura_nitidi.py --input http://192.168.1.50:8081/video       (MJPEG o altro flusso HTTP)
  python cattura_nitidi.py --input rtsp://192.168.1.50:8554/live        (RTSP)
  python cattura_nitidi.py --listen rtmp://0.0.0.0:1935/live/iphone     (l'iPhone invia al PC)
  python cattura_nitidi.py --listen "srt://0.0.0.0:9000?mode=listener"  (l'iPhone invia al PC via SRT)
  python cattura_nitidi.py --input prova.mp4 --realtime                 (file, per provare)

Cartella di uscita: cattura/<data_ora>/
  best/       un fotogramma per finestra, il più nitido
  latest.jpg  l'ultimo fotogramma, ridotto, da guardare
  latest.txt  punteggio e giudizio dell'ultima finestra
  nitidezza.csv  punteggio di tutti i fotogrammi
Ferma con Ctrl+C.
"""
import argparse
import csv
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

import cv2
import numpy as np


def sharpness(path):
    data = np.fromfile(str(path), dtype=np.uint8)
    img = cv2.imdecode(data, cv2.IMREAD_GRAYSCALE)
    if img is None:
        return None
    # Solo la zona centrale (metà per lato), a risoluzione piena: è lì che
    # l'utente inquadra il chip; sfondo e scritte ai bordi non contano.
    h, w = img.shape
    img = img[h // 4: h - h // 4, w // 4: w - w // 4]
    return float(cv2.Laplacian(img, cv2.CV_64F).var())


def save_latest(src, dst, width=1600):
    data = np.fromfile(str(src), dtype=np.uint8)
    img = cv2.imdecode(data, cv2.IMREAD_COLOR)
    if img is None:
        return
    h, w = img.shape[:2]
    if w > width:
        img = cv2.resize(img, (width, int(h * width / w)), interpolation=cv2.INTER_AREA)
    ok, buf = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 88])
    if ok:
        tmp = dst.with_suffix(".tmp")
        tmp.write_bytes(buf.tobytes())
        tmp.replace(dst)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--input", help="URL o file da leggere")
    g.add_argument("--listen", help="URL su cui ffmpeg resta in ascolto (rtmp o srt)")
    ap.add_argument("--fps", type=float, default=5.0, help="fotogrammi al secondo da analizzare")
    ap.add_argument("--window", type=int, default=5, help="fotogrammi per finestra; ne resta uno")
    ap.add_argument("--max-seconds", type=float, default=0, help="ferma dopo N secondi (0 = mai)")
    ap.add_argument("--realtime", action="store_true", help="legge i file alla velocità reale")
    ap.add_argument("--out", default=None, help="cartella base (predefinita: ../cattura)")
    args = ap.parse_args()

    base = Path(args.out) if args.out else Path(__file__).resolve().parent.parent / "cattura"
    run = base / datetime.now().strftime("%Y%m%d_%H%M%S")
    raw, best = run / "raw", run / "best"
    raw.mkdir(parents=True)
    best.mkdir()

    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error"]
    if args.listen:
        if args.listen.startswith("rtmp"):
            cmd += ["-listen", "1"]
        src = args.listen
    else:
        if args.realtime:
            cmd += ["-re"]
        src = args.input
    cmd += ["-i", src, "-vf", f"fps={args.fps}", "-q:v", "2", str(raw / "r_%06d.jpg")]
    print("Cartella:", run)
    print("In attesa del flusso..." if args.listen else "Lettura avviata...")
    proc = subprocess.Popen(cmd)

    csv_path = run / "nitidezza.csv"
    start = time.time()
    done = 0          # numero dell'ultimo fotogramma elaborato
    window = []       # (punteggio, percorso)
    recent = []       # punteggi migliori delle ultime finestre
    log = open(csv_path, "w", newline="", encoding="utf-8")
    wr = csv.writer(log)
    wr.writerow(["fotogramma", "tempo_s", "nitidezza"])

    def flush_window(final=False):
        nonlocal window
        if not window or (len(window) < args.window and not final):
            return
        score, path = max(window, key=lambda x: x[0])
        shutil.copy2(path, best / path.name)
        recent.append(score)
        ref = float(np.median(recent[-20:]))
        verdict = "OK" if score >= 0.5 * ref else "SFOCATO"
        t = (done) / args.fps
        line = f"t={t:6.1f}s  nitidezza={score:8.1f}  riferimento={ref:8.1f}  {verdict}"
        print(line, flush=True)
        (run / "latest.txt").write_text(line + "\n", encoding="utf-8")
        save_latest(path, run / "latest.jpg")
        for _, p in window:
            if p != best / p.name and p.exists():
                p.unlink()
        window = []

    try:
        while True:
            files = sorted(raw.glob("r_*.jpg"))
            finished = proc.poll() is not None
            ready = files if finished else files[:-1]   # l'ultimo può essere incompleto
            for f in ready:
                n = int(f.stem.split("_")[1])
                if n <= done:
                    continue
                s = sharpness(f)
                done = n
                if s is None:
                    continue
                wr.writerow([n, f"{n / args.fps:.2f}", f"{s:.1f}"])
                window.append((s, f))
                flush_window()
            log.flush()
            if finished and not [f for f in raw.glob("r_*.jpg") if int(f.stem.split("_")[1]) > done]:
                break
            if args.max_seconds and time.time() - start > args.max_seconds:
                proc.terminate()
                break
            time.sleep(0.2)
    except KeyboardInterrupt:
        proc.terminate()
    finally:
        flush_window(final=True)
        log.close()
        if proc.poll() is None:
            proc.terminate()
    print(f"Fine. Fotogrammi analizzati: {done}. Migliori in {best}")


if __name__ == "__main__":
    sys.exit(main())
