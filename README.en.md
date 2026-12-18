# Reel Editing Kit for Antigravity

[![Motor de reels](guia/assets/banner-en.jpg)](https://inematds.github.io/motor-de-reels/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 User guide: **https://inematds.github.io/motor-de-reels/guia/en/**

## What it is

A free kit for editing reels by chatting with Google Antigravity and matching the pacing of videos you admire. You put
reference reels in a folder, and the kit analyzes their cuts and audio levels to write a style sheet the agent
follows. Before you publish, a checker tells you whether your reel matches the reference pacing. It’s for solo creators
who want to edit without working on a timeline. You’ll need a computer with Python 3 and FFmpeg. To edit reels, you’ll
also need Antigravity, HyperFrames, and Whisper.

## Start by asking the AI

```
Download https://github.com/inematds/motor-de-reels, read the README and CUIDADOS.md, create my reels folder,
and tell me what I still need to install. Ask for my approval before installing anything.
```

---

## The process from start to finish

🧠 you with the agent · ⚙️ script · 🤖 agent

1. ⚙️ Create the folder with `python3 ferramentas/nova_pasta.py ~/meus-reels` (this creates `brutos/`, `referencias/`, `exportacao/`, the rule, the skill, and the scripts).
2. 🤖 Open the folder in Antigravity and paste the contents of [`prompts/1-pasta.md`](prompts/1-pasta.md).
3. 🤖 Check the tools with [`prompts/2-ferramentas.md`](prompts/2-ferramentas.md). Each installation requires your approval.
4. 🧠 Put 2 or 3 reels in `referencias/`.
5. ⚙️ Measure the style from inside the folder with `python3 ferramentas/medir_estilo.py referencias/*.mp4 --saida .`
6. 🧠 Read and complete `.agents/rules/estilo.md` ([`prompts/3-estilo.md`](prompts/3-estilo.md)).
7. 🤖 Edit the reel using [`prompts/4-reel.md`](prompts/4-reel.md) and approve the preview.
8. ⚙️ Check the reel with `python3 ferramentas/checar_reel.py exportacao/reel.mp4 --estilo estilo.json --legenda exportacao/reel.srt`
9. 🧠 Watch the whole reel and publish it.

## Technical setup

The scripts require Python 3 and FFmpeg (`ffmpeg`, `ffprobe`). No pip packages are required.
To edit reels, you’ll need Antigravity, Node.js 22.19+, HyperFrames, and Whisper.

```bash
git clone https://github.com/inematds/motor-de-reels
cd motor-de-reels
python3 -m unittest discover -s tests -t .     # 8 tests
python3 exemplos/gerar.py /tmp/exemplo-reels   # synthetic videos to try out the kit
python3 ferramentas/medir_estilo.py /tmp/exemplo-reels/referencia.mp4 --saida /tmp/exemplo-reels
python3 ferramentas/checar_reel.py /tmp/exemplo-reels/reel-bom.mp4 --estilo /tmp/exemplo-reels/estilo.json --legenda /tmp/exemplo-reels/reel-bom.srt
```

| File | What it does |
|---|---|
| `ferramentas/nova_pasta.py` | creates the working folder without overwriting your changes |
| `ferramentas/medir_estilo.py` | analyzes the reference reels and writes `estilo.json` and the style sheet |
| `ferramentas/checar_reel.py` | checks the 9:16 aspect ratio, duration, pacing, audio level, and captions, and exits with code 0, 1, or 2 |
| `.agents/rules/`, `.agents/skills/` | contain the rule and skill the agent reads |
| `exemplos/saidas.txt` | shows actual checker output for one reel that passed and one that failed |

See [`CUIDADOS.md`](CUIDADOS.md) for limitations and precautions. To build the kit from scratch, see [`PLAYBOOK.md`](PLAYBOOK.md).