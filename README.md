# Reel no Ritmo no Antigravity

[![Reel no Ritmo](guia/assets/banner.jpg)](https://inematds.github.io/motor-de-reels/guia/)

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

## Quanto custa

O guia e o kit são gratuitos. Para montar o reel você usa o Antigravity, que tem plano grátis com cota que renova por semana (conferido em 17/12/2026). Se a cota acabar, você espera ou muda de plano: confira o preço no site oficial. Medir e conferir não gasta IA.

- **🧠 IA:** O agente do Antigravity confere o que falta instalar, anota o estilo, escreve o roteiro e monta o reel. Isso gasta a cota do seu plano.
- **⚙️ Programa, sem IA:** Criar a pasta, medir as referências e conferir o reel rodam com Python e FFmpeg. HyperFrames e Whisper também ficam instalados no seu computador.
- **🔌 Serviço externo:** Só se você quiser voz sintética: o Edge TTS envia o texto para a Microsoft. É opcional e pede o seu ok. O kit não informa preço; confira no site oficial.

## O que vem no kit

Este kit serve para montar reels com a IA no ritmo dos que você admira e conferir os números antes de publicar, sem mexer em linha do tempo. Para isso, você recebe:

**As peças principais**

- **[Criador da pasta de reels](ferramentas/nova_pasta.py)**: cria a pasta de trabalho com lugar para gravações, referências e reel pronto, sem apagar o que você já mudou.
- **[Medidor de estilo](ferramentas/medir_estilo.py)**: mede duração, cortes, volume e silêncio dos reels de referência e grava uma folha de estilo com esses números.
- **[Conferidor do reel](ferramentas/checar_reel.py)**: confere formato, duração, ritmo, volume e, se você enviar, a legenda; no fim, mostra se o reel foi aprovado ou reprovado.
- **[Regras do agente](.agents/rules/reels.md)**: diz à IA para não mexer nas suas gravações, pedir seu ok antes de instalar e usar só o ritmo da referência.
- **[Roteiro de montagem](.agents/skills/montar-reel/SKILL.md)**: guia a IA do áudio ou tema até o reel conferido, com prévia para você aprovar e até 3 voltas de correção.
- **[4 prompts prontos](prompts)**: traz os pedidos para colar na IA: conhecer a pasta, ver o que falta instalar, medir o estilo e montar o reel.

**O que vem junto**

- **[Vídeos de teste](exemplos/gerar.py)**: gera três vídeos simples, de cores e um tom, para você experimentar o medidor e o conferidor sem gravar nada.
- **[Exemplo de resultado](exemplos/saidas.txt)**: mostra o que aparece na tela quando um reel é aprovado e quando outro, lento demais, é reprovado.
- **[Cuidados e limites](CUIDADOS.md)**: explica o que não foi testado, o que o conferidor não vê, a cota do Antigravity e quando o texto sai do computador.
- **[Playbook](PLAYBOOK.md)**: ensina a construir o kit desde a pasta vazia, com a ordem das etapas e os pedidos para a IA.
- **[Testes automáticos](tests/test_kit.py)**: confere, em 12 testes, se a medição, a aprovação, a legenda e a criação da pasta funcionam como deveriam.

---

## O processo, do início ao fim

🧠 você com o agente · ⚙️ script · 🤖 agente

1. ⚙️ Criar a pasta: `python3 ferramentas/nova_pasta.py ~/meus-reels` (cria `brutos/`, `referencias/`, `exportacao/`, a regra, a skill e os scripts).
2. 🤖 Abrir a pasta no Antigravity e colar [`prompts/1-pasta.md`](prompts/1-pasta.md).
3. 🤖 Conferir as ferramentas com [`prompts/2-ferramentas.md`](prompts/2-ferramentas.md). Cada instalação pede o seu ok.
4. 🧠 Pôr 2 ou 3 reels em `referencias/`.
5. ⚙️ Medir o estilo (dentro da pasta): `python3 ferramentas/medir_estilo.py referencias --saida .`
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
python3 -m unittest discover -s tests -t .     # 12 testes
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
