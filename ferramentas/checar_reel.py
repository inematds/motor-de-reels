#!/usr/bin/env python3
"""Passo 4: confere o reel pronto contra a folha de estilo, antes de publicar.

Uso: python3 ferramentas/checar_reel.py exportacao/reel.mp4 --estilo estilo.json [--legenda reel.srt]

Sai com 0 se passou, 1 se reprovou, 2 se não conseguiu medir.
"""
import argparse
import json
import re
import sys
from pathlib import Path

from comum import ErroDeMedida, medir

TEMPO = re.compile(r"(\d+):(\d\d):(\d\d)[,.](\d{3})\s*-->\s*(\d+):(\d\d):(\d\d)[,.](\d{3})")


OBRIGATORIOS = ("duracao", "abertura", "cena_media", "cena_maxima")


def ler_srt(texto):
    """Blocos (início, fim, linhas). Bloco sem horário vira (None, None, linhas) e reprova."""
    blocos = []
    for bloco in re.split(r"\n\s*\n", texto.replace("\r", "").strip()):
        linhas = bloco.split("\n")
        for i, linha in enumerate(linhas):
            m = TEMPO.search(linha)
            if m:
                h1, m1, s1, ms1, h2, m2, s2, ms2 = map(int, m.groups())
                ini = h1 * 3600 + m1 * 60 + s1 + ms1 / 1000
                fim = h2 * 3600 + m2 * 60 + s2 + ms2 / 1000
                blocos.append((ini, fim, [x.strip() for x in linhas[i + 1:] if x.strip()]))
                break
        else:
            if bloco.strip():
                blocos.append((None, None, linhas))
    return blocos


def checar_legenda(blocos, duracao, max_letras=32, max_por_segundo=20):
    if not blocos:
        return ["legenda sem nenhum bloco válido"]
    erros = []
    for n, (ini, fim, linhas) in enumerate(blocos, 1):
        if ini is None:
            erros.append(f"legenda {n}: bloco sem horário válido")
            continue
        if fim <= ini:
            erros.append(f"legenda {n}: termina antes de começar")
            continue
        if len(linhas) > 2:
            erros.append(f"legenda {n}: {len(linhas)} linhas (máximo 2)")
        longa = max((len(x) for x in linhas), default=0)
        if longa > max_letras:
            erros.append(f"legenda {n}: linha com {longa} letras (máximo {max_letras})")
        ritmo = sum(len(x) for x in linhas) / (fim - ini)
        if ritmo > max_por_segundo:
            erros.append(f"legenda {n}: {ritmo:.0f} letras por segundo, rápido demais para ler")
        if fim > duracao + 0.3:
            erros.append(f"legenda {n}: passa do fim do vídeo")
    return erros


def conferir(m, estilo, folga=1.25):
    """Lista de (nome, passou, detalhe)."""
    r = [("formato 9:16", m["largura"] * 16 == m["altura"] * 9 and m["largura"] >= 1080,
          f"{m['largura']}x{m['altura']}")]
    alvo = estilo.get("duracao")
    if alvo:
        r.append(("duração", alvo * 0.7 <= m["duracao"] <= alvo * 1.3, f"{m['duracao']} s (alvo {alvo} s)"))
    for chave, nome in (("abertura", "primeira troca"), ("cena_media", "cena média"), ("cena_maxima", "cena mais longa")):
        alvo = estilo.get(chave)
        if alvo:
            teto = round(alvo * folga, 2)
            r.append((nome, m[chave] <= teto, f"{m[chave]} s (teto {teto} s)"))
    if m["lufs"] is None:
        r.append(("volume", False, "o vídeo está sem som"))
    else:
        r.append(("volume", -15.5 <= m["lufs"] <= -12.5, f"{m['lufs']} LUFS (faixa -15,5 a -12,5)"))
    return r


def main(argv=None):
    ap = argparse.ArgumentParser(description="Confere o reel pronto contra a folha de estilo.")
    ap.add_argument("video")
    ap.add_argument("--estilo", default="estilo.json")
    ap.add_argument("--legenda", help="arquivo .srt do reel")
    ap.add_argument("--limiar", type=float, default=10.0)
    a = ap.parse_args(argv)
    try:
        estilo = json.loads(Path(a.estilo).read_text(encoding="utf-8"))
        m = medir(a.video, a.limiar)
        legenda = Path(a.legenda).read_text(encoding="utf-8-sig") if a.legenda else None
        faltam = [c for c in OBRIGATORIOS if not (isinstance(estilo, dict) and estilo.get(c))]
        if faltam:
            raise ValueError(f"folha de estilo incompleta (falta {', '.join(faltam)}): rode o medir_estilo.py de novo")
    except (OSError, ValueError, ErroDeMedida) as e:
        print(f"ERRO: {e}")
        return 2
    resultado = conferir(m, estilo)
    if legenda is not None:
        erros = checar_legenda(ler_srt(legenda), m["duracao"])
        resultado.append(("legenda", not erros, "; ".join(erros[:5]) or "ok"))
    for nome, ok, detalhe in resultado:
        print(f"{'ok    ' if ok else 'FALHOU'} {nome}: {detalhe}")
    if legenda is None:
        print("aviso: sem --legenda, a legenda não foi conferida")
    passou = all(ok for _, ok, _ in resultado)
    print(("APROVADO" if legenda is not None else "APROVADO SEM CONFERIR A LEGENDA") if passou else "REPROVADO")
    return 0 if passou else 1


if __name__ == "__main__":
    sys.exit(main())
