import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))

import checar_reel  # noqa: E402
import medir_estilo  # noqa: E402
import nova_pasta  # noqa: E402
from comum import ErroDeMedida, medir  # noqa: E402

sys.path.insert(0, str(RAIZ / "exemplos"))
from gerar import gerar  # noqa: E402


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "precisa do FFmpeg")
class ComVideo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        gerar(cls.tmp)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_conta_os_cortes_conhecidos(self):
        m = medir(self.tmp / "referencia.mp4")
        self.assertEqual(len(m["cortes"]), 5)
        self.assertAlmostEqual(m["cena_media"], 2.0, delta=0.1)
        self.assertEqual((m["largura"], m["altura"]), (1080, 1920))

    def test_reel_no_estilo_passa_e_reel_lento_reprova(self):
        estilo = medir_estilo.resumir([medir(self.tmp / "referencia.mp4")])
        caminho = self.tmp / "estilo.json"
        caminho.write_text(json.dumps(estilo))
        self.assertEqual(checar_reel.main([str(self.tmp / "reel-bom.mp4"), "--estilo", str(caminho),
                                           "--legenda", str(self.tmp / "reel-bom.srt")]), 0)
        self.assertEqual(checar_reel.main([str(self.tmp / "reel-lento.mp4"), "--estilo", str(caminho)]), 1)

    def test_nao_sobrescreve_folha_anotada(self):
        destino = self.tmp / "projeto"
        ref = str(self.tmp / "referencia.mp4")
        self.assertEqual(medir_estilo.main([ref, "--saida", str(destino)]), 0)
        self.assertEqual(medir_estilo.main([ref, "--saida", str(destino)]), 2)

    def test_folha_vazia_nao_aprova(self):
        vazia = self.tmp / "vazia.json"
        vazia.write_text("{}")
        self.assertEqual(checar_reel.main([str(self.tmp / "reel-lento.mp4"), "--estilo", str(vazia)]), 2)

    def test_video_em_pe_com_rotacao(self):
        deitado, girado = self.tmp / "deitado.mp4", self.tmp / "girado.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=s=1920x1080:d=1", str(deitado)], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-display_rotation", "90", "-i", str(deitado), "-c", "copy",
                        str(girado)], check=True)
        m = medir(girado)
        self.assertEqual((m["largura"], m["altura"]), (1080, 1920))

    def test_pasta_de_referencias_aceita_mov(self):
        pasta = self.tmp / "refs"
        pasta.mkdir(exist_ok=True)
        shutil.copy(self.tmp / "referencia.mp4", pasta / "a.MOV")
        self.assertEqual(medir_estilo.main([str(pasta), "--saida", str(self.tmp / "p2")]), 0)

    def test_arquivo_que_nao_e_video(self):
        ruim = self.tmp / "ruim.mp4"
        ruim.write_text("isto não é vídeo")
        with self.assertRaises(ErroDeMedida):
            medir(ruim)


class SemVideo(unittest.TestCase):
    def test_bloco_sem_horario_reprova(self):
        srt = "1\n00:00:00,000 --> 00:00:02,000\noi\n\n2\nlinha solta sem horário\n"
        self.assertEqual(len(checar_reel.checar_legenda(checar_reel.ler_srt(srt), 10)), 1)

    def test_legenda_longa_e_rapida_reprova(self):
        srt = "1\n00:00:00,000 --> 00:00:00,500\nesta linha é comprida demais para caber na tela do celular\n"
        erros = checar_reel.checar_legenda(checar_reel.ler_srt(srt), 10)
        self.assertEqual(len(erros), 2)

    def test_legenda_vazia_reprova(self):
        self.assertTrue(checar_reel.checar_legenda([], 10))

    def test_nova_pasta_nao_apaga_o_que_mudou(self):
        with tempfile.TemporaryDirectory() as t:
            destino, novos = nova_pasta.criar(t)
            self.assertEqual(len(novos), len(nova_pasta.COPIAS))
            regra = destino / ".agents/rules/reels.md"
            regra.write_text("minha regra")
            self.assertEqual(nova_pasta.criar(t)[1], [])
            self.assertEqual(regra.read_text(), "minha regra")

    def test_copia_roda_sozinha(self):
        with tempfile.TemporaryDirectory() as t:
            nova_pasta.criar(t)
            p = subprocess.run([sys.executable, "ferramentas/checar_reel.py", "--help"], cwd=t, capture_output=True)
            self.assertEqual(p.returncode, 0, p.stderr)


if __name__ == "__main__":
    unittest.main()
