#!/usr/bin/env python3
"""Passo 1: cria a pasta de trabalho dos reels, com as 3 subpastas, a regra e a skill.

Uso: python3 ferramentas/nova_pasta.py ~/meus-reels
"""
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SUBPASTAS = ("brutos", "referencias", "exportacao")
COPIAS = (".agents/rules/reels.md", ".agents/skills/montar-reel/SKILL.md",
          "ferramentas/comum.py", "ferramentas/medir_estilo.py", "ferramentas/checar_reel.py")


def criar(destino):
    destino = Path(destino).expanduser()
    for nome in SUBPASTAS:
        (destino / nome).mkdir(parents=True, exist_ok=True)
    novos = []
    for rel in COPIAS:
        alvo = destino / rel
        if not alvo.exists():  # nunca passa por cima do que você já mudou
            alvo.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(RAIZ / rel, alvo)
            novos.append(rel)
    return destino, novos


def main(argv):
    if len(argv) != 1 or argv[0].startswith("-"):
        print(__doc__.strip())
        return 2
    destino, novos = criar(argv[0])
    print(f"pasta pronta: {destino}")
    print("subpastas: " + ", ".join(SUBPASTAS))
    print(f"arquivos novos: {len(novos)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
