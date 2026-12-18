/*
 * Este fichero se distribuye bajo la licencia Creative Commons Atribución-CompartirIgual 4.0 Internacional
 * (CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/).
 *
 * GENERADO por tools/build_candidates_ca.py a partir de las palabras comunes de Panal en catalán (`HiveCommonDataCa.kt`),
 * que salen de la lista de frecuencias FrequencyWords de Hermit Dave (https://github.com/hermitdave/FrequencyWords,
 * CC BY-SA 4.0) y del catalán del Wikcionario en inglés (https://en.wiktionary.org, CC BY-SA 4.0). No editar a mano. Ver
 * LICENSE-FREQUENCYWORDS.md en este módulo.
 * Es PARTE DEL GENERADOR en catalán (versión 1): cambiarlo obliga a subir `HiddenWordGameCa.generatorVersion`.
 */
package com.rovxlab.lobulin.games.hiddenword

/** Las palabras secretas en catalán, por franjas. Cada una, como se escribe (con acentos y ç) y en orden alfabético. */
internal object HiddenWordDataCa {
    /** 4 letras, muy frecuentes: por debajo del lunes, solo en práctica. */
    const val FOUR: String =
        "" +
            "acte adeu ahir aire així això algú allí amic amor anar anit aquí atac àvia avió avui baix banc bany " +
            "base bebè bell blau bosc braç brut buit cafè camí camp carn cert cinc cita clar clau club codi comú " +
            "corb dalt dolç drac dret edat èxit flor fosc fred gana gros grup gust home humà idea illa jove junt " +
            "just llar llei llet llit llop llum març munt nadó nano nord nuvi obra oest olor peix porc prop prou " +
            "punt quan quin real risc savi sinó tant tard taxi tiet torn tron tros truc usar útil vaja verd vuit"

    /** 5 letras, muy frecuentes: de lunes a miércoles, y la chispa. */
    const val FIVE_TOP: String =
        "" +
            "abans abast abric accés acció acord actiu actor adult agent aigua ajuda alçar algun aliat altre " +
            "amant amunt anell àngel ànima antic arbre arreu arxiu avall aviat banda barat barri basar besar " +
            "bessó beure blanc bomba bonic bossa broma caçar caixa calor camió cançó canvi capaç caram casat " +
            "caure causa cinta civil colla color comte conte còpia corda cotxe crear crema crida cruel culpa " +
            "curar cursa dèbil desig destí deure deute diari dinar diner doble dolor donar doncs dubte durar " +
            "dutxa enllà enmig entre època equip error escut espai espia espòs ésser estar estat estil estiu " +
            "etern extra fàcil famós favor feble feina feliç ferir ferit ferro festa ficar final fixar flama " +
            "flota forat força franc fresc front fulla fumar fusta futur gaire gelós germà girar guapo guiar " +
            "haver herba hereu heroi honor hotel humor igual jardí jugar jurar jurat jutge legal líder límit " +
            "línia llarg llavi lleig llest lliçó lluna lluny local màgia major manar marge marit marxa massa " +
            "màxim mèdic menys metge metre miler milió milla mínim minut mirar mitja mòbil model moral morir " +
            "motiu motor moure nació natiu nebot negar negre ningú noble norma notar núvol obert ocell odiar " +
            "ombra oncle opció ordre ostra pagar palau paper parar patró pecat pedra perdó petar petit picar " +
            "pilot pista plaça plaer plata pluja poble pobre poder posar posat premi presó propi prova pudor " +
            "pujar quant quart quasi quiet ràdio ràpid rebel rebre rebut regla regne reial reina remei resar " +
            "resta riure robar robot rumor saber salut segle segon segur sense sèrie seure signe somni sonar " +
            "sopar súper també tarda tasca tassa taula témer temps tenda tenir terme terra tipus tirar títol " +
            "tocar tomba torre total trair triar tribu trist tropa túnel últim valor venda venir vídeo vidre " +
            "vinga virus visió vista vital viure volta vostè votar xarxa xicot xinès"

