# Playbook: construir o Motor de reels da pasta vazia

Legenda: 🧠 você · ⚙️ comando · 🤖 agente. Os arquivos deste repositório são a resposta pronta de cada etapa.

## Desenho

```
referencias/*.mp4 ──► medir_estilo.py ──► estilo.json + .agents/rules/estilo.md
                                                  │
brutos/ ou tema ──► agente (skill montar-reel) ──► exportacao/reel.mp4 + reel.srt
                                                  │
                                   checar_reel.py ──► APROVADO ou REPROVADO ──► 🧠 publica
```

## 1. Árvore

```
motor-de-reels/
├── ferramentas/   comum.py · medir_estilo.py · checar_reel.py · nova_pasta.py
├── .agents/       rules/reels.md · skills/montar-reel/SKILL.md
├── prompts/       1-pasta · 2-ferramentas · 3-estilo · 4-reel
├── exemplos/      gerar.py · saidas.txt
└── tests/         __init__.py · test_kit.py
```

## 2. Vídeos de resposta conhecida primeiro

🤖 Prompt: "Crie `exemplos/gerar.py` que usa o FFmpeg para gerar uma referência com 6 cores de 2 s, um reel igual e um
reel com 2 cores de 6 s, todos 1080x1920 com um tom em -14 LUFS, e uma legenda .srt curta."

⚙️ `python3 exemplos/gerar.py /tmp/exemplo-reels`

## 3. Medir

🤖 Prompt: "Crie `ferramentas/comum.py`: com ffprobe e ffmpeg, devolva duração, tamanho, cortes (filtro scdet), tempo
médio e máximo de cena, primeira troca, LUFS (ebur128) e silêncio. Erro claro para arquivo que não é vídeo. Só
biblioteca padrão."

Pronto quando a referência sintética der 5 cortes e cena média de 2 s.

## 4. Folha de estilo

🤖 Prompt: "Crie `medir_estilo.py`: recebe vários reels, usa a mediana e grava `estilo.json` e `.agents/rules/estilo.md`
com frontmatter `trigger: always_on`. Não sobrescreva folha existente sem `--forcar`."

## 5. Conferir

🤖 Prompt: "Crie `checar_reel.py`: 9:16 de 1080 para cima, duração a ±30% do alvo, ritmo até 1,25 vez a referência, volume
de -15,5 a -12,5 LUFS, legenda com até 2 linhas de 32 letras e 20 letras por segundo. Sai 0 aprovado, 1 reprovado,
2 sem medir."

⚙️ `python3 -m unittest discover -s tests -t .` → 8 testes, OK.

## 6. Regra e skill do agente

🧠 Escreva o que ele nunca faz (apagar o bruto, instalar sem ok, copiar conteúdo da referência) e a condição de pronto
(saída APROVADO). Veja `.agents/rules/reels.md`.

## 7. Usar

⚙️ `python3 ferramentas/nova_pasta.py ~/meus-reels` · 🤖 prompts 1 a 4 · ⚙️ `checar_reel.py` · 🧠 publicar.

## Agendamento

Não há: o kit roda quando você pede. Cuidados em [`CUIDADOS.md`](CUIDADOS.md).
