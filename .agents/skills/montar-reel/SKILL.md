---
name: montar-reel
description: Monta um reel vertical 9:16 a partir de um áudio, gravação ou tema, seguindo a folha de estilo da pasta, e só entrega depois de conferir.
---

# Montar um reel

1. Leia `.agents/rules/reels.md` e `.agents/rules/estilo.md`.
2. Entrada: arquivo em `brutos/` ou um tema. Com tema, escreva o roteiro e espere o ok antes de narrar.
3. Narração: prefira a minha própria voz gravada. Voz sintética online só com meu ok.
4. Legenda: transcreva o áudio final com o Whisper e grave `exportacao/<nome>.srt`, até 2 linhas de 32 letras.
5. Animação: HyperFrames. Cortes e volume: FFmpeg, com o final em -14 LUFS.
6. Mostre a prévia. Só renderize depois do ok, em `exportacao/<nome>.mp4`, 1080x1920.
7. Rode o `ferramentas/checar_reel.py`. Se reprovar, corrija o item apontado e rode de novo. No máximo 3 voltas; depois me mostre o que falta.
