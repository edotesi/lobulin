/*
 * Este fichero se distribuye bajo la licencia Creative Commons Atribución-CompartirIgual 4.0 Internacional
 * (CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/).
 *
 * GENERADO por tools/build_candidates.py a partir de las palabras comunes de Panal (`HiveCommonData.kt`),
 * que salen de la lista de frecuencias FrequencyWords de Hermit Dave (https://github.com/hermitdave/FrequencyWords,
 * CC BY-SA 4.0) y del diccionario RLA-ES (https://github.com/sbosio/rla-es, MPL 2.0). No editar a mano. Ver
 * LICENSE-FREQUENCYWORDS.md en este módulo.
 * Solo decide palabras de práctica: cambiarlo no mueve la palabra del día ni obliga a subir la versión del generador.
 */
package com.rovxlab.lobulin.games.hiddenword

/** El cupo de práctica de cada franja del diario: palabras que NUNCA son la del día (ver [WordBand]). */
internal object HiddenWordReserveData {
    /** 5 letras, las más frecuentes que el diario no usa: para el nivel de lunes a miércoles. */
    const val FIVE_TOP: String =
        "" +
            "ahogo alias altar ancho anual apodo aroma asado asilo ático bando barra barro basar botín boxeo " +
            "buque burla buzón cabra calle calvo canto carta casar chulo cobra cobre colar cómic corte corto " +
            "coser crudo culto cuota delta durar élite enojo ética fallo falta farsa feroz fibra flaco flojo " +
            "fluir flujo fresa gallo ganso gasto gramo gripe gusto habla hacer hongo hurra jamás jamón karma " +
            "labor latín latir lente letal lunar mando manta marea menos mente mirar muslo mutuo ninja pacto " +
            "pagar palma panel parar parto paseo pasta pausa pegar penal peste placa plaga plata plaza pleno " +
            "plomo poste recta rodeo saber salsa salvo secar sexto sudar sudor sueco suelo sueño sutil talla " +
            "tanto tarta tenso tinta tirar trapo trece tripa tutor vacío vagón venda yacer"

    /** 5 letras, las siguientes: para el nivel de jueves y viernes. */
    const val FIVE_MID: String =
        "" +
            "acera agudo ajeno aliar ancla ansia atajo átomo atroz audaz audio avena balde balsa banca barca " +
            "blusa bollo brisa brote bulto caber callo carpa cesta choza cisne cobro cofre coral coste coñac " +
            "cupón cursi danés dardo dicha dorar épico esquí farol fideo filme finca flora fugar funda fusil " +
            "golfo gorro grifo hábil himno hondo honra huida jaque jarra lamer lecho libra ligar mango mareo " +
            "melón mojar momia motín natal naval necio nevar niñez nuera omega ostra panda panza pasto pelar " +
            "picar pilar pinza piojo pizca posar prado pulga pulpo racha rampa rasgo remar roble sanar secta " +
            "simio sonda soplo sorbo suero sumar tacón tacto talón tango tapar tazón tejer terco tesis timón " +
            "tinto torno trama trigo usual vagar vasto veloz verso vicio vocal yarda yerno"

    /** 6 letras, frecuencia media-baja: para el nivel del fin de semana. */
    const val SIX: String =
        "" +
            "acento acudir afecto agenda agonía ajuste alegar ángulo apagón apunte astuto atasco aurora avance " +
            "bistec bocina broche bronce brusco cabina caimán carril casino caviar ceniza charco chaval cliché " +
            "cohete cólera cómoda convoy copiar coraje corral coyote cráneo cúpula cuñado década decena décimo " +
            "devoto dictar dilema dorado editor elogio emitir empate enigma escala estaca estima estrés faraón " +
            "fianza fogata forzar fraude gruñón hábito hartar hazaña hígado horror idioma infame inicio íntimo " +
            "jarrón jersey jugoso juntar ladrar lejano lesión librar llorón masaje mezcla morado mueble músico " +
            "oculto órgano origen oxidar pagano paleta portar postre puerco pupilo pureza rascar récord recreo " +
            "región remoto reposo reptil rienda rígido romano rondar rutina sartén sastre sector situar sólido " +
            "sueldo suelto taller tejido tentar terror tierno tirano títere toxina trance trauma trazar"
}
