# Motor de reels en Antigravity

[![Motor de reels](guia/assets/banner-es.jpg)](https://inematds.github.io/motor-de-reels/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 Guía de uso **https://inematds.github.io/motor-de-reels/guia/es/**

## Qué es

Un kit gratuito para montar reels conversando con Google Antigravity, al ritmo de los videos que admiras. Pones
los reels de referencia en una carpeta, el kit mide sus cortes y su volumen y guarda una hoja de estilo que el agente
sigue. Antes de publicar, una herramienta de comprobación te dice si tu reel se ajusta al ritmo. Sirve para quienes publican por su cuenta y
no quieren trabajar con una línea de tiempo. Necesitas una computadora con Python 3 y FFmpeg. Para montar los reels,
también necesitas Antigravity, HyperFrames y Whisper.

## Empieza pidiéndoselo a la IA

```
Descarga https://github.com/inematds/motor-de-reels, lee el README y el CUIDADOS.md, crea mi carpeta de reels
y dime qué falta instalar. No instales nada sin mi permiso.
```

---

## El proceso, de principio a fin

🧠 tú con el agente · ⚙️ script · 🤖 agente

1. ⚙️ Crea la carpeta con `python3 ferramentas/nova_pasta.py ~/meus-reels` (crea `brutos/`, `referencias/`, `exportacao/`, la regla, la skill y los scripts).
2. 🤖 Abre la carpeta en Antigravity y pega [`prompts/1-pasta.md`](prompts/1-pasta.md).
3. 🤖 Comprueba las herramientas con [`prompts/2-ferramentas.md`](prompts/2-ferramentas.md). Cada instalación requiere tu permiso.
4. 🧠 Pon 2 o 3 reels en `referencias/`.
5. ⚙️ Mide el estilo ejecutando `python3 ferramentas/medir_estilo.py referencias/*.mp4 --saida .` dentro de la carpeta.
6. 🧠 Lee y completa `.agents/rules/estilo.md` ([`prompts/3-estilo.md`](prompts/3-estilo.md)).
7. 🤖 Monta el reel con [`prompts/4-reel.md`](prompts/4-reel.md) y aprueba la vista previa.
8. ⚙️ Comprueba el reel con `python3 ferramentas/checar_reel.py exportacao/reel.mp4 --estilo estilo.json --legenda exportacao/reel.srt`.
9. 🧠 Mira el reel completo y publícalo.

## Instalación técnica

Los scripts requieren Python 3 y FFmpeg (`ffmpeg`, `ffprobe`). No necesitan paquetes pip.
Para montar los reels necesitas Antigravity, Node.js 22.19+, HyperFrames y Whisper.

```bash
git clone https://github.com/inematds/motor-de-reels
cd motor-de-reels
python3 -m unittest discover -s tests -t .     # 8 pruebas
python3 exemplos/gerar.py /tmp/exemplo-reels   # videos sintéticos para hacer pruebas
python3 ferramentas/medir_estilo.py /tmp/exemplo-reels/referencia.mp4 --saida /tmp/exemplo-reels
python3 ferramentas/checar_reel.py /tmp/exemplo-reels/reel-bom.mp4 --estilo /tmp/exemplo-reels/estilo.json --legenda /tmp/exemplo-reels/reel-bom.srt
```

| Archivo | Qué hace |
|---|---|
| `ferramentas/nova_pasta.py` | crea la carpeta de trabajo sin sobrescribir tus cambios |
| `ferramentas/medir_estilo.py` | mide las referencias y guarda `estilo.json` y la hoja de estilo |
| `ferramentas/checar_reel.py` | comprueba el formato 9:16, la duración, el ritmo, el volumen y los subtítulos y devuelve 0, 1 o 2 |
| `.agents/rules/`, `.agents/skills/` | regla y skill que lee el agente |
| `exemplos/saidas.txt` | salida real de un reel que pasó la comprobación y otro que falló |

Consulta los límites y las precauciones en [`CUIDADOS.md`](CUIDADOS.md). Sigue [`PLAYBOOK.md`](PLAYBOOK.md) para construir el kit desde cero.