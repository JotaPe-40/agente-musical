"""Testes da ferramenta de transposição e da página (mesma lógica em JS)."""

import json
import os
import shutil
import subprocess
import sys
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "ferramentas"))

import transpor  # noqa: E402

CIFRA = """[Intro] G  C  D  Em

G              C        G
Amazing grace, how sweet the sound
       G            D
That saved a wretch like me
Riff: | G | G7 | C/G | D/F# |
[Em]Amazing [C]grace
Refrão: Am7/G  F#m7(b5)  B7(4)  E7(9)  Cadd9  Dsus4  G7M x2
e|---3---|
E eu cantei bem
Bem que eu queria"""

TAB = """[Riff] F#m
E|-2------4-----------5------4-|
B|-2------4-----------5------4-|
G|-2------4-----------6------4-|
D|-4---2--4--2--------4---2--4-|
A|---4---------4-2-4----4------|
E|-----------------------------|
Baixo:
G|--------------|
D|-------4---2--|
A|-0--0------0--|
E|-------------3|
Bateria:
CR|x-----------|
HH|--x-x-x-x-x-|
SN|------o-----|
BD|o-----o-o---|"""

EXEMPLOS = [CIFRA, TAB, "F Bb C Dm", "Bbm Ebm F7", "C#m A E B", "[Refrão]\nD  A/C#  Bm  G"]


class TesteAcordes(unittest.TestCase):
    def t(self, acorde, n, bemois=False):
        return transpor.transpor_acorde(acorde, n, bemois)

    def test_mantem_tipo_e_baixo(self):
        self.assertEqual(self.t("Am7/G", 2), "Bm7/A")
        self.assertEqual(self.t("F#m7(b5)", 2), "G#m7(b5)")
        self.assertEqual(self.t("Bb7M", 2, True), "C7M")
        self.assertEqual(self.t("E7(9)", -4), "C7(9)")

    def test_palavras_nao_sao_acordes(self):
        for palavra in ["Bem", "E,", "Amazing", "Dó", "Eu", "Refrão:"]:
            self.assertFalse(transpor.e_acorde(palavra), palavra)

    def test_linha_de_letra_fica_igual(self):
        saida = transpor.transpor_texto(CIFRA, 5)
        self.assertIn("E eu cantei bem", saida)
        self.assertIn("Amazing grace, how sweet the sound", saida)
        self.assertIn("e|---8---|", saida)  # a casa da tablatura também sobe

    def test_g_para_e(self):
        saida = transpor.transpor_texto(CIFRA, -3)
        self.assertIn("[Intro] E  A  B  C#m", saida)
        self.assertIn("| E | E7 | A/E | B/D# |", saida)
        self.assertIn("[C#m]Amazing [A]grace", saida)

    def test_alinhamento_sobre_a_letra(self):
        saida = transpor.transpor_texto("G              C        G\nAmazing grace, how sweet the sound", -3)
        self.assertEqual(saida.split("\n")[0], "E              A        E")

    def test_grafia_automatica(self):
        self.assertEqual(transpor.transpor_texto("G C D", -2), "F Bb C")
        self.assertEqual(transpor.transpor_texto("C F G", 1), "Db Gb Ab")
        self.assertEqual(transpor.transpor_texto("Am Dm E", 1), "Bbm Ebm F")
        self.assertEqual(transpor.transpor_texto("Am Dm E", 4), "C#m F#m G#")
        self.assertEqual(transpor.transpor_texto("G C D", -2, "sustenidos"), "F A# C")

    def test_ida_e_volta(self):
        for n in range(-11, 12):
            # Sem tablatura: uma casa que passaria de zero sobe uma oitava.
            ida = transpor.transpor_texto(CIFRA, n, "sustenidos", tabs=False)
            volta = transpor.transpor_texto(ida, -n, "sustenidos", tabs=False)
            original = transpor.transpor_texto(CIFRA, 0, "sustenidos", tabs=False)
            # Os espaços podem mudar quando um acorde cresce e depois encolhe.
            self.assertEqual([l.split() for l in volta.split("\n")],
                             [l.split() for l in original.split("\n")])

    def test_tab_soma_as_casas(self):
        saida = transpor.transpor_texto(TAB, 5).split("\n")
        self.assertEqual(saida[0], "[Riff] Bm")
        self.assertTrue(saida[1].startswith("E|-7------9-"))
        self.assertIn("HH|--x-x-x-x-x-|", saida)  # bateria não muda

    def test_tab_fica_alinhada(self):
        for n in range(-11, 12):
            linhas = transpor.transpor_texto(TAB, n).split("\n")
            guitarra = linhas[1:7]
            self.assertEqual(len({len(l) for l in guitarra}), 1, (n, guitarra))
            baixo = linhas[8:12]
            self.assertEqual(len({len(l) for l in baixo}), 1, (n, baixo))

    def test_tab_sem_casa_negativa(self):
        saida = transpor.transpor_texto("E|-0--2--|\nB|-1--3--|", -2)
        self.assertNotIn("-1-", saida.replace("B|-1", ""))
        self.assertEqual(saida, "E|-10--12--|\nB|-11--13--|")

    def test_capo(self):
        self.assertEqual(transpor.casa_do_capo("B", "A"), 2)
        self.assertEqual(transpor.casa_do_capo("E", "C"), 4)
        self.assertEqual(transpor.casa_do_capo("G", "G"), 0)

    def test_sax_alto(self):
        saida = subprocess.run(
            [sys.executable, os.path.join(RAIZ, "ferramentas", "transpor.py"), "--de", "C", "--instrumento", "sax-alto"],
            input="C F G", capture_output=True, text=True, check=True,
        )
        self.assertEqual(saida.stdout.strip(), "A D E")


@unittest.skipUnless(shutil.which("node"), "node não instalado")
class TestePaginaIgualAoPython(unittest.TestCase):
    def test_mesmo_resultado(self):
        casos = []
        for texto in EXEMPLOS:
            for n in range(-11, 12):
                for grafia in ("auto", "bemois", "sustenidos"):
                    casos.append({"texto": texto, "n": n, "grafia": grafia})
        script = (
            "const T=require(process.argv[1]);let d='';process.stdin.on('data',c=>d+=c);"
            "process.stdin.on('end',()=>{const casos=JSON.parse(d);"
            "console.log(JSON.stringify(casos.map(c=>T.transporTexto(c.texto,c.n,c.grafia))));});"
        )
        r = subprocess.run(
            ["node", "-e", script, os.path.join(RAIZ, "docs", "transpor.js")],
            input=json.dumps(casos), capture_output=True, text=True, check=True,
        )
        js = json.loads(r.stdout)
        for caso, saida_js in zip(casos, js):
            esperado = transpor.transpor_texto(caso["texto"], caso["n"], caso["grafia"])
            self.assertEqual(saida_js, esperado, caso)


if __name__ == "__main__":
    unittest.main()
