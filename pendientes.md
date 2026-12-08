# Pendientes

Cada charla tacha lo que hace (`- [x]`) y suma lo nuevo.

## GestuBernS
- [x] Implementar y verificar la [especificación integral de GestuBernS](apps/gestuberns-interfaz.md) (beta 18, 2026-12-04; capturas solo locales).
- [ ] Probar la beta 18 en el celular: colores nuevos, barra compacta, franja de Q'app lavanda, diálogos (editor de launchpad, Áreas y bordes) que no se pudieron capturar.
- [x] Implementar y verificar el rediseño según la [guía de interfaz de vidrio ahumado](apps/gestuberns-interfaz.md) (beta 17, 2026-12-04).
- [ ] Multi-idioma: extraer textos a `strings.xml`, inglés por defecto, después ruso, alemán y chino. Elegir licencia si se traduce en comunidad.
- [ ] HyperOS mató el servicio: responder las 3 preguntas del diagnóstico (log, autowhitelist con root, alarma vigía).
- [ ] Probar en el celular: lectura directa de grupos de Q'App con root (beta 15) y pantalla dividida (beta 16).
- [ ] ¿Ítems sueltos del launchpad y carpetas también en orden alfabético? (el usuario no respondió).
- [x] README: ampliar "Mejor con Q'app" con grupos por gesto, franja del launchpad y sincronización (2026-12-04).
- [ ] Video de promoción: correcciones del usuario, ¿voz? (sin voz / navegador / ElevenLabs), después formato vertical.
- [ ] Más adelante: app anterior/siguiente con animación, gestos dibujados, transferencia táctil (root), versión para Play Store.

