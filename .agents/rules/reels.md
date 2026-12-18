---
trigger: always_on
---

# Regras dos reels desta pasta

- Pastas: `brutos/` (minha gravação), `referencias/` (reels de estilo), `exportacao/` (reel pronto).
- Antes de montar, leia `.agents/rules/estilo.md`. Se não existir, rode `python3 ferramentas/medir_estilo.py referencias --saida .`.
- Da referência sai só o ritmo. Nunca copie fala, texto na tela, imagem, música ou efeito sonoro de outra pessoa.
- Nunca apague nem altere nada em `brutos/`.
- Antes de instalar qualquer programa, mostre o comando e espere meu ok.
- Antes de enviar texto ou áudio a um serviço online (o Edge TTS envia o texto para a Microsoft), me avise e espere meu ok.
- Mostre a prévia antes de renderizar.
- Depois de renderizar, rode `python3 ferramentas/checar_reel.py <reel> --estilo estilo.json --legenda <srt>`. Só diga "pronto" se a última linha for exatamente `APROVADO` ("APROVADO SEM CONFERIR A LEGENDA" não vale), e cole a saída.
