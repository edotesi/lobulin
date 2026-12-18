#!/usr/bin/env python3
"""
Construye las palabras de Bresca, el Panal en catalán, a partir del Wikcionario y de una lista de frecuencias. Es el mismo
ejercicio que `build_wordlist.py` con el castellano y deja los mismos dos ficheros, los dos PARTE DEL GENERADOR (cambiarlos
cambia el puzle de todos: hay que subir `HiveGameCa.generatorVersion`):
- `HiveWordDataCa.kt`: todas las palabras que acepta el juego, agrupadas en FAMILIAS. Una familia es un lema con todas sus
  formas (conjugaciones, plurales, femenino): «cantar, cantat, cantada, cantaven…» o «gat, gata, gats, gates». Puntúa una sola
  vez. Una forma que es también un lema propio va en su propia familia («restaurant» no es «restaurar»), salvo los femeninos
  de `TRUE_PAIRS`, que van con su masculino.
- `HiveCommonDataCa.kt`: las `COMMON_FAMILIES` familias más frecuentes. Solo con ellas se elige y se mide el panel del día
  (total de puntos, estrellas, pistas y «te faltaban»). El jugador no ve la diferencia: cualquier palabra suma igual.

Las familias de `NOT_COMMON` y `OFFENSIVE` nunca son comunes: se aceptan y suman, pero la app no las enseña por su cuenta.

Cómo se escriben aquí: en minúsculas y sin acentos, como en castellano. Además, la ç es una c y la l·l, dos eles. Fuera lo
que lleva apóstrofo, guion o espacio. Solo se guardan las formas que pueden salir en un panel: 4 letras o más y 7 letras
distintas como mucho.

Las tablas del Wikcionario son del catalán central. Las formas valencianas y baleares de los verbos regulares («cante»,
«cantam», «servisc») se añaden por regla (`regional_forms`): se aceptan, pero el panel no las enseña.

Fuentes:
- El catalán del Wikcionario en inglés (https://en.wiktionary.org), bajo la CC BY-SA 4.0, en el extracto de kaikki.org
  (https://kaikki.org/dictionary/Catalan/, hecho con Wiktextract). Ver `LICENSE-WIKTIONARY.md`.
- FrequencyWords de Hermit Dave (https://github.com/hermitdave/FrequencyWords, `content/2018/ca/ca_50k.txt`, sacada de
  OpenSubtitles), bajo la CC BY-SA 4.0. Ver `LICENSE-FREQUENCYWORDS.md`.

Uso:  curl -LO https://kaikki.org/dictionary/Catalan/kaikki.org-dictionary-Catalan.jsonl
      curl -LO https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/ca/ca_50k.txt
      python3 build_wordlist_ca.py /ruta/kaikki.org-dictionary-Catalan.jsonl /ruta/ca_50k.txt <carpeta de salida>
          [--stats | --review | --missing]

El extracto se rehace cada pocos días y con otro salen otras listas: las publicadas son las del 30 de octubre de 2026
(`EXTRACT_SHA256`). --review enseña las comunes, para repasarlas; --missing, lo frecuente que no está en el diccionario.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_wordlist import emit, playable, stats  # noqa: E402

EXTRACT_SHA256 = "dac859933be54b22303263f61376b64c9902e293afbd17dc2eb355128ff775b4"

ACCENTS = str.maketrans("áàâäéèêëíìîïóòôöúùûüç", "aaaaeeeeiiiioooouuuuc")
COMMON_FAMILIES = 5000

# Las clases de palabra que valen. Fuera los nombres propios, los prefijos, los símbolos y las locuciones.
WORDS = {"verb", "noun", "adj", "adv", "num", "pron", "det", "prep", "conj", "intj", "article", "contraction", "particle"}

# Una acepción con una de estas marcas no hace palabra por sí sola: grafías antiguas, siglas, letras sueltas.
NOT_WORDS = {"obsolete", "misspelling", "initialism", "acronym", "symbol", "deprecated"}

# En `forms`, lo que no es una forma de la palabra: variantes (tienen su propia entrada) y datos de la tabla.
NOT_FORMS = {"alternative", "canonical", "table-tags", "inflection-template", "class", "romanization", "pronoun", "negative", "obsolete", "archaic", "dated", "comparative"}

# Palabras corrientes que al Wikcionario le faltan: `lema/forma/forma…` o, si es un verbo regular, `verbo~modelo` (se conjuga
# como el modelo). Escritas a mano para Lobulín, con lo que salía mucho en la lista de frecuencias y no estaba, y las de las
# fiestas.
MISSING = """
caneló/canelons cagatió/cagations tovalló/tovallons cotilló/cotillons pastoret/pastorets/pastoreta/pastoretes caldo/caldos
mango/mangos patinet/patinets regle/regles barracó/barracons cadellet/cadellets/cadelleta/cadelletes estrelleta/estrelletes
antipàtic/antipàtica/antipàtics/antipàtiques patètic/patètica/patètics/patètiques epilèptic/epilèptica/epilèptics/epilèptiques
horrorós/horrorosa/horrorosos/horroroses calorós/calorosa/calorosos/caloroses lícit/lícita/lícits/lícites
tonto/tonta/tontos/tontes tonteria/tonteries xèrif/xèrifs esclar vinga caram siusplau vistiplau
ocellet/ocellets ullet/ullets amiguet/amigueta/amiguets/amiguetes jovenet/joveneta/jovenets/jovenetes parelleta/parelletes
sensor/sensors detector/detectors reactor/reactors constructor/constructora/constructors/constructores
imitador/imitadora/imitadors/imitadores usurpador/usurpadora/usurpadors/usurpadores apostador/apostadora/apostadors/apostadores
gladiador/gladiadors compressor/compressors assaltant/assaltants servent/serventa/servents/serventes recanvi/recanvis
sobredosi/sobredosis marihuana alienígena/alienígenes motel/motels casualitat/casualitats inconscient/inconscients
infermeria/infermeries medicació/medicacions fissura/fissures tequila/tequiles vudú gàngster/gàngsters
llibertari/llibertària/llibertaris/llibertàries expiació/expiacions perdició/perdicions intromissió/intromissions
crucial/crucials èxtasi/èxtasis esteroide/esteroides forense/forenses antecedent/antecedents agonia/agonies
insensible/insensibles infernal/infernals elixir/elixirs mandràgora/mandràgores partisà/partisana/partisans/partisanes
armeria/armeries ressentiment/ressentiments calculadora/calculadores indecent/indecents indecència/indecències
impertinent/impertinents consonància/consonàncies empanada/empanades metralleta/metralletes
eminència/eminències barbaritat/barbaritats confort/conforts engranatge/engranatges primícia/primícies trapella/trapelles
entrellat/entrellats passional/passionals malcarat/malcarada/malcarats/malcarades flassada/flassades estatura/estatures
tremend/tremenda/tremends/tremendes tremendament trementina/trementines
arxivador/arxivadors assecador/assecadors benzinera/benzineres betlem/betlems bidó/bidons bistec/bistecs bombona/bombones caramelles
ceguera/cegueres corral/corrals escorredor/escorredors estufa/estufes fregona/fregones fruiteria/fruiteries fulletó/fulletons
gomet/gomets gorro/gorros guinyol/guinyols iguana/iguanes magdalena/magdalenes majestat/majestats moneder/moneders mostela/mosteles
ogre/ogressa/ogres/ogresses pandereta/panderetes paperina/paperines parquet/parquets parxís peixateria/peixateries petard/petards
plastilina/plastilines polo/polos poni/ponis ranxo/ranxos sabateria/sabateries sèmola/sèmoles simbomba/simbombes sorbet/sorbets
tanga/tangues termos toixó/toixons tornado/tornados vidriera/vidrieres xiruca/xiruques otitis èczema/èczemes púding/púdings bacó/bacons
cuscús/cuscussos secallona/secallones alcova/alcoves catre/catres serradura/serradures fogonet/fogonets xarol/xarols gossera/gosseres
polsim/polsims llunari/llunaris canícula/canícules celatge/celatges aixovar/aixovars logopeda/logopedes til·ler/til·lers
supositori/supositoris sàrria/sàrries saquet/saquets cutis
golós/golosa/golosos/goloses llunàtic/llunàtica/llunàtics/llunàtiques suculent/suculenta/suculents/suculentes superb/superba/superbs/superbes
turbulent/turbulenta/turbulents/turbulentes ventós/ventosa/ventosos/ventoses desganat/desganada/desganats/desganades
ossut/ossuda/ossuts/ossudes xiroi/xiroia/xirois/xiroies
amén trago/tragos puré/purés camisó/camisons cartabó/cartabons bata/bates blat/blats civada/civades plata/plates sort/sorts acer/acers celler/cellers
avenc/avencs humitat/humitats garbí/garbins lletjor/lletjors baldó/baldons caliu/calius portera/porteres monitora/monitores cavallera/cavalleres
nedadora/nedadores geganta/gegantes somier/somiers moqueta/moquetes bidet/bidets alicates tomata/tomates nespra/nespres nespla/nesples braser/brasers
saca/saques senalla/senalles salsera/salseres trinxant/trinxants plafó/plafons estèreo/estèreos suflé/suflés ravioli/raviolis tofu/tofus seitan tiramisú
suquet/suquets arrossada/arrossades musclada/musclades sardinada/sardinades ametllat/ametllats nèctar/nèctars vodka/vodkes praliné/pralinés camèlia/camèlies
assutzena/assutzenes avetosa/avetoses alzinar/alzinars arbreda/arbredes bosquet/bosquets fangar/fangars rabadà/rabadans tabalet/tabalets palmó/palmons
geganter/gegantera/geganters/geganteres tuba/tubes auca/auques conjur/conjurs judo/judos karate/karates tango/tangos samurai/samurais
torero/torera/toreros/toreres modista/modistes boter/botera/boters/boteres filador/filadora/filadors/filadores aparellador pediatra/pediatres sicari/sicaris
usurer/usurera/usurers/usureres vagabund/vagabunda/vagabunds/vagabundes mentor/mentora/mentors/mentores institutriu/institutrius
postor/postora/postors/postores decent/decents nefast/nefasta/nefastos/nefastes viable/viables prepotent/prepotents rancorós/rancorosa/rancorosos/rancoroses
barrut/barruda/barruts/barrudes piadós/piadosa/piadosos/piadoses paternal/paternals lectiu/lectiva/lectius/lectives lucratiu/lucrativa/lucratius/lucratives
prioritari/prioritària/prioritaris/prioritàries terrorífic/terrorífica/terrorífics/terrorífiques mortífer/mortífera/mortífers/mortíferes
antinatural/antinaturals telefèric/telefèrics rancor/rancors verdor/verdors agror/agrors tebior/tebiors bonhomia/bonhomies germanor/germanors
traïdoria/traïdories ganàpia/ganàpies trapelleria/trapelleries beneiteria/beneiteries ruqueria/ruqueries saldo/saldos gueto/guetos dossier/dossiers
minibar/minibars veredicte/veredictes auditoria/auditories clientela/clienteles llenceria/llenceries curtcircuit/curtcircuits càrtel/càrtels
versicle/versicles separador/separadors elevador/elevadors hematoma/hematomes edema/edemes aspirina/aspirines hipòdrom/hipòdroms pamflet/pamflets horda/hordes
memorial/memorials expòsit/expòsits jamai endebades bravo palpar~cantar implorar~cantar exercitar~cantar tensar~cantar testar~cantar malgastar~cantar
desgastar~cantar desagradar~cantar defraudar~cantar calcinar~cantar cotitzar~cantar coaccionar~cantar empaperar~cantar entelar~cantar emmirallar~cantar
frissar~cantar instar~cantar marinar~cantar mimar~cantar moblar~cantar murmurar~cantar numerar~cantar racionar~cantar retrobar~cantar sospesar~cantar
tapissar~cantar taxar~cantar tramitar~cantar transpirar~cantar trasplantar~cantar veremar~cantar amassar~cantar bressolar~cantar amoixar~cantar ullar~cantar
xarrar~cantar revifar~cantar curtcircuitar~cantar circumdar~cantar desdenyar~cantar encolar~cantar engomar~cantar exaltar~cantar exhortar~cantar
perfilar~cantar reflotar~cantar tamisar~cantar ultrapassar~cantar sulfurar~cantar arruixar~cantar malcriar~canviar irradiar~canviar tapiar~canviar
medicar~aplicar irrigar~pregar purgar~pregar amanyagar~pregar disgregar~pregar redreçar~començar apedaçar~començar bromejar~menjar cobejar~menjar
bordejar~menjar mercadejar~menjar serpejar~menjar invadir~patir emmagrir~patir encarir~patir esclarir~patir atemorir~patir acovardir~patir sucumbir~patir
revertir~patir immergir~patir repel·lir~patir rebatre~batre prescriure~escriure retransmetre~metre pressentir~sentir ressentir~sentir
absentar~cantar apilar~cantar bleixar~cantar delirar~cantar destapar~cantar encerar~cantar envernissar~cantar guixar~cantar llustrar~cantar
rallar~cantar rondar~cantar sanar~cantar engabiar~canviar fullejar~menjar
traficar~aplicar apassionar~cantar emmanillar~cantar clarejar~menjar reprogramar~cantar desmembrar~cantar avariar~canviar
""".split()

# Femeninos que el Wikcionario trae también como palabra propia. Van en su propia familia (casi siempre son otra palabra:
# «carretera», «física», «cara»), salvo estos, que sí son el mismo nombre o adjetivo en femenino y van con su masculino.
# Escritos a mano para Lobulín, revisando las parejas comunes.
TRUE_PAIRS = """
quina noia nova filla senyora mateixa germana molta sola segura morta mala baixa plena maca esposa àvia alta clara
negra tancada tercera tieta neta alemanya núvia pública rossa fosca esclava buida grossa roja vídua companya
encantada pesada anomenada neboda trencada nòvia blava gossa fresca borratxa seca daurada còmoda solta
barata rodona sogra germaneta estreta guerrera  segona quarta cardíaca
""".split()

# Formas que el Wikcionario trae también como palabra propia y que casi nadie conoce como tal («estic» es un palo de hockey; «agafes», unas
# pinzas), o que son la misma palabra en plural o en femenino («gràcies», «notícies»). Van con la suya, `forma:lema`: si no, la misma
# palabra puntuaría dos veces. Escritas a mano para Lobulín, revisando las comunes.
SAME_WORD = """
seva:seu seus:seu meva:meu meus:meu teva:teu tots:tot molts:molt moltes:molt bones:bo jova:jove elles:ella actriu:actor comtessa:comte jutgessa:jutge
alcaldessa:alcalde lesbiana:lesbià morena:morè moreno:morè
gràcies:gràcia diners:diner notícies:notícia pares:pare mans:mà dimonis:dimoni diables:diable diamants:diamant dames:dama restes:resta
illes:illa ulleres:ullera escacs:escac sobres:sobre calces:calça tisores:tisora golfes:golfa manilles:manilla taules:taula gustos:gust riscos:risc
boscos:bosc gasos:gas ossos:os abelles:abella mercès:mercè corrents:corrent cors:cor escrita:escrit
estic:estar tens:tenir tenia:tenir plau:plaure faig:fer seré:ser eres:ser surt:sortir queda:quedar passa:passar mira:mirar pensa:pensar parla:parlar
espero:esperar troba:trobar calla:callar truca:trucar tornes:tornar resulta:resultar busca:buscar venia:venir agafes:agafar treu:treure
menja:menjar trenca:trencar mana:manar mossega:mossegar creixen:créixer posa:posar puja:pujar regna:regnar lleva:llevar munta:muntar capta:captar
begui:beure brilla:brillar triga:trigar guardo:guardar talli:tallar fixi:fixar deix:deixar salvo:salvar erra:errar xerra:xerrar frega:fregar
arreplega:arreplegar prometi:prometre lluis:lluir tiro:tirar giro:girar rodi:rodar feri:ferir escalem:escalar sueu:suar respons:respondre
procura:procurar curi:curar corro:córrer llença:llençar saps:saber haig:haver fums:fum raons:raó
nàixer:néixer naixo:néixer naixis:néixer naixin:néixer morenos:morè sues:suar bons:bo marques:marca feta:fer fetes:fer maleïda:maleir
maleïdes:maleir alça:alçar basa:basar comporta:comportar visc:viure solen:soler solem:soler soleu:soler calen:caldre sabes:saber alegra:alegrar
afecta:afectar afectes:afectar supera:superar superes:superar salva:salvar salves:salvar sobra:sobrar mata:matar escolta:escoltar
escoltes:escoltar prego:pregar vares:anar perpètua:perpetu compreses:comprendre gira:girar gires:girar pega:pegar pegues:pegar bufa:bufar
bufes:bufar escull:escollir
costos:cost grisos:gris frescos:fresc ferros:ferro pales:pala piques:pica medis:medi menuts:menut greixos:greix polsos:pols misses:missa
viuda:vidu encesa:encès moguda:mogut porca:porc lloba:llop lleona:lleó ruca:ruc tigressa:tigre óssa:ós
""".split()

# Se aceptan, pero el panel no las enseña: no son la forma buena, solo se usan en una zona («vore», «huit»), o la que se lee es otra palabra.
NOT_SHOWN = """
jova jovens estreles cero rogue llavons prous fais siau donc dongui homens serio vivir status water waters petito troc trocos aixina fotons munto fans agarres agarri
anau duim deposit servici llanda tenis trasto tenc siga fastig bigot cabana cabanes mitat apertura cuiro vore huit tomaca
gerda marcos castro colin delia salem poli polis brando brandi maces macons meua meues teua teues seua seues estiga vages vagen
cego barbo coneixo podessim podessin essen essere essin penes papi orris mills patricia
dematí nins haveu hagui cresque vagui vaguis vaguin mets mami bastien escoleu anyets dallares empero
""".split()

# Familias que no se tratan como comunes aunque salgan mucho en los subtítulos: allí son sobre todo un nombre, o están en
# castellano. Escritas a mano para Lobulín, revisando las comunes.
NOT_COMMON = """
bran maria victor emilia cristina carolina geòrgia kaiser holanda escocia varsovia allen jamaica judes adonis daixo mart
mila tesla septe bueno algo este tina texa dany apatxe cripto item ives roma corea oscar khmer troia
metal carinyo novio tonto tonteria email donut miss sociòpata esclar siusplau sisplau casi cora caro dena gamar halar lassar fumer escar babà
estam droga drogar cocaïna morfina marihuana sobredosi tequila conyac whisky retardat esquarterar aldea condó bóer delmar vari eixe
espanyar cambodja venecia sicilia oliver palmer sagal brandar vern mill orri elli angelica cabot pupil patrici papar cossa tragar guai marinar mimar
vodka càrtel xile salar barb albi somer barbar delir mola osca lesa dallar bombar repel semental demés qualcú sesterci subespai denari emprenyar
castrar eunuc
""".split()

# Malsonantes, o que Lobulín no diría: se aceptan y suman, pero nunca forman parte del panel (la app no las enseña en pistas
# ni en «te faltaban»).
OFFENSIVE = """
anal bagassa barjaula bastard bordell emmerdar cabrejar cabró cabrona cabrons caca cagada cagar cagat carallot cardar coit collons collonut cony conya
cul culs erotic esperma follar fotre fotut hòstia incest malparit mamada marica maricó marieta masturbar merda merder merdós meuca moro mugró nazi
orgasme orgia orinar orina pene penis pipi pixa pixar polla porno porro prostitut prostituta punyeta puta putada puto semen sexe sexi
sexual sexy suïcida suïcidar suïcidi testicle teta tita titola vagina violació violador violar violat xona
""".split()


# Los pronombres de los verbos pronominales, que el Wikcionario escribe con la forma: «em queixo», «m'adono», «queixar-se».
PRONOUNS = re.compile(r"^(?:(?:em|et|es|ens|us|en|ho|hi) |[mtsn]')+|(?:[-'](?:se|s|me|m|te|t|nos|ns|vos|us|ne|n|ho|hi|la|les))+$")


def norm(w: str) -> str:
    return w.lower().replace("l·l", "ll").replace("ŀl", "ll").translate(ACCENTS)


def bare(entry: dict, w: str) -> str:
    """[w] normalizada y, si es de un verbo, sin sus pronombres."""
    return norm(PRONOUNS.sub("", w) if entry["pos"] == "verb" else w)


def entries(path: Path):
    """Las entradas del extracto que son palabras."""
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != EXTRACT_SHA256:
        sys.exit("El extracto no es el de siempre y con otro las listas cambian. Si es a propósito, cambia su SHA-256.")
    for line in data.decode("utf-8").splitlines():
        entry = json.loads(line)
        word = entry["word"]
        if entry["pos"] in WORDS and word == word.lower() and bare(entry, word).isalpha():
            yield entry


def regional_forms(infinitive: str, forms: dict[str, str]) -> set[str]:
    """
    Las formas valencianas y baleares de un verbo regular, que no están en las tablas: «cante», «cant», «cantam», «cantau» y
    «cantàs»; «perd» y «perda»; «servisc», «servisca», «servix»… @param forms las de la tabla, por sus marcas.
    """
    first, second = forms.get("first-person indicative present singular", ""), forms.get("indicative present second-person singular", "")
    if not first.endswith("o") or not second.endswith("s"):
        return set()
    stem = first[:-1]
    if infinitive.endswith("ar"):
        theme = infinitive[:-1]
        return {stem, second[:-1], theme + "m", theme + "u", theme + "s"}
    if first.endswith("eixo"):
        root = first[:-4]
        return {root + end for end in "isc isca isques isquen ix ixes ixen esc esca".split()}
    return {stem, stem + "a"}


def build(extract: Path, freq_path: Path):
    """Devuelve (familias, comunes, frecuencias): familias = {clave: [formas…]} (la clave primero) y comunes, sus familias con lo que se enseña."""
    freq: dict[str, int] = {}
    for line in freq_path.read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) == 2:
            freq[norm(parts[0])] = freq.get(norm(parts[0]), 0) + int(parts[1])

    # 1. Familias por lema, normalizadas y juntando las entradas que se escriben igual. Las entradas que solo son una forma de
    #    otra palabra se apuntan con ella.
    groups: dict[str, set[str]] = {}
    form_of: dict[str, set[str]] = {}
    female_of: dict[str, str] = {}  # femenino → masculino
    plural_of: dict[str, set[str]] = {}  # plural → sus singulares
    verbs: set[str] = set()
    regional: set[str] = set()
    for entry in entries(extract):
        word = bare(entry, entry["word"])
        targets, is_lemma = [], False
        for sense in entry["senses"]:
            tags = set(sense.get("tags", ()))
            # «dones» no es otra palabra porque antes se escribiera «dónes».
            if tags & NOT_WORDS or "superseded spelling" in " ".join(sense.get("glosses", ())):
                continue
            bases = sense.get("form_of") or (sense.get("alt_of") if "alternative" in tags else None)
            # «Millor» es una palabra, no una forma de «bo».
            if bases and not tags & {"comparative", "superlative"}:
                targets += [norm(base["word"]) for base in bases]
            else:
                is_lemma = True
        if not is_lemma:
            for target in targets:
                if target != word:
                    form_of.setdefault(word, set()).add(target)
            if not targets:
                continue
        forms = {word}
        table: dict[str, str] = {}
        for form in entry.get("forms", ()):
            tags = set(form.get("tags", ()))
            if tags & NOT_FORMS or not bare(entry, form["form"]).isalpha() or any("unrecognized" in t for t in tags):
                continue
            written = bare(entry, form["form"])
            forms.add(written)
            table.setdefault(" ".join(sorted(tags)), written)
            if tags == {"feminine"} and entry["pos"] in ("noun", "adj") and written != word:
                female_of.setdefault(written, word)
            if "plural" in tags <= {"masculine", "feminine", "plural"} and tags != {"feminine", "plural"}:
                plural_of.setdefault(written, set()).add(word)
        if entry["pos"] == "verb" and is_lemma:
            verbs.add(word)
            added = {w for w in regional_forms(word, table) if w not in forms}
            regional |= added
            forms |= added
        if is_lemma:
            groups.setdefault(word, set()).update(forms)
        else:
            for form in forms - {word}:
                form_of.setdefault(form, set()).add(word)
    for family in MISSING:
        lemma, _, model = norm(family).partition("~")
        if model:
            shared = next(n for n in range(len(model), 0, -1) if lemma.endswith(model[-n:]))
            stem, old = lemma[:-shared], model[:-shared]
            forms = {stem + w.removeprefix(old) for w in groups[model] if w.startswith(old)}
        else:
            forms = set(lemma.split("/"))
        groups.setdefault(lemma.split("/")[0], set()).update(forms)

    # Cada forma suelta, con su lema, aunque haya que dar dos pasos («cantada» es de «cantat», y «cantat», de «cantar»).
    for word in sorted(form_of):
        roots, seen, pending = set(), {word}, sorted(form_of[word])
        while pending:
            target = pending.pop()
            if target in groups:
                roots.add(target)
            elif target not in seen:
                seen.add(target)
                pending += sorted(form_of.get(target, ()))
        for root in roots:
            groups[root].add(word)

    # 2. Los femeninos de TRUE_PAIRS que son lema propio se juntan con su masculino, y las formas de SAME_WORD, con su palabra.
    pairs = {female: female_of.get(female) for female in map(norm, TRUE_PAIRS)}
    if lost := [female for female, male in pairs.items() if male not in groups or female not in groups]:
        sys.exit(f"TRUE_PAIRS: no hace falta o no es el femenino de ningún lema: {' '.join(lost)}")
    for female, male in pairs.items():
        groups[male] |= groups.pop(female)
    same = dict(norm(pair).split(":") for pair in SAME_WORD)
    if lost := [form for form, lemma in same.items() if lemma not in groups]:
        sys.exit(f"SAME_WORD: no está la palabra de {' '.join(lost)}")
    for form, lemma in same.items():
        # Solo la forma: lo que tuviera de otra palabra que se escribe igual («petons», de «petó») sigue siendo suyo.
        rest = groups.pop(form, {form}) - groups[lemma] - {form}
        groups[lemma].add(form)
        if rest:
            groups[form] = rest

    # 3. Cada forma, en una sola familia: la suya si es raíz de una familia. Si es de varias, la de su singular («castanyes» es de «castanya», no
    #    de «castany»); si no, la del nombre o el adjetivo que a su vez sale de las otras («escrita» es de «escrit», no de «escriure»), y si no,
    #    la de raíz más frecuente. A igualdad, también la más frecuente, y la primera por orden alfabético.
    roots_of: dict[str, list[str]] = {}
    for root in sorted(groups, key=lambda r: (-freq.get(r, 0), r)):
        for w in groups[root]:
            roots_of.setdefault(w, []).append(root)

    def owner_of(w: str) -> str:
        if w in groups or w in same:
            return same.get(w, w)
        roots = roots_of[w]
        singulars = [r for r in roots if playable(r) and r in plural_of.get(w, ())]
        names = [r for r in roots if playable(r) and r not in verbs and r not in regional]
        derived = [r for r in names if any(r in groups[other] and other not in groups[r] for other in roots)]
        return (singulars or derived or roots)[0]

    owner = {w: owner_of(w) for w in roots_of}
    families: dict[str, list[str]] = {}
    for w, root in owner.items():
        if playable(w):
            families.setdefault(root, []).append(w)

    # 4. La clave de cada familia: su raíz si se puede jugar; si no, su forma más frecuente (y la más corta y la primera
    #    alfabética).
    keyed: dict[str, list[str]] = {}
    for root, forms in families.items():
        key = root if root in forms else min(forms, key=lambda w: (-freq.get(w, 0), len(w), w))
        keyed[key] = [key] + sorted(w for w in forms if w != key)

    # 5. Las comunes: las más frecuentes (sumando todas sus formas), sin las de NOT_COMMON ni OFFENSIVE. De cada una, las formas
    #    que el panel puede enseñar: la clave y las que salen en la lista de frecuencias, de más a menos frecuente.
    banned = {norm(w) for w in NOT_COMMON + OFFENSIVE}
    candidates = [k for k, forms in keyed.items() if not any(w in banned for w in forms)]
    score = {k: sum(freq.get(w, 0) for w in keyed[k]) for k in candidates}
    top = sorted(candidates, key=lambda k: (-score[k], k))[:COMMON_FAMILIES]

    def shown(w: str) -> bool:
        return freq.get(w, 0) > 0 and w not in regional and w not in NOT_SHOWN

    common = {k: [k] + sorted((w for w in keyed[k][1:] if shown(w)), key=lambda w: (-freq[w], w)) for k in sorted(top)}
    return {k: keyed[k] for k in sorted(keyed)}, common, freq


if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    families, common, freq = build(Path(sys.argv[1]), Path(sys.argv[2]))
    out = Path(sys.argv[3])
    if "--stats" in sys.argv:
        stats(families, common)
    elif "--review" in sys.argv:
        print(" ".join(sorted(common, key=lambda k: -sum(freq.get(w, 0) for w in families[k]))))
    elif "--missing" in sys.argv:
        known = {w for forms in families.values() for w in forms}
        print(" ".join(w for w in sorted(freq, key=lambda w: -freq[w]) if playable(w) and w not in known and freq[w] >= 4))
    else:
        licence = [
            "/*",
            " * Este fichero se distribuye bajo la licencia Creative Commons Atribución-CompartirIgual 4.0 Internacional",
            " * (CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/).",
            " *",
        ]
        emit(
            out / "HiveWordDataCa.kt",
            licence + [
                " * GENERADO por tools/build_wordlist_ca.py a partir del catalán del Wikcionario en inglés (https://en.wiktionary.org,",
                " * CC BY-SA 4.0), en el extracto de kaikki.org del 30 de octubre de 2026. No editar a mano. Ver LICENSE-WIKTIONARY.md en",
                " * este módulo. Es PARTE DEL GENERADOR en catalán (versión 1).",
                " */",
            ],
            "HiveWordDataCa",
            "Familias normalizadas, separadas por espacios y en orden alfabético por su clave: `clave/forma/forma…`.",
            ["/".join(forms) for forms in families.values()],
        )
        emit(
            out / "HiveCommonDataCa.kt",
            licence + [
                " * GENERADO por tools/build_wordlist_ca.py con la lista de frecuencias FrequencyWords de Hermit Dave",
                " * (https://github.com/hermitdave/FrequencyWords, CC BY-SA 4.0) y el catalán del Wikcionario (CC BY-SA 4.0). No editar a",
                " * mano. Ver LICENSE-FREQUENCYWORDS.md y LICENSE-WIKTIONARY.md en este módulo. Es PARTE DEL GENERADOR en catalán (versión 1).",
                " */",
            ],
            "HiveCommonDataCa",
            "Familias comunes de [HiveWordDataCa], en orden alfabético: `clave/forma…`, solo con las formas que el panel puede "
            "enseñar (de más a menos frecuente).",
            ["/".join(forms) for forms in common.values()],
        )
        print("escritos", len(families), "familias y", len(common), "comunes en", out)
