#!/usr/bin/env python3
"""Confere se uma lista de acordes foi transposta pelo mesmo intervalo.

Uso:
    python3 testes/conferir_transposicao.py "G G7 C Em D/F#" "E E7 A C#m B/D#"

Os acordes podem vir separados por espaço, vírgula ou barra vertical.
Confere duas coisas em cada par:
  1. a fundamental (e o baixo, em acordes como D/F#) andou o mesmo número
     de semitons que o primeiro acorde;
  2. o tipo do acorde (m, 7, maj7, sus4...) não mudou.

Sai com código 0 se tudo bate e 1 se encontrar erro.
Só usa a biblioteca padrão do Python.
"""

import re
import sys

NOTAS = {
    "C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11,
}

ACORDE = re.compile(r"^([A-G])([#b]?)([^/]*)(?:/([A-G])([#b]?))?$")


def normalizar(texto):
    return texto.replace("♯", "#").replace("♭", "b").strip()


def nota_para_numero(letra, acidente):
    valor = NOTAS[letra]
    if acidente == "#":
        valor += 1
    elif acidente == "b":
        valor -= 1
    return valor % 12


def ler_acorde(texto):
    """Devolve (fundamental, tipo, baixo ou None)."""
    m = ACORDE.match(normalizar(texto))
    if not m:
        raise ValueError(f"não entendi o acorde '{texto}'")
    letra, acidente, tipo, baixo_letra, baixo_acidente = m.groups()
    fundamental = nota_para_numero(letra, acidente)
    baixo = None
    if baixo_letra:
        baixo = nota_para_numero(baixo_letra, baixo_acidente or "")
    return fundamental, tipo, baixo


def separar(lista):
    return [p for p in re.split(r"[\s,|]+", normalizar(lista)) if p]


def conferir(original, adaptada):
    """Devolve (intervalo, lista de erros)."""
    a = separar(original)
    b = separar(adaptada)
    erros = []
    if len(a) != len(b):
        erros.append(f"as listas têm tamanhos diferentes ({len(a)} e {len(b)})")
        return None, erros
    if not a:
        erros.append("nenhum acorde informado")
        return None, erros

    intervalo = None
    for i, (x, y) in enumerate(zip(a, b), start=1):
        try:
            fx, tx, bx = ler_acorde(x)
            fy, ty, by = ler_acorde(y)
        except ValueError as e:
            erros.append(f"acorde {i}: {e}")
            continue
        passo = (fy - fx) % 12
        if intervalo is None:
            intervalo = passo
        if passo != intervalo:
            erros.append(
                f"acorde {i}: {x} -> {y} andou {passo} semitons, "
                f"mas o primeiro andou {intervalo}"
            )
        if tx != ty:
            erros.append(f"acorde {i}: o tipo mudou de '{tx}' para '{ty}' ({x} -> {y})")
        if (bx is None) != (by is None):
            erros.append(f"acorde {i}: o baixo sumiu ou apareceu ({x} -> {y})")
        elif bx is not None and (by - bx) % 12 != intervalo:
            erros.append(f"acorde {i}: o baixo de {x} -> {y} não andou {intervalo} semitons")
    return intervalo, erros


def descrever(intervalo):
    if intervalo == 0:
        return "mesmo tom"
    descer = 12 - intervalo
    return f"subiu {intervalo} semitons (ou desceu {descer})"


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    intervalo, erros = conferir(argv[1], argv[2])
    if erros:
        print("ERRO na transposição:")
        for e in erros:
            print(" -", e)
        return 1
    print(f"OK: todos os acordes andaram igual; {descrever(intervalo)}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
