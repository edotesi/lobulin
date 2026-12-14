/*
 * Este fichero se distribuye bajo la licencia Creative Commons Atribución-CompartirIgual 4.0 Internacional
 * (CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/).
 *
 * GENERADO por tools/build_candidates.py a partir de las palabras comunes de Panal (`HiveCommonData.kt`),
 * que salen de la lista de frecuencias FrequencyWords de Hermit Dave (https://github.com/hermitdave/FrequencyWords,
 * CC BY-SA 4.0) y del diccionario RLA-ES (https://github.com/sbosio/rla-es, MPL 2.0). No editar a mano. Ver
 * LICENSE-FREQUENCYWORDS.md en este módulo.
 * Es PARTE DEL GENERADOR (versión 1): cambiarlo obliga a subir `HiddenWordGame.generatorVersion`.
 */
package com.rovxlab.lobulin.games.hiddenword

/** Las palabras secretas, por franjas. Cada una, como se escribe (con tildes) y en orden alfabético. */
internal object HiddenWordData {
    /** 4 letras, muy frecuentes: por debajo del lunes, solo en práctica. */
    const val FOUR: String =
        "" +
            "acto agua alas algo allí amor ante aquí arco área asco atar auto ayer azul baño bien buen caer café " +
            "caos casi chef chip cien cine club cruz diez doce edad ella esto fase fiel flor frío fuga giro golf " +
            "gran gris guay guía hilo hoyo huir idea isla jefa jefe joya juez jugo kilo lazo leal leer león liso " +
            "lujo luna maíz miel nave niño nube obra ocho odio oler olor once onda otro país peor piel plan pozo " +
            "pues puño raíz real reír rico ruso ruta seco seis taxi tele tipo tren unir usar útil uñas vaca zona"

    /** 5 letras, muy frecuentes: de lunes a miércoles, y la chispa. */
    const val FIVE_TOP: String =
        "" +
            "abajo abrir acaso actor adiós ahora algún amigo andar ángel apoyo aquel árbol atrás avión aviso " +
            "ayuda baile bajar banco banda barco beber bello besar bolsa bolso bomba botón bravo brazo broma " +
            "brujo bueno cable calma calor campo canal capaz carga cargo carne carro causa cenar cerca cerdo " +
            "chico chino ciego cielo cinco cinta civil claro clase clave coche coger color comer común copia " +
            "costa crear creer culpa curar curso deber débil decir dejar demás desde deseo deuda dicho disco " +
            "doble doler dolor donde dudar dueño dulce echar entre envío época error espía estar éxito extra " +
            "fácil falso favor fecha feliz fijar final firma firme fondo forma fuego fuera fumar ganar genio " +
            "gente golpe gordo grado grave grito grupo guapo haber hacia harto hasta hecho héroe hielo hogar " +
            "honor hotel hueso huevo humor igual joven juego jugar junto justo labio largo lavar leche legal " +
            "lejos lento letra libre libro líder lindo línea lista listo llama llave lleno local luces lucha " +
            "lucir luego lugar lunes madre magia marca marco matar mayor media medio mejor menor meter metro " +
            "miedo milla mismo mitad morir motor mover móvil mucho mudar mujer mundo nacer nadar nadie nariz " +
            "negar negro nieve nivel noche norte notar novio nueve nuevo nunca obvio odiar oeste ojalá orden " +
            "padre papel pared parir parte pecho pedir pelea perro pieza pista pizza plato playa pobre poder " +
            "pollo polvo poner primo prisa punto queso quien quizá radio razón regla reina reino reloj resto " +
            "rezar ritmo robar rueda ruego ruido rumor sacar salir salón salud santo según serie serio señal " +
            "señor siete siglo silla sitio sobre socio sonar soñar suave subir sucio tarde tarea techo temer " +
            "tener tocar tomar tonto toque torre total traer trago traje trato truco tumba turno único valer " +
            "valor venir verde viaje vídeo viejo vista visto vivir volar votar vuelo"

