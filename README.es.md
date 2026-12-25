# Reel no Ritmo en Antigravity

[![Reel no Ritmo](guia/assets/banner-es.jpg)](https://inematds.github.io/motor-de-reels/guia/es/)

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

## Cuánto cuesta

La guía y el kit son gratuitos. Para armar el reel usas Antigravity, que tiene un plan gratuito con una cuota que se renueva cada semana (verificado el 17/12/2026). Si se acaba la cuota, esperas o cambias de plan: consulta el precio en el sitio oficial. Medir y verificar no gasta IA.

- **🧠 IA:** El agente de Antigravity revisa qué falta instalar, anota el estilo, escribe el guion y arma el reel. Esto gasta la cuota de tu plan.
- **⚙️ Programa, sin IA:** Crear la carpeta, medir las referencias y verificar el reel se hacen con Python y FFmpeg. HyperFrames y Whisper también quedan instalados en tu computadora.
- **🔌 Servicio externo:** Solo si quieres voz sintética: Edge TTS envía el texto a Microsoft. Es opcional y te pide tu aprobación. El kit no informa el precio; consúltalo en el sitio oficial.

## Qué incluye el kit

Este kit te ayuda a armar reels con la IA al ritmo de los que admiras y a revisar los números antes de publicar, sin tocar una línea de tiempo. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Creador de la carpeta de reels](ferramentas/nova_pasta.py)**: crea la carpeta de trabajo con lugar para grabaciones, referencias y reel final, sin borrar lo que ya cambiaste.
- **[Medidor de estilo](ferramentas/medir_estilo.py)**: mide la duración, los cortes, el volumen y el silencio de los reels de referencia y guarda una hoja de estilo con esos números.
- **[Verificador del reel](ferramentas/checar_reel.py)**: revisa el formato, la duración, el ritmo, el volumen y, si los envías, los subtítulos; al final, muestra si el reel fue aprobado o rechazado.
- **[Reglas del agente](.agents/rules/reels.md)**: le indica a la IA que no toque tus grabaciones, que pida tu aprobación antes de instalar y que use solo el ritmo de la referencia.
- **[Guía de edición](.agents/skills/montar-reel/SKILL.md)**: guía a la IA desde el audio o el tema hasta el reel revisado, con una vista previa para que la apruebes y hasta 3 rondas de corrección.
- **[4 prompts listos](prompts)**: trae las instrucciones para pegar en la IA: conocer la carpeta, ver qué falta instalar, medir el estilo y armar el reel.

**Qué más incluye**

- **[Videos de prueba](exemplos/gerar.py)**: genera tres videos simples, de colores y un tono, para que pruebes el medidor y el verificador sin grabar nada.
- **[Ejemplo de resultado](exemplos/saidas.txt)**: muestra lo que aparece en la pantalla cuando un reel es aprobado y cuando otro, demasiado lento, es rechazado.
- **[Precauciones y límites (en portugués)](CUIDADOS.md)**: explica lo que quedó fuera de las pruebas, lo que el verificador no ve, el límite de uso de Antigravity y cuándo el texto sale de tu computadora.
- **[Playbook (en portugués)](PLAYBOOK.md)**: enseña a construir el kit desde la carpeta vacía, con el orden de los pasos y las instrucciones para la IA.
- **[Pruebas automáticas](tests/test_kit.py)**: revisa, en 12 pruebas, si la medición, la aprobación, los subtítulos y la creación de la carpeta funcionan como deberían.

---

## El proceso, de principio a fin

🧠 tú con el agente · ⚙️ script · 🤖 agente

1. ⚙️ Crea la carpeta con `python3 ferramentas/nova_pasta.py ~/meus-reels` (crea `brutos/`, `referencias/`, `exportacao/`, la regla, la skill y los scripts).
2. 🤖 Abre la carpeta en Antigravity y pega [`prompts/1-pasta.md`](prompts/1-pasta.md).
3. 🤖 Comprueba las herramientas con [`prompts/2-ferramentas.md`](prompts/2-ferramentas.md). Cada instalación requiere tu permiso.
4. 🧠 Pon 2 o 3 reels en `referencias/`.
5. ⚙️ Mide el estilo ejecutando `python3 ferramentas/medir_estilo.py referencias --saida .` dentro de la carpeta.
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
python3 -m unittest discover -s tests -t .     # 12 pruebas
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