## Q'App
- [x] Aplicar la [especificación pastel vigente](apps/qarentenapp-interfaz.md) a toda la interfaz y adjuntar las capturas de verificación (beta 25, 2026-12-04).
- [ ] Probar la beta 26 en el celular: temas claro/oscuro, secciones en fila, panel flotante, widgets y accesos directos.
- [x] Encabezado **QuarentenApp** entero y secciones en fila en vez del menú ⋮ (beta 26, 2026-12-04).
- [x] Implementar la [interfaz compacta aprobada](apps/qarentenapp-interfaz.md): tema, Grupos y panel flotante (beta 24, 2026-12-04).
- [x] **C.** Grupos siempre en orden alfabético en todos lados y sacar "Subir/Bajar" (hecho por la charla de Q'App, 2026-12-03).
- [x] **D.** Acerca de con el ícono grande a la derecha (hecho por la charla de Q'App, 2026-12-03).
- [x] Tarjeta "Mejor con GestuBernS", línea en Acerca de y sección en el README (hecho por la charla de Q'App, 2026-12-03).

## JustAnotherPlayer
- [ ] Cuando la tele tenga Just beta 14 o más nueva: sacar del workflow la copia `JustAnotherPlayer-betaN.apk` (queda solo el nombre fijo).
- [x] FlareBelt: botón que baje e instale Just con el link fijo (FlareBelt beta 29).
- [x] Traducción automática de subtítulos con ML Kit, idioma destino y "mostrar original" (beta 15).
- [x] Beta 15 probada: "anda perfecto".
- [x] Beta 16: interruptor de traducción en el menú de subtítulos, pista de audio y velocidad en la barra, Ajustes con un click.
- [x] Beta 17: Ajustes no rearma el reproductor (negro al volver) y ⋮ en teléfono vertical.
- [x] Probar la beta 17 (Ber: "anda todo de 10"): volver de Ajustes con video de FlareBelt, y la barra en vertical. ¿Ber tiene prendido «Igualar frecuencia de cuadros»?
- [x] Beta 18: idioma detectado para pistas sin etiqueta (ML Kit Language ID) y README con FlareBelt.
- [ ] Probar la beta 18 con un video real con subtítulos sin idioma. Pendiente menor: .srt externos sin idioma no se detectan.
- [ ] Probar la beta 16 con el control: foco al abrir el menú de subtítulos (¿en la pista elegida?) y al cerrarlo (¿vuelve al botón?), íconos de pista y velocidad, ruedita.
- [ ] (viejo, ya probado) Probar la beta 15 en la tele: video con subtítulos en inglés incrustados (¿traduce? ¿tarda en aparecer la primera línea?), «Mostrar también el original», cambiar el idioma destino. En el emulador no se pudo ver la traducción (el paquete no bajó por el proxy).
- [x] Traducción: idioma de pistas sin etiqueta (beta 18). PGS/VobSub con OCR: Ber dijo que no.
- [ ] Pedirle a Ber videos de muestra (tipos de subtítulos que tiene) antes de probar cosas de subtítulos.
- [ ] La charla de JustAnotherPlayer tiene que completar su ficha y sus pendientes.

## FlareBelt
- [x] Definir qué hace: biblioteca para Android TV, reproduce con JustAnotherPlayer (2026-12-04).
- [x] Secretos de firma cargados y beta 1 publicada (2026-12-04).
- [x] Beta 3: fuentes (USB, TV, SMB) y escaneo con huella (2026-12-04). Falta probarla en la tele.
- [x] Escaneo periódico en segundo plano y al enchufar un USB (beta 14).
- [x] Decidir reemplazo de versión (conserva todo) y fecha de estreno (mundial) (2026-12-06).
- [x] Beta 11: TMDb, grupos Pelis / Series / Otros videos, carátulas y atribución (2026-12-06).
- [x] Probar la beta 12 en la tele (instalar por USB una vez más): Desktop, pausar/seguir, TMDb, y que la 13 llegue sola por el actualizador.
- [x] Indexar en segundo plano con la app cerrada (beta 14).
- [x] Probar la beta 11 en la tele: ¿reconoce bien? Anotar los nombres que fallen. (Ber 2026-12-07: anda)
- [x] Corrección manual de coincidencias y pasar un Otro video a Peli o Serie (beta 13).
- [x] Probar la beta 13 (anduvo bien).
- [x] Ruta completa, segundo plano, escaneo periódico y por USB, maqueta y nota TMDb (beta 14).
- [x] Probar la beta 14 (anduvo bien): tercera línea con la ruta, cerrar la app indexando (aviso), enchufar un USB, y que haya llegado sola por el actualizador.
- [x] Orden y filtro (sin "no vistas"), más filas en Inicio y fondo en la ficha (beta 15).
- [x] Probar la beta 15 en la tele (anduvo; el foco de los filtros se arregló en la 16).
- [x] Reproducción con JustAnotherPlayer, umbral de visto, No vistas, Empezadas y Seguir viendo (beta 16).
- [x] Probar la beta 16 (reproduce y devuelve el %; faltaba ver la versión y el foco → beta 17).
- [x] Capítulo como nivel 3, versión en el botón, foco al volver del reproductor, menú al nivel 1 (beta 17).
- [x] Análisis técnico: HDR10/HLG/DV con perfil, audio con Atmos, subtítulos, insignias y filtros (beta 18).
- [x] Lista de reproductores, idiomas por nombre de pista, botones de versión con datos técnicos en cuadros, Pausar frena el análisis (beta 19).
- [x] Probar la beta 19 (anduvo, salvo idiomas de subtítulos y "desconectada" al pausar → beta 20).
- [x] Idiomas como NOVA y fuentes conectadas al abrir / probadas al reproducir (beta 20).
- [x] Probar la beta 20: ¿salen todos los idiomas de subtítulos? ¿Pausar una fuente nueva ya no la deja desconectada? ¿Reproducir prueba la fuente? (Ber 2026-12-07: anda)
- [x] Probar con archivos reales: ¿detecta DV (perfil) y Atmos en MKV y MP4? ¿Reproducir de la PC (SMB) y adelantar anda fluido? (Ber 2026-12-07: anda)
- [ ] (Sin muestras: Ber solo tiene HDR10 y DV+HDR) Análisis pendiente: HDR10+, Atmos en MKV leyendo el audio, DTS-HD MA/DTS:X, 3D, subtítulos externos .srt (hecho en la beta 43).
- [x] Nombre, estreno e imagen de cada capítulo desde TMDb; Series → Estreno por el último capítulo (beta 21).
- [x] Foco que se iba al menú al indexar y otras 7 causas (beta 21).
- [x] Probar la beta 21 (foco, orden por último capítulo y nombres: anduvo).
- [x] Subtítulos en 3 columnas (beta 22).
- [x] Red de la sesión con api.simkl.com (entorno "Android recauchutado").
- [x] Quitar de la biblioteca, Eliminar archivo, "No es peli ni serie" en la ficha (beta 23).
- [x] Simkl: login, sincronización, cola, scrobble y "Ver en Simkl" (beta 24, sin probar).
- [x] Ber: registrar FlareBelt en Simkl con **AUTH V2**, tipo "TV, devices & command line", y pasar el client_id (es público) o cargarlo como secreto `SIMKL_CLIENT_ID`. (Hecho: va en la beta 25.)
- [x] Probar Simkl (beta 25) con la cuenta de Ber: login, primera sincronización, marcar/desmarcar en los dos lados, scrobble. (Ber 2026-12-07: anda)
- [x] Probar la beta 23: quitar, volver a mostrar, eliminar en la PC y en la tele. (Ber 2026-12-07: anda)
- [x] Marcar en bloque: temporada, "Al día", anteriores/siguientes, orden de capítulos (beta 26).
- [x] Probar la beta 26 en la tele. (Ber 2026-12-07: anda)
- [x] Quitar y Eliminar con Sí / No, foco en No al borrar y aviso al quitar (beta 27).
- [x] Probar la beta 27: Quitar → aviso → Index → Excluidos → Volver a mostrar; Eliminar con el foco en No. (Ber 2026-12-07: anda)
- [x] Ítem **Index** en el menú lateral con todo lo del índice separado de Ajustes (beta 28).
- [x] Probar la beta 28: Index con Fuentes, Indexación, TMDb, Análisis y Excluidos; Ajustes más corto. (Ber 2026-12-07: anda)
- [x] Pelis/Series ya no quedan vacías al indexar, Otros videos dentro de Index, botón para instalar JustAnotherPlayer (beta 29).
- [x] Simkl se sincroniza solo al entrar y cada 10 min (beta 30; antes `syncSoon()` no se llamaba nunca).
- [x] Probar la beta 30: cambiar algo en Simkl desde el celular y entrar a FlareBelt. (Ber 2026-12-07: anda)
- [x] Probar la beta 29: abrir la app indexando (¿se ven las pelis?), Index → Otros videos → Ver → Volver, Ajustes → Instalar/Actualizar Just. (Ber 2026-12-07: anda)
- [x] `adb` a la tele: la PC está en 192.168.1.x y la tele en 192.168.2.128 (otra red, no hay ping). Ponerlas en la misma red y activar Depuración por red. (Ber 2026-12-07: anda)
- [x] Simkl: playback entre dispositivos (`/sync/playback`, beta 42).
- [x] Elegir cada cuánto indexar (Index) y cada cuánto traer de Simkl (Ajustes) (beta 31).
- [x] Próximamente estilo "Next" de Simkl: series que se ven en Simkl + interruptor en la ficha (beta 32).
- [x] Probar las betas 31 y 32: opciones de tiempo; Próximamente con la cuenta de Ber (¿aparecen sus series de Simkl? ¿la hora coincide con la app de Simkl?). (Ber 2026-12-07: anda)
- [x] Lo del disco que Simkl no tiene → «Plan to watch» al sincronizar (beta 33).
- [x] Probar la beta 33: aviso «Se agregaron N…» y que aparezcan en Plan to watch de Simkl. Vision Quest: Ber la vio afuera, tocar «Al día». (Ber 2026-12-07: anda)
- [x] Simkl como primera tarjeta de Index (beta 34).
- [x] Sagas de TMDb en Pelis, nivel de saga y fila en Inicio (beta 35).
- [x] Probar la beta 35: Pelis → Sagas (¿aparecen John Wick y otras?, «N de M»), abrir una saga, fila en Inicio. La primera vez tarda: completa las pelis viejas en segundo plano. (Ber 2026-12-07: anda)
- [x] Sagas como ítem del menú lateral, debajo de Series, sin filtros (beta 36).
- [x] Probar la beta 36: Sagas en el menú (tele y teléfono), Pelis sin el botón Sagas. (Ber 2026-12-07: anda)
- [x] «¿Es esta?» para videos que TMDb no reconoce + Index › Por confirmar (beta 37).
- [x] Probar la beta 37: "Piter Acending" tiene que preguntar por Jupiter Ascending (la primera vez busca después de identificar); Sí → Pelis, No → no vuelve a preguntar. (Ber 2026-12-07: anda)
- [x] Explorar carpetas indexadas desde Fuentes (beta 38).
- [x] Probar la beta 39: entrar a subcarpetas en Explorar y volver con Atrás (el foco queda en la carpeta, no en el menú). (Ber 2026-12-07: anda)
- [x] (Ber: "anda todo") Probar la beta 38: Explorar en una carpeta local y en una de la PC; portadas; tocar un video sin indexar (agrega + Buscar en TMDb); tachado ✗ de un quitado y sacarlo de Excluidos.
- [x] Fuentes anidadas: cada archivo una vez, Eliminar saca todas las filas, aviso al agregar (beta 40).
- [x] (Ber: "quedó increíble") Probar la beta 40: reindexar la carpeta de afuera (se limpian repetidos); eliminar un archivo de la subcarpeta y que desaparezca; agregar una carpeta anidada y ver el aviso.
- [x] Sagas: Universo Marvel / DC por palabra clave de TMDb (beta 45).
- [x] Probar la beta 48: Explorar › Los Simpsons › «Es una serie» → elegir → vista previa → Aplicar; volver a escanear y ver que lo nuevo entra solo; Quitar asignación desde la ficha.
- [x] Probar la beta 49: tarjetas de temporada, abrir una, volver (foco en la tarjeta), marcar temporada.
- [x] Probar la beta 50: imágenes en la lista de capítulos; capítulo sin imagen muestra el póster de la temporada. (Ber 2026-12-07: anda)
- [x] Probar la beta 51: Por confirmar › Ver › Buscar en TMDb › elegir → foco en la ficha; Volver vuelve a Por confirmar. (Ber 2026-12-07: anda)
- [x] Probar la beta 52: Three Body Problem › Revisar/Es una serie → 15 caps T1 → Aplicar; se van de Por confirmar. (Ber 2026-12-07: anda)
- [x] Probar la beta 53: «Volver a buscar los no reconocidos» y ver que lo de «Serie - 01» y ediciones se reconoce; en Otros, la ficha dice por qué. (Ber 2026-12-07: anda)
- [x] Probar la beta 55: Pelis/Series › «Subtítulos en español: todas/con/sin»; esperar que termine el análisis para que cuente los .srt. (Ber 2026-12-07: anda)
- [x] Probar la beta 57: Explorar › carpeta › «Volver a escanear esta carpeta» con un archivo agregado/borrado. (Ber 2026-12-07: anda)
- [x] Spider-Man: Ber manda capturas de Otros (beta 56) tras «Volver a buscar»; posible arreglo: buscar también separando palabras pegadas. (Ber 2026-12-07: anda)
- [x] FlareBelt: probar beta 58 con «Volver a buscar los no reconocidos» y mandar capturas de lo que quede en Otros videos.
- [x] FlareBelt: probar beta 59 (Ber: ok) (Escanear por carpeta, botón en Otros videos). (Los 6 no reconocidos que quedaban, Ber los cargó a mano.)
- [x] Decidir: excluir serie entera → A (beta 60).
- [x] FlareBelt: probar beta 64 (Ber: anda todo): The Beast (VFQ) y Clayface tienen que decir HDR10+ y 10 bits después del reanálisis.
- [x] FlareBelt: probar beta 63 (Ber: anda todo): Buscar › letras (C trae lo que empieza con C; «El Padrino» en la P), escribir suelta la letra.
- [ ] FlareBelt: probar beta 89: widget Próximos episodios en el mismo orden que Próximamente; las sin capítulo, al final con «Sin capítulo anunciado».
- [ ] FlareBelt: probar beta 88: en la lista de widgets del teléfono, cada uno se ve con ejemplos (no solo el diafragma).
- [x] FlareBelt: probar beta 87 (Ber: tras reindexar, Recientes bien). después de un escaneo, Recientes ordenado por cuándo bajaste cada peli (lo bajado hace más de un año sale de Recientes).
- [ ] FlareBelt: probar betas 85 y 86: menú lateral con pastilla azul aunque tenga foco; Ajustes › cada cuánto cambia el destacado; Inicio/Empezadas muestran lo que estás viendo, Pelis las mejor puntuadas y Series las más nuevas (según filtro). En el teléfono, los 4 widgets: sin sesión de Simkl invitan a conectar; el título abre la ficha; el cuadrito marca vista y se va de la lista; Pelis por venir con días.
- [ ] FlareBelt: probar betas 83 y 84: botones azules (Reproducir, versión, filtros elegidos, menú) se ponen blancos con el foco; Recientes con pósters chicos.
- [ ] FlareBelt: probar betas 77 a 82: fondo y menú casi negros sin franjas; banner y filas sin cortes de caja; foco igual al borde de cada botón (sin óvalo de más); filtros chicos con íconos y «Género»; el banner rota con el foco en Reproducir, «+» cambia de versión; banners en Inicio, Series, Sagas y Empezadas; Géneros en Series (tardan unos minutos la primera vez).
- [ ] FlareBelt: probar betas 75 y 76: Pelis arranca con el destacado (rota cada 8 s, quieto con el foco en Reproducir; Más info abre la ficha y Atrás vuelve a Más info); Recientes de costado con «Ver todas»; Géneros aparecen tras unos minutos (la primera vez los pide a TMDb), cada uno abre sus pelis; ¿fluido?
- [ ] FlareBelt: probar betas 73 y 74 (estilo épico): foco neón en pósters, botones y menú (¿se corta el brillo en algún lado?); Ajustes › Subtítulos online y Agregar PC: los campos parecen campos; menú curvo y pastilla; fondo con estrellas; abajo de las listas se funde a negro; ¿anda fluido al desplazarse?
- [ ] FlareBelt: probar betas 71 y 72: Inicio sin «Lo que viene»; ficha › Eliminar archivo abre con el foco en Cancelar (Atrás vuelve al botón).
- [x] FlareBelt: probar beta 70 (Ber 2026-12-07: anduvo todo): carpeta del video en solo lectura → bajar subtítulo → ¿dice Documentos o «memoria de FlareBelt»? → Just lo muestra.
- [x] FlareBelt: probar beta 69 (cubierta por la 70, anduvo todo): Ajustes › Subtítulos online (usuario y contraseña); ficha › Buscar subtítulos online (★, bajar, ver dónde quedó); reproducir y elegir el externo en Just; carpeta de solo lectura → Documentos/FlareBelt/Subtitulos.
- [x] FlareBelt: probar beta 67: borrar un archivo desde la ficha y ver que desaparezca sin reindexar; Ajustes con beta nueva → botón rojo «Actualizar a la beta N»; Just con versión nueva → rojo. (Ber 2026-12-07: anda)
- [x] FlareBelt: probar beta 66: Pelis y Series › Calidad / HDR / Formato (cada OK cambia, el foco queda en el botón); buscar «asa» no trae «Bellas artes». (Ber 2026-12-07: anda)
- [x] FlareBelt: probar beta 65: Buscar › escribir › cerrar el teclado con Atrás › abajo a Aceptar / OK reabre teclado / Atrás cierra. (Ber 2026-12-07: anda)
- [x] FlareBelt: probar beta 62 (Ber: 61 ok; 62 se trababa al cerrar el teclado → beta 65): Buscar con «Aceptar» de la ventanita (no se cuelga, el foco vuelve al renglón). Beta 61 probada por Ber: backup, reparto y teléfono bien; falta Imágenes › elegir póster y subtítulos «+N idiomas más».
- [x] FlareBelt: subtítulos online (OpenSubtitles) → beta 69 (Ber cargó la clave como secreto).
- [x] FlareBelt: probar beta 60 (Ber: ok): ficha de serie › Quitar la serie (foco a la de al lado), Index › Excluidos un renglón por serie y Volver a mostrar.
- [x] Probar la beta 47: en Index › Por confirmar responder Sí/No hasta vaciar la lista; el foco nunca va al menú. (Ber 2026-12-07: anda)
- [x] Probar la beta 45: Sagas → ¿aparecen Universo Marvel y Universo DC primero, con las pelis del disco en orden? (Ber 2026-12-07: anda)
- [x] Próximamente en la ficha de la serie: capítulos por salir en gris (beta 41).
- [x] (Ber: "quedó muy bien") Probar la beta 44: Ajustes › Reproductor con Just al día (no tiene que bajar nada) y sin Just (Instalar).
- [x] Probar las betas 41, 42 y 43: ficha de serie con «Próximamente» prendido; pausar en otro dispositivo con Simkl y retomar en la tele; ficha de una peli con .srt al lado. (Ber 2026-12-07: anda)
- [x] Borrar las releases `build-log-2`, `build-log-14` y `build-log-19` (las borró la sesión local con el OK de Ber, 2026-12-06).
- [x] Pasar la maqueta de la serie de "Agendar serie" a "Próximamente".
- [x] Agregar su `CLAUDE.md` (2026-12-04).
- [x] Traspaso a su propia sesión: charla, cómo trabajar y tests JVM en el repo (2026-12-06).

- [x] PC de Ber lista para compilar: `gh`, SDK de Android 35, Gradle 8.9 y `adb`; la beta 26 compila y pasan los 42 tests JVM (2026-12-06).
- [x] Ber corrió `gh auth login` en la PC: la sesión ve el CI y publica (2026-12-06).
- [x] Opcional: depuración por red en la tele para instalar y leer logs con `adb connect <ip-de-la-tele>`. (Ber 2026-12-07: anda)

## General
- [ ] Botón de donación opcional ("☕ Invitame un cafecito"): falta el link del usuario (Cafecito / Ko-fi / GitHub Sponsors).

## Herramientas
- [ ] graphify en el script de arranque del entorno "Android recauchutado" (Ber aprueba el cartel). Ver [herramientas/graphify.md](herramientas/graphify.md).
- [ ] Pasar los `; private set` a dos renglones en FlareBelt y GestuBernS para que graphify lea bien Kotlin (esperar "hacelo").
- [ ] Hook de graphify en modo suave en FlareBelt y GestuBernS, con `graphify-out/` en `.gitignore`.
- [ ] PC de Ber: Remote Control no ofrece "Desktop" ni "FlareBelt" (BER-PC) a las sesiones en la nube. Probar: actualizar la app de Claude en la PC; en Ajustes → Claude Code → Remote Control permitir que las sesiones en la nube usen la carpeta; si sigue, probar una carpeta en D: (no hay certeza de que la unidad sea la causa). Alternativa segura: trabajar en una sesión que corra en la PC (app de escritorio o `claude remote-control` en esa carpeta).