    /** 5 letras, frecuencia media: jueves y viernes. */
    const val FIVE_MID: String =
        "" +
            "altar ambre ample ancià angle apunt arena arrel astut atent atzar autor badia barba barca barra " +
            "bàsic bilió bisbe boira borsa bravo bufar bufet burro cable cabra canal canya capsa carbó carro " +
            "cavar cedir cicle citar clima coixí colom colze còmic cosir coure crani criar crisi dansa debat " +
            "delta digne dotze drama eixir encès errar escac estel excés exili falcó faraó farsa fatal febre " +
            "fetge fidel firma físic fitxa florí fluix frase fruit fúria fusió gàbia galta gelat gener genet " +
            "gerro gespa gorra gosar greix guant guany hàbit hoste humil humit ideal imant inici íntim làser " +
            "legió lesió licor litre llamp llatí lliga lluir lògic madur màgic manca marró matís menor mèrit " +
            "metro minyó mitjó moble monjo mosca motel mudar multa museu músic nedar nervi ninot noció nucli " +
            "ocult oliva onada òrgan pacte padrí pagès pànic panxa pausa pelar penal perla pesca pèsol piano " +
            "pizza plaga ploma poema poeta previ pulmó quilo ràbia radar ramat recte refer regió remar remot " +
            "repte rifle ritme rival rodar ronda ronyó ruïna sabor sabre salsa selva senat sèrum setge sever " +
            "sobri sogre sòlid sorra sucre tabac tapar tauró temor tigre tímid típic topar traça tutor ungla " +
            "violí visca vocal volum vuitè xifra xocar xofer"

    /** 6 letras, frecuencia media-baja: sábado y domingo. */
    const val SIX: String =
        "" +
            "abella abisme abocar absent adient afores agenda aixeta ajupir alegre altura amorós amulet àncora " +
            "animar animat anònim anotar ansiós apujar aranya ardent arrest ascens aurora avenir balena banana " +
            "bandit banyar barber bassal bateig batuda bigoti billar bistec bomber branca brutal budell bullir " +
            "burlar bústia caiman calaix càlcul campus canell cangur cargol carnet carter cartró caseta casino " +
            "casolà català catifa cèntim cereal cigala ciment cimera cirera clicar closca còctel collir comerç " +
            "condol confús consol consum copiar cràter cripta crític cunyat deduir deliri deriva desena diàleg " +
            "dictar doblar doldre domini drenar dutxar edició editor educar elegir emprar endins engany enginy " +
            "enigma enllaç entorn enveja envers errada erroni esfera espina esport estaca estada estadi estafa " +
            "estany estrès esvair extern facial farina febrer ferrer fiable fiança ficció filmar filtre florir " +
            "flotar fondre forjar formal format fràgil franja fregar frenar fugida galera gènere gentil gerent " +
            "gimnàs globus gràfic graner guarir guineu honrar honrat hostal hostil imitar immens impuls indici " +
            "infant inflar ingenu injust insult intens ironia jersei juliol karate lament lector llapis llauna " +
            "llavor llegat llegua llenya llepar lligam lliura maldat maletí mancar mandat màniga mansió manual " +
            "mareig màrtir mascle massiu màster míting modest morter mullar mussol nevera nòmina novell obscur " +
            "operar opinar oposar oració oracle òrbita orient ovella pardal patent perfum pernil pertot picada " +
            "picant pícnic pijama plasma plàtan plegar poesia pòquer porpra portal porter postal potent precís " +
            "predir punxar punyal puresa quadra rascar ratolí recull reflex regent regnar residu restar retard " +
            "retrat rialla rierol rondar rotllo rumiar rutina safata salpar seduir segell sensor sirena situar " +
            "sobrar sobtat socors suborn subtil taller tambor teixir teixit tendir tendre tennis tensió terrat " +
            "timbre tiquet tirada tisora tombar tossir tossut traçar tràfic tràgic trenta tretze triple trofeu " +
            "trompa truita vacuna vailet vaquer variar ventre veterà vident vincle vinent virtut visual vivent " +
            "voltor votant vulgar xiclet xiulet xuclar"

