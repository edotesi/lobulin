/*
 * Este fichero se distribuye bajo la licencia Creative Commons Atribución-CompartirIgual 4.0 Internacional
 * (CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/).
 *
 * GENERADO por tools/build_candidates_ca.py a partir de las palabras comunes de Panal en catalán (`HiveCommonDataCa.kt`),
 * que salen de la lista de frecuencias FrequencyWords de Hermit Dave (https://github.com/hermitdave/FrequencyWords,
 * CC BY-SA 4.0) y del catalán del Wikcionario en inglés (https://en.wiktionary.org, CC BY-SA 4.0). No editar a mano. Ver
 * LICENSE-FREQUENCYWORDS.md en este módulo.
 * Solo decide palabras de práctica: cambiarlo no mueve la palabra del día ni obliga a subir la versión del generador.
 */
package com.rovxlab.lobulin.games.hiddenword

/** El cupo de práctica de cada franja del diario en catalán: palabras que NUNCA son la del día (ver [WordBand]). */
internal object HiddenWordReserveDataCa {
    /** 5 letras, las más frecuentes que el diario no usa: para el nivel de lunes a miércoles. */
    const val FIVE_TOP: String =
        "" +
            "abril àdhuc agost àlbum àlies ampli aroma arròs avanç avenç banca banya bassa batec batut bleda " +
            "bolet borda brusa búfal calar càlid calma cantó carta casal casar cigar cobra colar costa cuina " +
            "culte dieta dòlar duana falda falta fibra finca flanc fluir fonda forma fugir ganxo gasós gemec " +
            "gerra índex jeure lícit llana lloar lotus luxós maluc manta marca marea menut missa mòdul nadiu " +
            "naval només obeir obrer obrir ofici òpera palet palla pantà parer paret pasta patir pebre pegar " +
            "pesar pesat pesta pilar pinça pinta pinxo plana plató poció polar polze porta porxo punta quota " +
            "ració recta reixa renda renoi repòs resum rodet roure salat secta serra sobre solar sonda tacar " +
            "talla tanca tòxic treva ullal urani valer vàlid vapor veure vinya volar voler"

    /** 5 letras, las siguientes: para el nivel de jueves y viernes. */
    const val FIVE_MID: String =
        "" +
            "ajust alfil allau amarg àmbit anada anhel ànsia anual arada armar arran àrtic audaç àudio balcó " +
            "bastó batre bombó botxí brisa burla cabre carpa casta cínic cívic clixé cofre conca corba cranc " +
            "cuixa curós desar dígit dòcil elogi embús empat esbós etapa ètica faisà ferri fideu filet flaix " +
            "fluid fondo fòrum fossa fuita funda furgó gamba ganga garfi grava gueto hàbil hiena himne honra " +
            "horda idoni impur llast llima lliri lloro llumí lunar mamut mànec mania melic menta moció molla " +
            "mòmia monja morat morro mosso mútua oblit odiós palma pelut picor posta punxa rampa ratxa règim " +
            "relat ressò retoc rígid safir salmó sauna sermó setze sucar sucós suflé sumar surar sushi tacte " +
            "tauló tibar tinta torxa totxo trama tronc untar vagar xampú xarop xinxa zebra"

    /** 6 letras, frecuencia media-baja: para el nivel del fin de semana. */
    const val SIX: String =
        "" +
            "accent acurat afició afilar agitar agonia alumne antena balada ballet bíblia bondat bramar bretxa " +
            "brodar buidar cacera caixer campió cansar casual celler cérvol cinema cognom còlera comiat comitè " +
            "comtat conjur corpus cotxer creuer cúpula danyar decent divuit dòmino eficaç elixir emetre encant " +
            "endemà ensurt envair escuma espiar esquer exigir exòtic èxtasi factor farcit figura forçar fossat " +
            "fracàs fruita fundar furgar furiós gendre grapat gravat heroic híbrid horari idioma immune incert " +
            "indret ingrés intrús irònic jugada líquid llunyà lògica mànega marbre mèdium metall mètode muller " +
            "muscle múscul neutró nevada ofrena oportú orinal oxigen paleta panell passió pastor pàtria pensió " +
            "pesant pessic pèssim pintor pirata porció profit pujada raonar ratlla regnat ritual rostit salari " +
            "símbol sofrir sorgir tardor tauler tenyir torrar triomf tulipa veïnat vessar voltar xiular"
}
