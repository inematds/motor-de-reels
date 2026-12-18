#!/usr/bin/env python3
"""Cria três vídeos SINTÉTICOS (cores e um bipe) para você ver o kit funcionar sem gravar nada.

Uso: python3 exemplos/gerar.py /tmp/exemplo-reels
"""
import subprocess
import sys
from pathlib import Path

CORES = ("red", "blue", "green", "yellow", "purple", "white")


def video(destino, segundos_por_cena, cenas):
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for i in range(cenas):
        cmd += ["-f", "lavfi", "-i", f"color=c={CORES[i % len(CORES)]}:s=1080x1920:r=30:d={segundos_por_cena}"]
    total = segundos_por_cena * cenas
    cmd += ["-f", "lavfi", "-i", f"sine=frequency=220:duration={total}"]
    juntar = "".join(f"[{i}:v]" for i in range(cenas)) + f"concat=n={cenas}:v=1:a=0[v];[{cenas}:a]loudnorm=I=-14:TP=-1.5[a]"
    cmd += ["-filter_complex", juntar, "-map", "[v]", "-map", "[a]", "-c:v", "libx264",
            "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", str(destino)]
    subprocess.run(cmd, check=True, timeout=300)


def gerar(pasta):
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    video(pasta / "referencia.mp4", 2, 6)
    video(pasta / "reel-bom.mp4", 2, 6)
    video(pasta / "reel-lento.mp4", 6, 2)
    (pasta / "reel-bom.srt").write_text(
        "1\n00:00:00,000 --> 00:00:02,000\nSeu reel fica parado?\n\n"
        "2\n00:00:02,000 --> 00:00:04,500\nMeça o ritmo antes\nde publicar.\n", encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__.strip())
        sys.exit(2)
    gerar(sys.argv[1])
    print(f"exemplo gravado em {sys.argv[1]}")
