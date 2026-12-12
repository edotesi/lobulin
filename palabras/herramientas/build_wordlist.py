#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0. If a copy of the MPL was not
# distributed with this file, You can obtain one at https://mozilla.org/MPL/2.0/. (Ver ../LICENSE-RLA-ES.md.)
"""
Construye las palabras de Panal (versión 2 del generador) a partir de RLA-ES y una lista de frecuencias.

Salen dos ficheros, los dos PARTE DEL GENERADOR (cambiarlos cambia el puzle de todos: hay que subir
`HiveGame.generatorVersion`):
- `HiveWordData.kt` (MPL 2.0, de RLA-ES): todas las palabras que acepta el juego, agrupadas en FAMILIAS. Una familia
  es un lema con todas sus formas (conjugaciones, plurales, femenino): «ahorrar, ahorrando, ahorré…» o «gato, gata,
  gatos». Una familia puntúa una sola vez. Una forma que es también un lema propio va en su propia familia («ahorro»,
  «pasta»), salvo los femeninos de `TRUE_PAIRS`, que van con su masculino («gata» con «gato»).
- `HiveCommonData.kt` (CC BY-SA 4.0, de la lista de frecuencias): las `COMMON_FAMILIES` familias más frecuentes.
  Solo con ellas se elige y se mide el panal del día (total de puntos, estrellas, pistas y «te faltaban»). El
  jugador no ve la diferencia: cualquier palabra de la lista suma igual.

Las familias de `NOT_COMMON` (nombres, palabras que en los subtítulos salen sobre todo en inglés) y `OFFENSIVE`
(malsonantes) nunca son comunes: se aceptan y suman, pero la app no las enseña por su cuenta.

Solo se guardan las formas que pueden salir en un panal: 4 letras o más y 7 letras distintas como mucho.

Fuentes:
- RLA-ES (https://github.com/sbosio/rla-es), bajo la MPL 2.0 (ver `LICENSE-RLA-ES.md`).
- FrequencyWords de Hermit Dave (https://github.com/hermitdave/FrequencyWords, `content/2018/es/es_50k.txt`, sacada
  de OpenSubtitles), bajo la CC BY-SA 4.0 (ver `LICENSE-FREQUENCYWORDS.md`).

Uso:  git clone --depth 1 https://github.com/sbosio/rla-es.git /ruta/rla-es
      curl -LO https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/es/es_50k.txt
      python3 build_wordlist.py /ruta/rla-es /ruta/es_50k.txt <carpeta de salida> [--stats]
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rla_expand  # noqa: E402

LETTERS = "abcdefghijklmnñopqrstuvwxyz"
ACCENTS = str.maketrans("áàâäéèêëíìîïóòôöúùûü", "aaaaeeeeiiiioooouuuu")
MIN_LENGTH = 4
MAX_LETTERS = 7

# Cuántas familias son comunes (las más frecuentes): las que forman y miden los paneles.
COMMON_FAMILIES = 5000

# Palabras que solo se usan en plural y que RLA-ES guarda en singular («gafa»). Escritas a mano para Lobulín.
PLURAL_ONLY = """
gafas tijeras vacaciones ganas afueras víveres nupcias cosquillas entrañas modales enseres alicates gárgaras comicios
exequias albricias creces andadas celos
""".split()

# Familias que no se tratan como comunes aunque salgan mucho en los subtítulos: nombres y palabras que allí salen
# sobre todo como nombre o en inglés. Escritas a mano para Lobulín, revisando las comunes.
NOT_COMMON = """
adan bren dean deis dele elle gago gray grey home homo inga jane javo lady liza lulu mari mego miss moyo noma nono
paul pepe rafa rafe rain rene romi runo sato sena sera sito somo tell troy true tuya yang york zulu
apolo carla celia dante delio diego dioso garzo grand grant green guido henry jorge leila luisa maria marta mauro
mingo neron pedro ramon roman romeo salso silva simon sport stand susano varga voila volvo weber
atenea libia rita siria
""".split()

# Malsonantes: se aceptan y suman, pero nunca forman parte del panal (la app no las enseña en pistas ni en «te
# faltaban»; así no cuentan como lenguaje soez en la calificación de edad de las tiendas).
OFFENSIVE = """
anal caca cagar cabron cojon cojonudo coño culo follar gilipollas joder ladilla mamon marica maricon mear mierda nazi
orgia ostia hostia pedo pene pipi polla porno porro puta puto semen sexo sexy verga zorra
""".split()

# Femeninos que RLA-ES también trae como sustantivo propio («gata», pero también «pasta», «música» o «tela»). Esos
# van en su propia familia (casi siempre son otra palabra), salvo estos, que sí son el mismo nombre o adjetivo en
# femenino y van con su masculino. Escritos a mano para Lobulín, revisando las parejas comunes.
TRUE_PAIRS = """
abuela bastarda burra cajera carcelera cerda chica chivata cochina colegiala comisaria cortesana cría enemiga esclava
esposa gata gemela guerrera heladera jardinera judía lechera loba loca maestra marinera melliza minera moza niñera
niña notaria paisana perra presidenta prima pupila secretaria sirvienta suegra tenienta torera zapatera gansa pava
mona lora gorda rubia morena hurona galana calva buena mala alta baja negra rica larga llena seca fresca fría dura
gruesa ingenua clara sorda abierta entera absoluta extraña contenta preciosa perezosa gloriosa redonda santa justa
brusca bruta cruda hueca húmeda íntima mutua futura falsa llana blanda barata amarilla blanca
""".split()

# Y estos femeninos van en su propia familia (con su plural) aunque RLA-ES no los traiga como sustantivo: son otra
# palabra.
FALSE_PAIRS = "especia rita siria mostradora mora bolera".split()

# Palabras acabadas en «s» que no son el plural de la palabra sin «s», aunque esa también exista.
NOT_PLURAL = "mientras".split()

# Las conjugaciones irregulares de RLA-ES (`ConjugacionesIrregulares.txt`) vienen sueltas, sin su infinitivo. Cada
# una va con el verbo con el que comparte más letras del principio («estuviese» con «estar»), salvo las que no se
# parecen a su infinitivo, que van aquí por su principio. Escritas a mano para Lobulín.
IRREGULAR_STEMS = {
    "ser": "era eres erais eramos eran eras fue fui sea sean seas seamos seais sois somos soy sido siendo",
    "ir": "iba ibais ibamos iban ibas vamos vais vaya voy vete yendo idos",
    "haber": "habe hube hubi hubo haya hayamos hayan hayas hayais hemos",
    "hacer": "haga hagale hagame hagan hagas hazl hazm hazn hazt hice hizo",
    "dar": "dela dele delo deme denl denm denn deno dense demos dese desel dabais dais deis dimos diste diera diere diese dier dies",
    "decir": "dila dile dilo dime dino disel dirá dire diri",
    "oler": "huel",
    "poder": "pud pued",
    "caber": "quep",
    "erguir": "irg yerg",
    "errar": "yerr",
    "jugar": "jueg",
    "soler": "suel",
    "ver": "veis",
    "oir": "oigal oigam oigan oyel oyem oyen",
}


# Reglas de sufijos de RLA-ES que DERIVAN otra palabra (-ción, -dura, -aje, -cia, -azo, -idad, -ería, -ez, -illo,
# -ismo, -miento, -ón, -ble, -ito, -mente, -ísimo): cada derivada es su propia familia («pastilla» no es «pasta»). El
# resto (conjugaciones, participios, género, plural y pronombres pegados) son formas de la misma palabra.
DERIVATIONAL = set("ABCFHJKLMNOPQTU☁⭐☆")


# Reglas de sufijos que solo conjugan o declinan (tiempos verbales, participio, género y plural). Las demás que no
# son DERIVATIONAL pegan pronombres («dámelo», «sujétame»): esas formas se aceptan, pero el panal no las enseña.
PLAIN = set("REIXDGS")
CLITICS = ("me", "te", "se", "nos", "os", "lo", "la", "los", "las", "le", "les")

# Formas con pronombres pegados (normalizadas), que se van anotando al expandir el diccionario.
PRONOMINAL: set[str] = set()
NOT_PRONOMINAL: set[str] = set()


def common_prefix(a: str, b: str) -> int:
    n = 0
    while n < min(len(a), len(b)) and a[n] == b[n]:
        n += 1
    return n


def norm(w: str) -> str:
    return w.lower().translate(ACCENTS)


def playable(w: str) -> bool:
    return len(w) >= MIN_LENGTH and all(c in LETTERS for c in w) and len(set(w)) <= MAX_LETTERS


def mask(w: str) -> int:
    m = 0
    for c in w:
        m |= 1 << LETTERS.index(c)
    return m


def lemma_lines(ortografia: Path):
    """(lema, banderas, fichero) de las listas de RLA-ES que se usan, sin nombres propios ni locuciones."""
    rae = ortografia / "palabras" / "RAE"
    files = sorted(rae.glob("*.txt")) + sorted((rae / "l10n" / "es_ES").glob("*.txt"))
    for path in files:
        if path.name in rla_expand.SKIP:
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.split("#", 1)[0].strip()
            if not line or " " in line:
                continue
            lemma, _, flags = line.partition("/")
            if lemma and not lemma[:1].isupper():
                yield lemma, flags, path.name


def families_of(lemma: str, flags: str, rules) -> dict[str, set[str]]:
    """
    Las familias de una línea de RLA-ES (las mismas formas que `rla_expand.expand`): el lema con sus formas y, aparte,
    cada derivada con su sufijo (`DERIVATIONAL`) o su prefijo («hacer» y «deshacer» son dos familias).
    """
    forms = {lemma}
    out = {lemma: forms}
    suffixed = []  # (forma, ¿cruza con prefijos?, ¿es derivada?)
    for f in flags:
        for a in rules.get(f, ()):
            if a.kind != "SFX" or (w := a.apply(lemma)) is None:
                continue
            group = out.setdefault(w, {w}) if f in DERIVATIONAL else forms
            group.add(w)
            plain = f in PLAIN or f in DERIVATIONAL
            (NOT_PRONOMINAL if plain else PRONOMINAL).add(norm(w))
            suffixed.append((w, a.cross, f in DERIVATIONAL))
            for f2 in a.cont:
                for b in rules.get(f2, ()):
                    if b.kind == "SFX" and (w2 := b.apply(w)) is not None:
                        group.add(w2)
                        (NOT_PRONOMINAL if plain and (f2 in PLAIN or f2 in DERIVATIONAL) else PRONOMINAL).add(norm(w2))
    for f in flags:
        for a in rules.get(f, ()):
            if a.kind != "PFX" or (root := a.apply(lemma)) is None:
                continue
            group = out.setdefault(root, {root})
            if not a.cross:
                continue
            for s, cross, derived in suffixed:
                if cross and (w := a.apply(s)) is not None:
                    (out.setdefault(w, {w}) if derived else group).add(w)
    return out


def read_frequencies(path: Path) -> dict[str, int]:
    freq: dict[str, int] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) == 2:
            w = norm(parts[0])
            freq[w] = freq.get(w, 0) + int(parts[1])
    return freq


def build(rla: Path, freq_path: Path):
    """Devuelve (familias, comunes): familias = {clave: [formas…]} (la clave primero), comunes = claves comunes."""
    ortografia = rla / "ortografia"
    rules = rla_expand.read_affixes(ortografia / "afijos" / "afijos.txt")
    feminine = [a for a in rules["G"] if not a.add.endswith("s")]  # G: masculino → femenino (sin plurales)
    freq = read_frequencies(freq_path)

    # 1. Familias por raíz (lema o derivado con prefijo), normalizadas y juntando las de líneas repetidas.
    groups: dict[str, set[str]] = {}
    female_of: dict[str, str] = {}  # femenino → masculino (de la regla de género G)
    irregular: list[tuple[str, str]] = []  # (lema, banderas) de las conjugaciones irregulares, para después
    for lemma, flags, name in lemma_lines(ortografia):
        if name == "ConjugacionesIrregulares.txt":
            irregular.append((lemma, flags))
            continue
        for root, forms in families_of(lemma, flags, rules).items():
            nr = norm(root)
            groups.setdefault(nr, set()).update(norm(w) for w in forms)
            if "G" in flags:
                for a in feminine:
                    if (w := a.apply(root)) is not None and norm(w) != nr:
                        female_of.setdefault(norm(w), nr)
    # Cada conjugación irregular, con su verbo (ver IRREGULAR_STEMS).
    own = sorted({norm(lemma) for lemma, _ in irregular if norm(lemma)[-2:] in ("ar", "er", "ir")})
    for v in own:
        groups.setdefault(v, {v})
    verbs = sorted(r for r in groups if r[-2:] in ("ar", "er", "ir"))
    by_stem = sorted(((norm(st), v) for v, sts in IRREGULAR_STEMS.items() for st in sts.split()), key=lambda x: -len(x[0]))
    for lemma, flags in irregular:
        forms = {norm(w) for w in rla_expand.expand(lemma, flags, rules)} | {norm(lemma)}
        w = norm(lemma)
        if w != lemma and w.endswith(CLITICS) or w.endswith(tuple("d" + c for c in CLITICS)):
            PRONOMINAL.add(w)  # «dámelo», «hacedlo»
        verb = next((v for st, v in by_stem if w.startswith(st)), None)
        if verb is None:  # primero, los infinitivos del mismo fichero; si no, cualquier verbo («compón», «componer»)
            best = max(own, key=lambda v: (common_prefix(v, w), -len(v), v))
            if common_prefix(best, w) < min(3, len(best) - 2):
                best = max(verbs, key=lambda v: (common_prefix(v, w), -len(v), v))
            verb = best if common_prefix(best, w) >= 3 else w
        groups.setdefault(verb, {verb}).update(forms)

    # RLA-ES trae algunos plurales como lema propio («gatos»): van con su singular. Las que solo se usan en plural
    # («gafas») son su propia familia.
    plural_only = {norm(w) for w in PLURAL_ONLY}
    for root in sorted(groups):
        if root in plural_only or root not in groups:
            continue
        candidates = [root[:-1]] + ([root[:-2]] if root.endswith("es") else []) + ([root[:-3] + "z"] if root.endswith("ces") else [])
        for singular in candidates:
            if root.endswith("s") and root not in NOT_PLURAL and singular in groups and len(singular) >= 3:
                groups[singular] |= groups.pop(root)
                break
    for w in plural_only:
        groups.setdefault(w, set()).add(w)

    # 2. Los femeninos de TRUE_PAIRS que son lema propio se juntan con su masculino; los de FALSE_PAIRS se separan.
    for w in TRUE_PAIRS:
        f = norm(w)
        m = female_of.get(f)
        if m and m in groups and f in groups and m != f:
            groups[m] |= groups.pop(f)
    for w in FALSE_PAIRS:
        f = norm(w)
        groups.setdefault(f, set()).update({f, f + "s"})

    # 3. Cada forma, en una sola familia: la suya si es raíz de una familia; si no, la de raíz más frecuente (y, a
    #    igualdad, la primera por orden alfabético).
    owner: dict[str, str] = {}
    for root in sorted(groups, key=lambda r: (-freq.get(r, 0), r)):
        for w in groups[root]:
            owner.setdefault(w, root)
    for root in groups:
        owner[root] = root
    for w in FALSE_PAIRS:
        f = norm(w)
        owner[f] = f
        owner[f + "s"] = f

    families: dict[str, list[str]] = {}
    for w, root in owner.items():
        if playable(w) and w in groups[root]:
            families.setdefault(root, []).append(w)

    # 4. La clave de cada familia: su raíz si se puede jugar; si no, su forma más frecuente (y la más corta y la
    #    primera alfabética).
    keyed: dict[str, list[str]] = {}
    for root, forms in families.items():
        key = root if root in forms else min(forms, key=lambda w: (-freq.get(w, 0), len(w), w))
        keyed[key] = [key] + sorted(w for w in forms if w != key)

    # 5. Las comunes: las más frecuentes (sumando todas sus formas), sin las de NOT_COMMON ni OFFENSIVE.
    banned = {norm(w) for w in NOT_COMMON + OFFENSIVE}
    candidates = [k for k, forms in keyed.items() if not any(w in banned for w in forms)]
    score = {k: sum(freq.get(w, 0) for w in keyed[k]) for k in candidates}
    top = sorted(sorted(candidates, key=lambda k: (-score[k], k))[:COMMON_FAMILIES])
    # De cada común, las formas que el panal puede enseñar: la clave y las que salen en la lista de frecuencias, sin
    # pronombres pegados («sujétame»), de más a menos frecuente.
    def shown(w: str) -> bool:
        return freq.get(w, 0) > 0 and (w in NOT_PRONOMINAL or w not in PRONOMINAL)

    common = {k: [k] + sorted((w for w in keyed[k][1:] if shown(w)), key=lambda w: (-freq[w], w)) for k in top}
    return {k: keyed[k] for k in sorted(keyed)}, common


def chunks_of(tokens: list[str]) -> list[str]:
    chunks, cur, size = [], [], 0
    for t in tokens:
        cur.append(t)
        size += len(t.encode("utf-8")) + 1
        if size > 20000:
            chunks.append(" ".join(cur))
            cur, size = [], 0
    if cur:
        chunks.append(" ".join(cur))
    return chunks


def emit(path: Path, header: list[str], name: str, doc: str, tokens: list[str]):
    out = header + [
        "package com.rovxlab.lobulin.games.hive",
        "",
        f"internal object {name} {{",
        f"    /** {doc} */",
        "    val CHUNKS: List<String> = listOf(",
    ]
    out += ['        "' + c + '",' for c in chunks_of(tokens)]
    out += ["    )", "}", ""]
    path.write_text("\n".join(out), encoding="utf-8")


def stats(families, common):
    import collections
    masks = {k: [mask(w) for w in forms] for k, forms in common.items()}
    sets = sorted({m for k in common for m in masks[k] if bin(m).count("1") == 7})
    print(f"familias: {len(families)}  formas: {sum(map(len, families.values()))}  comunes: {len(common)}  "
          f"conjuntos con pangrama común: {len(sets)}")
    hist = collections.Counter()
    for s in sets[::10]:
        inside = [ms for ms in masks.values() if any(m & ~s == 0 for m in ms)]
        for center in range(27):
            if s >> center & 1:
                n = sum(1 for ms in inside if any(m & ~s == 0 and m >> center & 1 for m in ms))
                hist[min(n, 100) // 5 * 5] += 1
    print("  tableros por número de familias comunes (1 de cada 10 conjuntos):", dict(sorted(hist.items())))


if __name__ == "__main__":
    rla, freq_path, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    rev = subprocess.run(["git", "-C", str(rla), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    families, common = build(rla, freq_path)
    if "--stats" in sys.argv:
        stats(families, common)
    emit(
        out / "HiveWordData.kt",
        [
            "/*",
            " * This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0. If a copy of the MPL",
            " * was not distributed with this file, You can obtain one at https://mozilla.org/MPL/2.0/.",
            " *",
            " * GENERADO por tools/build_wordlist.py a partir de RLA-ES (https://github.com/sbosio/rla-es,",
            f" * revisión {rev or 'desconocida'}). No editar a mano. Ver LICENSE-RLA-ES.md en este módulo.",
            " * Es PARTE DEL GENERADOR (versión 2): cambiarla obliga a subir `HiveGame.generatorVersion`.",
            " */",
        ],
        "HiveWordData",
        "Familias normalizadas, separadas por espacios y en orden alfabético por su clave: `clave/forma/forma…`.",
        ["/".join(forms) for forms in families.values()],
    )
    emit(
        out / "HiveCommonData.kt",
        [
            "/*",
            " * Este fichero se distribuye bajo la licencia Creative Commons Atribución-CompartirIgual 4.0 Internacional",
            " * (CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/).",
            " *",
            " * GENERADO por tools/build_wordlist.py con la lista de frecuencias FrequencyWords de Hermit Dave",
            " * (https://github.com/hermitdave/FrequencyWords, CC BY-SA 4.0). No editar a mano. Ver",
            " * LICENSE-FREQUENCYWORDS.md en este módulo. Es PARTE DEL GENERADOR (versión 2).",
            " */",
        ],
        "HiveCommonData",
        "Familias comunes de [HiveWordData], en orden alfabético: `clave/forma…`, solo con las formas que el panal puede "
        "enseñar (de más a menos frecuente).",
        ["/".join(forms) for forms in common.values()],
    )
    print("escritos", out / "HiveWordData.kt", len(families), "familias,", out / "HiveCommonData.kt", len(common), "comunes")
