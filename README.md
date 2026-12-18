# Motor de reels no Antigravity

[![Motor de reels](guia/assets/banner.jpg)](https://inematds.github.io/motor-de-reels/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 Guia de uso: **https://inematds.github.io/motor-de-reels/guia/**

## O que é

Um kit gratuito para montar reels conversando com o Google Antigravity, no ritmo dos vídeos que você admira. Você põe
os reels de referência numa pasta, o kit mede os cortes e o volume deles e grava uma folha de estilo que o agente
segue. Antes de publicar, um conferidor diz se o seu reel ficou dentro do ritmo. Serve para quem publica sozinho e não
quer mexer em linha do tempo. Precisa de um computador com Python 3 e FFmpeg; para montar, também do Antigravity, do
HyperFrames e do Whisper.

## Comece pedindo à IA

```
Baixe https://github.com/inematds/motor-de-reels, leia o README e o CUIDADOS.md, crie a minha pasta de reels
e me diga o que falta instalar. Não instale nada sem o meu ok.
```

---

## O processo, do início ao fim

🧠 você com o agente · ⚙️ script · 🤖 agente

1. ⚙️ Criar a pasta: `python3 ferramentas/nova_pasta.py ~/meus-reels` (cria `brutos/`, `referencias/`, `exportacao/`, a regra, a skill e os scripts).
2. 🤖 Abrir a pasta no Antigravity e colar [`prompts/1-pasta.md`](prompts/1-pasta.md).
3. 🤖 Conferir as ferramentas com [`prompts/2-ferramentas.md`](prompts/2-ferramentas.md). Cada instalação pede o seu ok.
4. 🧠 Pôr 2 ou 3 reels em `referencias/`.
5. ⚙️ Medir o estilo (dentro da pasta): `python3 ferramentas/medir_estilo.py referencias/*.mp4 --saida .`
6. 🧠 Ler e completar `.agents/rules/estilo.md` ([`prompts/3-estilo.md`](prompts/3-estilo.md)).
7. 🤖 Montar o reel com [`prompts/4-reel.md`](prompts/4-reel.md); você aprova a prévia.
8. ⚙️ Conferir: `python3 ferramentas/checar_reel.py exportacao/reel.mp4 --estilo estilo.json --legenda exportacao/reel.srt`
9. 🧠 Assistir inteiro e publicar.

## Instalação técnica

Pré-requisitos dos scripts: Python 3 e FFmpeg (`ffmpeg`, `ffprobe`). Sem pacotes pip.
Para montar os reels: Antigravity, Node.js 22.19+, HyperFrames e Whisper.

```bash
git clone https://github.com/inematds/motor-de-reels
cd motor-de-reels
python3 -m unittest discover -s tests -t .     # 8 testes
python3 exemplos/gerar.py /tmp/exemplo-reels   # vídeos sintéticos para experimentar
python3 ferramentas/medir_estilo.py /tmp/exemplo-reels/referencia.mp4 --saida /tmp/exemplo-reels
python3 ferramentas/checar_reel.py /tmp/exemplo-reels/reel-bom.mp4 --estilo /tmp/exemplo-reels/estilo.json --legenda /tmp/exemplo-reels/reel-bom.srt
```

| Arquivo | O que faz |
|---|---|
| `ferramentas/nova_pasta.py` | cria a pasta de trabalho sem sobrescrever o que você mudou |
| `ferramentas/medir_estilo.py` | mede as referências e grava `estilo.json` e a folha de estilo |
| `ferramentas/checar_reel.py` | formato 9:16, duração, ritmo, volume e legenda; sai 0, 1 ou 2 |
| `.agents/rules/`, `.agents/skills/` | regra e skill que o agente lê |
| `exemplos/saidas.txt` | saída real de um reel aprovado e um reprovado |

Limites e cuidados: [`CUIDADOS.md`](CUIDADOS.md). Construir do zero: [`PLAYBOOK.md`](PLAYBOOK.md).
