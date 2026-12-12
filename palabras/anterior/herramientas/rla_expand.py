#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0. If a copy of the MPL was not
# distributed with this file, You can obtain one at https://mozilla.org/MPL/2.0/. (Ver ../LICENSE-RLA-ES.md.)
"""
Expande los lemas de RLA-ES (Recursos Lingüísticos Abiertos del Español, https://github.com/sbosio/rla-es) a todas
sus formas, aplicando las reglas de afijos de Hunspell que trae el propio proyecto (hace lo que `unmunch`).

RLA-ES se distribuye con triple licencia (GPL 3+, LGPL 3+ o MPL 1.1 o posterior). Lobulín la usa bajo la MPL 2.0:
la lista derivada (`HiveAcceptedData.kt`) queda bajo la MPL 2.0 y su fuente es pública (ver `LICENSE-RLA-ES.md`).

Solo lee los ficheros de palabras y afijos (texto): no ejecuta nada del proyecto descargado.
"""
import re
from pathlib import Path

# Listas de `ortografia/palabras/RAE` que no aportan palabras sueltas actuales.
SKIP = {"Expresiones.txt", "Frases.txt", "Locuciones.txt", "VerbosAnticuadosDesusados.txt"}


class Affix:
    def __init__(self, kind, flag, cross, strip, add, cont, cond):
        self.kind, self.flag, self.cross = kind, flag, cross
        self.strip = "" if strip == "0" else strip
        self.add = "" if add == "0" else add
        self.cont = cont
        pattern = "." if cond == "." else cond
        self.cond = re.compile((pattern + "$") if kind == "SFX" else ("^" + pattern))

    def apply(self, word):
        if self.kind == "SFX":
            if not self.cond.search(word) or (self.strip and not word.endswith(self.strip)):
                return None
            base = word[: len(word) - len(self.strip)] if self.strip else word
            return base + self.add
        if not self.cond.search(word) or (self.strip and not word.startswith(self.strip)):
            return None
        return self.add + word[len(self.strip):]


def read_affixes(path: Path):
    rules: dict[str, list[Affix]] = {}
    cross: dict[tuple[str, str], bool] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        parts = line.split("#", 1)[0].split()
        if len(parts) < 4 or parts[0] not in ("PFX", "SFX"):
            continue
        kind, flag = parts[0], parts[1]
        if (kind, flag) not in cross:  # cabecera: PFX|SFX bandera Y|N número
            cross[(kind, flag)] = parts[2] == "Y"
            continue
        add, _, cont = parts[3].partition("/")
        cond = parts[4] if len(parts) > 4 else "."
        rules.setdefault(flag, []).append(Affix(kind, flag, cross[(kind, flag)], parts[2], add, cont, cond))
    return rules


def expand(lemma: str, flags: str, rules) -> set[str]:
    """Todas las formas de un lema: sufijos (con un segundo sufijo encadenado), prefijos y su producto cruzado."""
    out = {lemma}
    suffixed = []
    for f in flags:
        for a in rules.get(f, ()):
            if a.kind != "SFX":
                continue
            w = a.apply(lemma)
            if w is None:
                continue
            out.add(w)
            suffixed.append((w, a.cross))
            for f2 in a.cont:
                for b in rules.get(f2, ()):
                    if b.kind == "SFX":
                        w2 = b.apply(w)
                        if w2 is not None:
                            out.add(w2)
    for f in flags:
        for a in rules.get(f, ()):
            if a.kind != "PFX":
                continue
            w = a.apply(lemma)
            if w is not None:
                out.add(w)
            if a.cross:
                for s, cross in suffixed:
                    if cross:
                        w = a.apply(s)
                        if w is not None:
                            out.add(w)
    return out


def all_forms(ortografia: Path) -> set[str]:
    rules = read_affixes(ortografia / "afijos" / "afijos.txt")
    files = sorted(p for p in (ortografia / "palabras" / "RAE").glob("*.txt") if p.name not in SKIP)
    files += sorted((ortografia / "palabras" / "RAE" / "l10n" / "es_ES").glob("*.txt"))
    words: set[str] = set()
    for path in files:
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.split("#", 1)[0].strip()
            if not line or " " in line:
                continue
            lemma, _, flags = line.partition("/")
            if lemma[:1].isupper():  # nombres propios
                continue
            words |= expand(lemma, flags, rules)
    return words
