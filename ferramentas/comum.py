"""Medidas de um vídeo vertical usando só ffmpeg/ffprobe. Nada sai do computador."""
import json
import re
import subprocess
from pathlib import Path


class ErroDeMedida(Exception):
    pass


def _rodar(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, errors="replace", timeout=600)
    except FileNotFoundError:
        raise ErroDeMedida(f"não achei o programa '{cmd[0]}'. Instale o FFmpeg.")
    except subprocess.TimeoutExpired:
        raise ErroDeMedida("o ffmpeg passou de 10 minutos neste arquivo")


def medir(video, limiar_corte=10.0):
    """Devolve duração, tamanho, momentos de corte, volume (LUFS) e silêncio."""
    video = str(video)
    if not Path(video).is_file():
        raise ErroDeMedida(f"arquivo não encontrado: {video}")
    p = _rodar(["ffprobe", "-v", "error", "-show_entries",
                "format=duration:stream=codec_type,width,height", "-of", "json", video])
    if p.returncode != 0:
        raise ErroDeMedida(f"não consegui ler o vídeo: {video}")
    info = json.loads(p.stdout)
    tipos = [s.get("codec_type") for s in info.get("streams", [])]
    if "video" not in tipos:
        raise ErroDeMedida(f"o arquivo não tem imagem: {video}")
    v = next(s for s in info["streams"] if s.get("codec_type") == "video")
    duracao = float(info["format"]["duration"])

    p = _rodar(["ffmpeg", "-hide_banner", "-nostats", "-i", video, "-an",
                "-vf", f"scdet=threshold={limiar_corte}", "-f", "null", "-"])
    if p.returncode != 0:
        raise ErroDeMedida("o ffmpeg falhou ao procurar os cortes")
    cortes = []
    for t in re.findall(r"lavfi\.scd\.time:\s*([\d.]+)", p.stderr):
        t = float(t)
        # cortes a menos de 0,25 s um do outro são a mesma transição
        if t > 0.25 and (not cortes or t - cortes[-1] >= 0.25):
            cortes.append(round(t, 2))

    lufs, silencio = None, None
    if "audio" in tipos:
        p = _rodar(["ffmpeg", "-hide_banner", "-nostats", "-i", video, "-vn",
                    "-af", "silencedetect=noise=-35dB:d=0.4,ebur128", "-f", "null", "-"])
        if p.returncode != 0:
            raise ErroDeMedida("o ffmpeg falhou ao medir o som")
        achados = re.findall(r"I:\s*(-?[\d.]+) LUFS", p.stderr)
        lufs = float(achados[-1]) if achados else None
        parado = sum(float(d) for d in re.findall(r"silence_duration:\s*([\d.]+)", p.stderr))
        silencio = round(min(parado / duracao, 1.0), 3) if duracao else None

    marcas = [0.0] + cortes + [duracao]
    cenas = [b - a for a, b in zip(marcas, marcas[1:])]
    return {
        "arquivo": Path(video).name,
        "duracao": round(duracao, 2),
        "largura": int(v["width"]),
        "altura": int(v["height"]),
        "cortes": cortes,
        "cena_media": round(sum(cenas) / len(cenas), 2),
        "cena_maxima": round(max(cenas), 2),
        "abertura": round(cenas[0], 2),
        "lufs": lufs,
        "silencio": silencio,
    }
