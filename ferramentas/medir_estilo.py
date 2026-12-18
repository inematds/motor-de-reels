#!/usr/bin/env python3
"""Passo 3: transforma os reels de referência em uma folha de estilo com NÚMEROS.

Uso: python3 ferramentas/medir_estilo.py referencias --saida .

Grava estilo.json (lido pelo checar_reel.py) e .agents/rules/estilo.md (lido pelo agente).
"""
import argparse
import json
import sys
from pathlib import Path
from statistics import median

from comum import ErroDeMedida, listar_videos, medir


def resumir(medidas):
    def meio(chave):
        valores = [m[chave] for m in medidas if m[chave] is not None]
        return round(median(valores), 2) if valores else None

    return {
        "referencias": [m["arquivo"] for m in medidas],
        "duracao": meio("duracao"),
        "cena_media": meio("cena_media"),
        "cena_maxima": meio("cena_maxima"),
        "abertura": meio("abertura"),
        "lufs": meio("lufs"),
        "silencio": meio("silencio"),
    }


def folha(estilo):
    linhas = [
        "---",
        "trigger: always_on",
        "---",
        "",
        "# Folha de estilo dos reels",
        "",
        "Gerada por `ferramentas/medir_estilo.py`. Vale para todo reel desta pasta.",
        "",
        f"- Medida a partir de: {', '.join(estilo['referencias'])}",
        "- Formato: vertical 9:16, 1080x1920.",
        f"- Duração alvo: perto de {estilo['duracao']} s.",
        f"- Primeira troca de imagem: até {estilo['abertura']} s.",
        f"- Tempo médio de cada cena: {estilo['cena_media']} s.",
        f"- Nenhuma cena parada por mais de {estilo['cena_maxima']} s.",
        "- Volume final: -14 LUFS (padrão do kit, não vem da referência).",
        "",
        "## O que NÃO copiar da referência",
        "",
        "Só o ritmo. Nunca a fala, o texto na tela, as imagens, a música ou os efeitos sonoros de outra pessoa.",
        "",
        "## Anotado por você (o script não mede isto)",
        "",
        "- Tipo de transição:",
        "- Como o texto entra na tela:",
        "- Onde fica a legenda:",
    ]
    return "\n".join(linhas) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Mede reels de referência e grava a folha de estilo.")
    ap.add_argument("videos", nargs="+")
    ap.add_argument("--saida", default=".", help="pasta do projeto de reels")
    ap.add_argument("--limiar", type=float, default=10.0, help="sensibilidade do corte (menor = acha mais)")
    ap.add_argument("--forcar", action="store_true", help="sobrescreve a folha que já existe")
    a = ap.parse_args(argv)
    saida = Path(a.saida)
    regra = saida / ".agents" / "rules" / "estilo.md"
    if regra.exists() and not a.forcar:
        print(f"ERRO: {regra} já existe e pode ter anotações suas. Use --forcar para refazer.")
        return 2
    try:
        estilo = resumir([medir(v, a.limiar) for v in listar_videos(a.videos)])
    except ErroDeMedida as e:
        print(f"ERRO: {e}")
        return 2
    regra.parent.mkdir(parents=True, exist_ok=True)
    (saida / "estilo.json").write_text(json.dumps(estilo, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    regra.write_text(folha(estilo), encoding="utf-8")
    print(f"referências: {len(estilo['referencias'])}")
    for chave in ("duracao", "abertura", "cena_media", "cena_maxima", "lufs", "silencio"):
        print(f"  {chave}: {estilo[chave]}")
    print(f"gravado: {saida / 'estilo.json'} e {regra}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