    /** 5 letras, frecuencia media: jueves y viernes. */
    const val FIVE_MID: String =
        "" +
            "abeja abril acero ácido aguja álbum aldea ánimo apuro árabe araña arder arena armar arroz ataúd " +
            "autor bahía balón barba barón bañar bicho bingo borde breve bruto burro caída cajón casco cavar " +
            "cazar cañón ceder celda celos cerro ciclo cifra circo citar clavo clima conde costo crema criar " +
            "cruce cruel cuero cueva curva danza dañar diana dieta digno diosa donar dosis drama ducha duelo " +
            "duque ebrio enano enero etapa falda fatal feria ficha flota frase freno frito fruta fruto furia " +
            "gafas garra gesto girar globo gorra grano grasa guiar guion hache herir horno hueco ideal ídolo " +
            "jabón jaula julio junio junta jurar lance lanza lápiz láser licor limón litro logro macho mafia " +
            "manga marzo matón medir metal misil monja monje monte moral mosca motel multa museo nieto noble " +
            "norma ópera oreja otoño oveja patio pañal perla pesca piano plano plazo pluma poema poeta presa " +
            "preso pulso punta queja rabia radar rango ratón recto rehén renta revés rifle rival riñón robot " +
            "rodar rogar rollo ronda rubio ruina rumbo sabio sabor saque sello selva signo sordo susto tabla " +
            "temor tenis texto tigre timar torpe torta tribu trono tropa trozo túnel turco unión valle vapor " +
            "varón villa virus vital viudo vodka zombi zorro"

    /** 6 letras, frecuencia media-baja: sábado y domingo. */
    const val SIX: String =
        "" +
            "abismo acoger acorde acosar adorno aduana agalla agarre agitar agosto agrado águila ahorro alivio " +
            "amargo amplio antena anular arroyo asesor atento atleta atraco avatar azotea balcón ballet barrer " +
            "barril bastar bastón batido bañero bigote bikini billar billón bloque bocado bodega bombón bondad " +
            "bóveda brecha bribón brillo brutal búfalo bufete buitre cadera cadete cajero cálido cansar captar " +
            "carbón carnet casero castor casual cereal cereza césped chelín chicle chisme chispa chocar chófer " +
            "choque ciervo cínico clavar cóctel cometa cómico cordón correa cosmos criado cuadra cubano cuerno " +
            "cuervo cumbre curtir debate decano delfín dental deriva desvío doblar dorada duende eficaz elevar " +
            "emisor empeño empuje enfado enlace escaso escoba esfera espiar espina espuma estafa exceso facial " +
            "factor fiable filete filtro flauta flecha flotar fluido formal frágil frasco frenar fundar fusión " +
            "gancho género gentil global gorila grieta grueso halcón harina hembra hervir honrar hostil huelga " +
            "húmedo imitar índice inmune ironía jinete jugada jungla labial laguna lancha latido látigo latino " +
            "laurel lavabo lector legado legión llanta llanto lógica lógico lujoso maduro maldad manada manejo " +
            "manual margen marino marrón mártir masivo médula mejora mentor merced mérito minero moción módulo " +
            "mojado molino moreno morgue muñeco nativo náusea navaja nevada nevera niebla noción núcleo obispo " +
            "obrero octavo odioso ofensa oficio oponer órbita orilla pálido paloma parche pasaje pascua patria " +
            "peluca peludo pésimo picnic pijama pintor pitido plasma poción poesía polaco póliza ponche póquer " +
            "porche portal posada prenda previo pudrir pulgar pulmón pulsar puñado quinto rancho rebaño redada " +
            "regazo relato rencor resaca rincón ritual rodaje rosado sábana saliva salmón sellar senado sensor " +
            "sermón severo sierra siervo siesta sillón sirena sobrio soplar soplón sostén suceso suegro suéter " +
            "sultán tabaco tacaño tambor tarifa tejado tercio timbre tirada tocino tornar torneo tramar tregua " +
            "tribal trineo triple trofeo tronco trueno tumbar ubicar vaciar vacuna válido velada víbora vidrio " +
            "violín virtud visual volcán vulgar zarpar"