    /** 7 letras, frecuencia media: por encima del domingo, solo en práctica. */
    const val SEVEN_TOP: String =
        "" +
            "abordar abraçar aclarir acollir acordar actitud adaptar adoptar adormir afaitar aferrar afirmar " +
            "afligir aixafar ajuntar ajustar aliança alterar amanida ambició ambient amistat anàlisi antídot " +
            "aparcar aparell aplicar aportar assajar assolir atacant atendre atracar atzucac augment avorrir " +
            "bandera banquet banyera barbeta barreja batalló bategar batejar bateria benzina bestiar bressol " +
            "brillar brindar bruixot cabanya caçador cadascú caiguda cambrer campana canalla capellà capítol " +
            "captura caputxa caramel cardíac caritat carreró cartell cartera catòlic centrar certesa cinturó " +
            "circuit ciutadà clàssic clínica coberta collita colònia columna comanda concret concurs congrés " +
            "conjunt conrear constar copejar coratge corbata creació creador creença creient cremada crítica " +
            "cultura defecte delatar delicat delicte demanda dempeus despert despesa destral dimarts dipòsit " +
            "disseny distret dividir divisió divorci dolorós dominar donació egoista elefant embaràs embolic " +
            "empipar empleat engegar enlaire enredar enrenou ensumar entrant entrepà enutjar envejar enyorar " +
            "escalar escamot escàner escolar escopir escuder escurçó espelma estable estança estatal estàtua " +
            "estómac europeu evacuar evident exposar fabulós factura fallida fanàtic favorit fenomen ferotge " +
            "foguera forense fórmula fortuna fugitiu galàxia galeria gallina garatge generar generós gloriós " +
            "graduar granger granota groller heretar ignorar impacte incapaç infeliç infinit inicial iniciar " +
            "instant instint intacte inusual invasió invitar joguina jugador lateral lectura legítim liderar " +
            "limitar llaurar llençol lleuger llimona lloguer manejar mantega marejar mariner martell mascota " +
            "matèria mecànic medalla medalló mercuri milícia millora misèria mitjana mocador mundial munició " +
            "muralla musical negatiu nocturn nomenar novetat nuclear octubre ocultar pacífic paradís paràsit " +
            "partida passeig pecador pendent període perpetu perruca petició petjada petroli pilotar pintura " +
            "piscina plàstic portada positiu posseir postres prestar préstec produir profund progrés propina " +
            "prudent quadrat quarter química raspall reacció reactor recepta refusar regalar regular religió " +
            "reparar retenir revelar revenja reveure revisió revista revolta riquesa rodamon ruptura saviesa " +
            "similar solitud sospita submarí taronja taxista tècnica teràpia termini terreny teulada tirador " +
            "titular tolerar torpede traduir trànsit turista valorar venedor viatger votació xampany xerrada"

    /** 7 letras, las menos frecuentes de las comunes: el último nivel, solo en práctica. */
    const val SEVEN_MID: String =
        "" +
            "abdomen acampar adoptiu adreçar afeblir agredir ajornar alarmar alentir aliment almoina altaveu " +
            "altitud alumini amargar amistós amnèsia ampliar angoixa angúnia anhelar anormal àrbitre armeria " +
            "arrasar arrelar artèria aspirar assecar assotar aterrir atorgar aturada audició avaluar aviació " +
            "ballarí bancari banquer barraca barrera beisbol benèfic bengala berbena bitlles blindat bolquer " +
            "bombeta botzina brigada búnquer cacauet cadenat calabós caldera calibre calorós caporal caprici " +
            "càpsula carboni carpeta cascada casella caserna casquet castany catàleg catorze ceguesa cendrer " +
            "cintura clatell clergue cloïssa comèdia complex compost consens consola context convent coronar " +
            "cortina creatiu creïble criteri crònica crucial cruïlla cullera debatre decisiu decorat definir " +
            "delegat denegar derrota descens desviar detonar devoció devorar digital dinàmic discret disgust " +
            "dispers distant eclipsi eixugar embogir emergir emissió empatia empenta encarar endurir enfilar " +
            "enfocar engruna enguany entitat equació equipar esbarjo escaure escorça escorta escurar esgotar " +
            "esmolat espiral esponja espurna esquerp estafar estofat estovar excavar excedir exercir exigent " +
            "feblesa femella filòsof filtrar finança fissura formigó frontal gabinet galleda garjola gelosia " +
            "gemegar genètic glacera gossera gratuït gruixut hisenda horitzó idèntic ignició igualar implant " +
            "imposar indigne infidel influir inquiet insecte insomni intestí inundar invàlid invasor irritar " +
            "joieria jornada jubilar juvenil laboral liberal llevant lliscar llitera locutor madurar maleter " +
            "maligne mànager manegar masculí matalàs melodia mesurar minoria mongeta monitor mosquit motivar " +
            "navalla negació noblesa nombrós noranta notable ocupant ofensiu olímpic oponent orgànic palanca " +
            "palleta parcial penedit penjoll píndola pobresa pòlissa polsera pólvora postura potable potassi " +
            "pràctic préssec primari prodigi profeta proveir puntada puntual quàntic radical recanvi recaure " +
            "recinte recitar recluta reforma refresc regidor reialme relatiu remenar reobrir reposar residir " +
            "ressaca restant resumir reviure rodatge rodejar rutllar samurai sanitat saqueig semàfor sembrar " +
            "senglar setanta simular soledat solemne suburbi tàctica tafaner taulell taverna temptar tirania " +
            "titella titubar tocador torneig torrada tortuga tractor trampós tràngol trepant turmell turment " +
            "vanitat vedella vegetal venerar ventura verdura vetllar vigília visible volador xeringa xisclar"
}
