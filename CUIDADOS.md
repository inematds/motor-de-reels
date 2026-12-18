# Cuidados antes de começar

Fontes conferidas em 17/12/2026.

## 1. Este kit não testou o Antigravity

O Antigravity não está instalado na máquina onde o kit foi feito. O que foi testado são os scripts em Python
(`medir_estilo.py`, `checar_reel.py`, `nova_pasta.py`) com vídeos sintéticos gerados por `exemplos/gerar.py`
(saída real em `exemplos/saidas.txt`). Onde o app guarda regras (`.agents/rules/`) e skills (`.agents/skills/`) vem da
documentação oficial: [Rules](https://antigravity.google/docs/rules) e [Skills](https://antigravity.google/docs/skills).

## 2. "De graça" tem limite

O Antigravity tem plano grátis, com cota que renova por semana; modelos e recursos variam por plano
([Plans](https://antigravity.google/docs/plans)). HyperFrames é código aberto (Apache 2.0) e roda no seu computador,
e pede Node.js 22.19 ou mais novo e FFmpeg ([README oficial](https://github.com/heygen-com/hyperframes)).

## 3. Edge TTS envia o seu texto para fora

`edge-tts` usa o serviço de voz online da Microsoft ([README](https://github.com/rany2/edge-tts)). O texto do roteiro
sai do seu computador. Gravar a própria voz evita isso.

## 4. Da referência sai o ritmo, não o conteúdo

Use como referência vídeos seus ou que você possa baixar. O `medir_estilo.py` guarda só números (duração, cortes,
volume). Não copie fala, texto na tela, imagem, música nem efeito sonoro de outra pessoa.

## 5. O que o conferidor não vê

`checar_reel.py` mede formato, duração, ritmo de cortes, volume e legenda. Ele **não** julga se o vídeo é bom, se o
texto está certo ou se a música tem licença. Assista inteiro antes de publicar. A detecção de corte pode perder
transições suaves (dissolver, zoom contínuo): se o número parecer errado, ajuste `--limiar`.