    /** 7 letras, frecuencia media: por encima del domingo, solo en práctica. */
    const val SEVEN_TOP: String =
        "" +
            "abrazar absurdo aburrir acceder aclarar actitud activar acusado adaptar admirar adoptar afectar " +
            "afeitar afirmar agachar agencia agradar agregar ahorrar aislado ajustar alcance alegrar alianza " +
            "aliento aliviar almacén alterar anónimo ansioso apagado aparato apartar apetito aplauso aplicar " +
            "aprecio apretar aprobar apuesta archivo armario arreglo arresto arrojar ascenso asistir aumento " +
            "auxilio avenida ballena bandera bandido bárbaro batería béisbol bendito bloqueo bombero brigada " +
            "brillar brindar brindis burbuja cálculo calidad callado campana campaña campeón capital caramba " +
            "caridad cartera castigo cazador centavo champán cigarro círculo clásico clínica cobarde colonia " +
            "columna comando combate comedia comedor condado condena confuso consigo corbata cordero cortado " +
            "cosecha costado cristal crítica crítico cuartel cultura curioso decente defecto delgado demanda " +
            "deporte desafío desfile dibujar diseñar disfraz dividir dominar edición educado egoísta empacar " +
            "empujar encajar encargo ensayar entrega escolar escupir español estable estatal estatua estelar " +
            "europeo exitoso experto exponer extremo factura forense fortuna fracaso función furioso galaxia " +
            "galería galleta gallina ganador gatillo gerente graduar granada grosero hechizo honrado horario " +
            "huésped ilusión impacto impedir imperio importe impulso incapaz incluir infeliz ingenuo ingreso " +
            "inicial iniciar injusto insecto insulto intenso interno inusual invadir invento jugador juguete " +
            "juzgado lágrima lámpara lealtad lectura levante leyenda líquido llegada lotería maletín malvado " +
            "mansión manzana máscara mascota materia medalla mezclar milagro miseria mochila modales moderno " +
            "mundial músculo musical naranja navegar nombrar novedad nuclear obligar octubre ofender opuesto " +
            "oración orgullo oxígeno padrino palacio pantano paraíso partida pasillo pañuelo pensión perfume " +
            "período pescado pintura piscina plantar podrido popular preciso propina química químico rebelde " +
            "rechazo recurso reducir refugio regalar regular remedio reparar rescate reserva respiro retener " +
            "retraso retrato revelar romance sagrado salario sangrar sección seguido semilla senador señalar " +
            "símbolo similar sincero síntoma socorro soledad sonrisa superar táctico tatuaje técnica técnico " +
            "tensión terapia tercero terreno tiburón tirador tiroteo tobillo tolerar tortuga tráfico trágico " +
            "traidor tratado treinta turista urgente valioso vampiro vaquero ventaja versión villano volumen"

    /** 7 letras, las menos frecuentes de las comunes: el último nivel, solo en práctica. */
    const val SEVEN_MID: String =
        "" +
            "abdomen abordar acampar acechar acertar adivino adjunto aferrar afilado afueras agitado agresor " +
            "aguante ajedrez alambre aleluya alergia algodón amoroso amuleto animado anormal anteojo anzuelo " +
            "aparcar árbitro arbusto ardilla armonía arrasar arteria asaltar asignar aspirar aterrar atómico " +
            "ausente balance bandeja barrera barriga borroso bufanda cacería caldera calibre camello camilla " +
            "canasta capilla cápsula captura capucha caracol carbono carecer carpeta carreta cartero castaño " +
            "catorce cebolla cemento centrar cepillo cerilla certeza chaleco cintura colchón condesa constar " +
            "consumo coreano corteza cortina cósmico costoso creador creíble crucero crucial cruzado cuchara " +
            "deducir definir delatar delirio demorar denegar derrame derrota desatar desmayo despido desviar " +
            "devorar diálogo difunto digital disputa dominio donante dulzura duquesa egipcio ejercer elevado " +
            "emisión enfocar enfoque enfriar entorno envidia escalar escalón escáner escocés escolta esencia " +
            "especia esponja esquema establo estadio estante estimar estrado estreno evacuar evaluar exiliar " +
            "expreso éxtasis externo extraer febrero ficción folleto fórmula fósforo frontal generar genuino " +
            "grabado granero guarida halagar heredar heroico híbrido hoguera hormona humedad humilde huracán " +
            "imponer infarto ingenio inmenso inodoro intacto intruso irónico irritar jornada joyería juvenil " +
            "laboral lagarto lateral letrero liberal liderar limitar madurar mafioso maligno mareado marqués " +
            "mejilla melodía mendigo milicia modesto monitor montaje moretón mostaza mudanza muralla mutante " +
            "noruego notable noventa ochenta oriente otorgar paisaje palanca papeleo parcial patente patinar " +
            "pecador peinado pellejo pelotón peluche picante píldora plancha plátano pobreza pólvora porción " +
            "portada portero postura potente prender profeta proveer pulgada pulsera púrpura quebrar quiebra " +
            "radical rapidez rasguño rastreo reactor recluso redondo reflejo reforma régimen relleno remover " +
            "renovar reparto repasar repleto residuo resumen retorno retrete revivir riqueza ruidoso ruptura " +
            "sabroso sacudir samurái sedante seducir semanal sendero sensato séptimo sesenta setenta silbato " +
            "soborno someter soporte subasta sujetar supremo suspiro susurro tablero taxista temblar tenedor " +
            "tequila terraza tijeras titular torpedo tostada tractor tributo triunfo usuario vacante valorar " +
            "válvula vegetal verdura viajero vientre vínculo visible víspera volador volante voltear votante"
}
