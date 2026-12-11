#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0. If a copy of the MPL was not
# distributed with this file, You can obtain one at https://mozilla.org/MPL/2.0/. (Ver ../LICENSE-RLA-ES.md.)
"""
Construye la lista de palabras ACEPTADAS de Panal (`HiveAcceptedData.kt`) a partir de RLA-ES.

Panal usa dos listas:
- Las palabras del panal (`HiveWordData.kt`, de `build_wordlist.py`): propias del proyecto y comunes. Forman los
  paneles, el total de puntos y las estrellas. Son PARTE DEL GENERADOR (cambiarlas obliga a subir la versión).
- Las aceptadas (este script): cualquier otra palabra correcta que encaje en un panel. Se aceptan y suman puntos,
  pero no forman parte del puzle, así que cambiarlas NO cambia los paneles ni obliga a subir la versión.

Solo se guardan las palabras que pueden salir en algún panal: 4 letras o más y con sus letras dentro de alguno de
los conjuntos de 7 letras con pangrama de la lista del panal. Si esa lista cambia, hay que volver a generar esta.

Fuente: RLA-ES (https://github.com/sbosio/rla-es), usada bajo la MPL 2.0. La lista generada queda bajo la MPL 2.0
(ver `LICENSE-RLA-ES.md` en el módulo).

Uso:  git clone --depth 1 https://github.com/sbosio/rla-es.git /ruta/rla-es
      python3 build_accepted.py /ruta/rla-es <ruta/HiveAcceptedData.kt>
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_wordlist  # noqa: E402
import rla_expand  # noqa: E402

LETTERS = build_wordlist.LETTERS


def mask(word: str) -> int:
    m = 0
    for c in word:
        m |= 1 << LETTERS.index(c)
    return m


def accepted(rla: Path) -> list[str]:
    common = build_wordlist.build()
    in_panel = set(common)
    sets = sorted({mask(w) for w in common if bin(mask(w)).count("1") == 7})
    words = set()
    for form in rla_expand.all_forms(rla / "ortografia"):
        w = build_wordlist.norm(form)
        if len(w) < 4 or w in in_panel or not all(c in LETTERS for c in w):
            continue
        m = mask(w)
        if bin(m).count("1") <= 7 and any(m & s == m for s in sets):
            words.add(w)
    return sorted(words)


def emit(words: list[str], revision: str, path: str):
    chunks, cur, size = [], [], 0
    for w in words:
        cur.append(w)
        size += len(w.encode("utf-8")) + 1
        if size > 20000:
            chunks.append(" ".join(cur))
            cur, size = [], 0
    if cur:
        chunks.append(" ".join(cur))
    out = [
        "/*",
        " * This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0. If a copy of the MPL",
        " * was not distributed with this file, You can obtain one at https://mozilla.org/MPL/2.0/.",
        " *",
        " * GENERADO por tools/build_accepted.py a partir de RLA-ES (https://github.com/sbosio/rla-es,",
        f" * revisión {revision}). No editar a mano. Ver LICENSE-RLA-ES.md en este módulo.",
        " */",
        "package com.rovxlab.lobulin.games.hive",
        "",
        "internal object HiveAcceptedData {",
        "    /** Palabras normalizadas (minúsculas, sin tildes, con ñ), separadas por espacios y en orden alfabético. */",
        "    val CHUNKS: List<String> = listOf(",
    ]
    out += ['        "' + c + '",' for c in chunks]
    out += ["    )", "}", ""]
    Path(path).write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    rla, target = Path(sys.argv[1]), sys.argv[2]
    rev = subprocess.run(["git", "-C", str(rla), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    words = accepted(rla)
    emit(words, rev or "desconocida", target)
    print("escrito", target, len(words), "palabras")
