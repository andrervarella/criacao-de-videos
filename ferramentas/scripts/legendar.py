"""Gera legendas (SRT, VTT, TXT e JSON palavra a palavra) com Whisper (faster-whisper).

Uso:
  python ferramentas/scripts/legendar.py caminho/do/video.mp4 [--modelo large-v3-turbo] [--idioma pt]

Os arquivos saem ao lado do vídeo, com o mesmo nome:
  video.srt  video.vtt  video.txt  video.palavras.json
"""
import argparse
import json
from pathlib import Path

from faster_whisper import WhisperModel


def ts(s, sep):
    h, r = divmod(s, 3600)
    m, r = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(r):02d}{sep}{int((r % 1) * 1000):03d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("midia")
    ap.add_argument("--modelo", default="large-v3-turbo")
    ap.add_argument("--idioma", default="pt")
    ap.add_argument(
        "--dica",
        default="André Varela, Performance & Evolução, GTA Loucura, GTA 6, hipertrofia, RIR, consultoria esportiva.",
        help="Nomes e termos que costumam aparecer (melhora a grafia)",
    )
    a = ap.parse_args()

    midia = Path(a.midia)
    modelo = WhisperModel(a.modelo, device="cpu", compute_type="int8")
    segs, info = modelo.transcribe(
        str(midia), language=a.idioma, word_timestamps=True, vad_filter=True,
        initial_prompt=a.dica,
    )
    segs = list(segs)

    base = midia.with_suffix("")
    srt, vtt, txt, palavras = [], ["WEBVTT", ""], [], []
    for i, s in enumerate(segs, 1):
        t = s.text.strip()
        srt += [str(i), f"{ts(s.start, ',')} --> {ts(s.end, ',')}", t, ""]
        vtt += [f"{ts(s.start, '.')} --> {ts(s.end, '.')}", t, ""]
        txt.append(t)
        for w in s.words or []:
            palavras.append({"palavra": w.word.strip(), "inicio": round(w.start, 3), "fim": round(w.end, 3)})

    Path(f"{base}.srt").write_text("\n".join(srt), encoding="utf-8")
    Path(f"{base}.vtt").write_text("\n".join(vtt), encoding="utf-8")
    Path(f"{base}.txt").write_text("\n".join(txt) + "\n", encoding="utf-8")
    Path(f"{base}.palavras.json").write_text(
        json.dumps(palavras, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    print(f"{midia}: idioma={info.language} trechos={len(segs)} palavras={len(palavras)}")


if __name__ == "__main__":
    main()
