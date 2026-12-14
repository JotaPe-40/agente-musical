"""Testes do conferidor de transposição. Rode com: python3 -m unittest discover testes"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from conferir_transposicao import conferir, ler_acorde  # noqa: E402


class TestLerAcorde(unittest.TestCase):
    def test_basicos(self):
        self.assertEqual(ler_acorde("C"), (0, "", None))
        self.assertEqual(ler_acorde("C#m"), (1, "m", None))
        self.assertEqual(ler_acorde("Bbmaj7"), (10, "maj7", None))
        self.assertEqual(ler_acorde("D/F#"), (2, "", 6))

    def test_simbolos_unicode(self):
        self.assertEqual(ler_acorde("F♯m"), (6, "m", None))
        self.assertEqual(ler_acorde("E♭"), (3, "", None))

    def test_invalido(self):
        with self.assertRaises(ValueError):
            ler_acorde("H7")


class TestConferir(unittest.TestCase):
    def test_exemplo_do_plano_g_para_e(self):
        intervalo, erros = conferir("G C D Em", "E A B C#m")
        self.assertEqual(erros, [])
        self.assertEqual(intervalo, 9)  # descer 3 = subir 9

    def test_enarmonia_aceita(self):
        intervalo, erros = conferir("C F G", "Db Gb Ab")
        self.assertEqual(erros, [])
        intervalo2, erros2 = conferir("C F G", "C# F# G#")
        self.assertEqual(erros2, [])
        self.assertEqual(intervalo, intervalo2)

    def test_baixo_invertido(self):
        _, erros = conferir("Am7/G D/F#", "Bm7/A E/G#")
        self.assertEqual(erros, [])

    def test_detecta_acorde_fora(self):
        _, erros = conferir("G C D", "E A C")
        self.assertEqual(len(erros), 1)
        self.assertIn("acorde 3", erros[0])

    def test_detecta_tipo_mudado(self):
        _, erros = conferir("Em", "C#")
        self.assertTrue(any("tipo mudou" in e for e in erros))

    def test_detecta_baixo_errado(self):
        _, erros = conferir("D/F#", "E/G")
        self.assertTrue(any("baixo" in e for e in erros))

    def test_tamanhos_diferentes(self):
        _, erros = conferir("G C", "E")
        self.assertTrue(erros)

    def test_separadores(self):
        _, erros = conferir("G, C | D", "A,D|E")
        self.assertEqual(erros, [])

    def test_sax_alto_mais_nove(self):
        # Banda em E: sax alto em Mi bemol lê em C#.
        intervalo, erros = conferir("E A B", "C# F# G#")
        self.assertEqual(erros, [])
        self.assertEqual(intervalo, 9)


if __name__ == "__main__":
    unittest.main()
