# FlareBelt

- **Repo:** https://github.com/bersoage/FlareBelt (público) · **Paquete:** `app.flarebelt`
- **Qué es:** biblioteca de pelis y series para **Android TV** (Android 11, minSdk 30). Los videos los reproduce **JustAnotherPlayer**.
  Un solo APK para TV y teléfono (la interfaz de teléfono completa queda para el final).
- **Docs de diseño:** en el repo, `docs/` (REQUISITOS, UI, ARQUITECTURA, NOVA-REFERENCIA, PENDIENTES) y `design/`.
- **Fuentes de video:** pendrive/USB, almacenamiento de la TV y carpeta de la PC por **SMB**.
  - JAP no abre `smb://` (solo content, file, http/https), así que para SMB hará falta un servidor HTTP local dentro de FlareBelt.
  - JAP devuelve `end_by`, `position` y `duration` (API de MX Player): sirve para el umbral de visto y "Empezadas".
- **Metadatos:** TMDb con la clave del usuario (en `local.properties` o secreto `TMDB_API_KEY`, nunca en el repo). Simkl (AUTH V2, client_id público en `build.gradle.kts`; tokens solo en el aparato)
  (el client_secret nunca va en el APK).

## Publicación
- GitHub Actions compila en cada push a `main`. Número de beta = cantidad de releases `beta-*` + 1.
- Publica `FlareBelt-beta-N.apk` y `FlareBelt.apk` (nombre fijo) en la Release `beta-N`, marcada como latest.
- **Firma:** keystore propio (`flarebelt-release.jks`, alias `flarebelt`) **fuera del repo**, en 4 secretos del repo:
  `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`. Sin secretos compila pero no publica.
- La app avisa al abrir si hay beta nueva (con la lista de cambios) y tiene "Buscar actualizaciones" en Ajustes.
- Al usuario se le pasa el **link de descarga** en un bloque de código, no el APK.
- Link fijo: `https://github.com/bersoage/FlareBelt/releases/latest/download/FlareBelt.apk`

## Cómo trabaja una sesión de FlareBelt (traspaso del 2026-12-06)
Desde el 2026-12-06 FlareBelt tiene **su propia sesión**. Antes se hizo entera en la charla de GestuBernS (betas 1 a 26).
Lo que dijo Ber, textual: [flarebelt-charla.md](flarebelt-charla.md). Al arrancar:
1. Leer `LEER-PRIMERO.md` y `REGLAS.md` de este hub, esta ficha, la charla y las últimas entradas de BITACORA y pendientes.
2. Leer **todos** los docs del repo de FlareBelt (`CLAUDE.md`, `docs/`). Ber: "igual siempre lee los docs por que estan re completos".
3. Instalar graphify si conviene: [../herramientas/graphify.md](../herramientas/graphify.md).

**Con Ber:**
- Primero se propone, después se hace: nada hasta "hacelo" (o "dale" a una propuesta concreta). Si dice "hacé todo" sin elegir entre opciones, van las recomendadas y se avisa.
- Castellano rioplatense, corto, irreverente; le gustan las puteadas ("boludo").
- Propuestas numeradas con la opción recomendada marcada; así contesta "1 si 2 no 3 bien".
- Al terminar cada beta: link de descarga en bloque de código + qué probar.
- Los grupos se muestran siempre ordenados alfabéticamente.

**Compilar y publicar:**
- **Una beta por vez:** esperar a que termine el CI antes del próximo push. El 6 dic dos compilaciones juntas calcularon el mismo número y la 35 pisó la release `beta-34` (se arregló re-corriendo y con `concurrency` en `build.yml`; los commits que solo tocan el CI van con `[skip ci]`).
- `git push` a `main` → GitHub Actions compila, firma y publica la beta (el mensaje del commit es la lista de cambios que ve la app). Firmar los commits con «@Sr.BernS - Bernardo Soage - Corrientes Argentina» en el cuerpo.
- Esperar el resultado: `gh run list -R bersoage/FlareBelt -L 1 --json status,conclusion,headSha`. Si falla, el log queda como asset de una release `build-log-N`.
- **Sesión local en la PC de Ber (desde 2026-12-06):** repo en `C:\dev\FlareBelt`, SDK en `C:\Android\Sdk` (platforms;android-35, build-tools 34, platform-tools con `adb`), Gradle 8.9 en `C:\Android\gradle-8.9` (la misma del CI), `gh` en `C:\Program Files\GitHub CLI`. Compilar antes de cada push: `gradle :app:assembleDebug` (anda, ~70 MB el debug). Ojo: Java tiraba `Unable to establish loopback connection`; se arregla con `JAVA_TOOL_OPTIONS=-Djdk.net.unixdomain.tmpdir=C:\Android\tmp` (ya quedó como variable del usuario).
- En las sesiones de la nube no hay SDK: lo que no se puede compilar se revisa a mano y se deja que el CI diga. Errores que ya pasaron: funciones repetidas en el DAO (`Db.kt`, dos veces), imports faltantes.
- Tests JVM: `tools/jvmtest/` del repo (`gradle test -q`, 42 tests). Correrlos antes de cada push que toque lógica pura.

**Lecciones del foco (Android TV), no repetir:**
- Nunca cambiar el tipo de un composable que puede tener el foco (`Pill` siempre es `Button`; cambian colores y texto).
- Items con `key()` por identidad, nunca por posición; `Modifier.keep(clave, vecinas)` en todo lo que pueda desaparecer o moverse (red de seguridad `FocusKeep` + `rescue()` en `TvRoot`).
- Nunca apuntar el foco a un `FocusRequester` de un ítem de LazyColumn (puede no estar dibujado).
- Navegación por niveles (docs/UI.md): Volver sube un nivel y deja el foco en lo elegido; tocar una sección del menú vuelve a su nivel 1.

**Simkl:** AUTH V2 con PIN, sin client_secret. El client_id es público y está en `app/build.gradle.kts`. Los tokens del usuario quedan solo en el aparato, nunca en el repo. Límites: 1 POST/s, 10 GET/s. Cada aparato conecta la cuenta de quien ingresa el PIN.

**Red:** el entorno "Android recauchutado" deja entrar a api.simkl.com (y TMDb). La PC de Ber (BER-PC) por Remote Control no está disponible para sesiones en la nube (ver pendientes).

## Estado
- **Beta 1 (publicada, 2026-12-04):**
  - Esqueleto Compose, ícono adaptativo y banner de TV, fuentes Space Grotesk e Inter.
  - Menú lateral navegable con el control (Inicio, Pelis, Series, Empezadas, Agenda, Buscar, Ajustes) y barra abajo en teléfono.
  - Ajustes con actualizador y Acerca de con la firma y el diafragma grande a la derecha.
  - Firmada con la clave propia y publicada en Releases.
- **Beta 2 (2026-12-04):** el control remoto entra al contenido (tarjetas enfocables, ← o Atrás vuelve al menú) y APK achicado con R8: de 42 MB a 3,3 MB.
- **Beta 3 (2026-12-04): fuentes y escaneo.**
  - Fuentes: memoria de la tele, USB (por UUID del volumen) y carpeta compartida de Windows (smbj + BouncyCastle; host editable).
  - Selector de carpetas propio dentro de la app.
  - Índice en Room (`indice.db`, privado por ahora). Huella sha1(tamaño + 64 KB iniciales + 64 KB finales).
  - Movidos y renombrados conservan la fecha de agregado. Las copias en otra fuente se muestran una vez.
  - Escaneo al abrir (cada 10 min como mucho). Pregunta antes de sacar lo que falta. Fuente desconectada: no toca nada.
  - "Reindexar y limpiar" con backup previo del índice (últimos 5, en la carpeta privada de la app).
  - Pelis/Series separadas por nombre (S01E02 o 1x02). Listas perezosas (LazyColumn).
  - Lógica de huella y plan probada en JVM. Nada probado todavía en la tele.
  - **Ojo:** la contraseña de Windows queda en el índice privado de la app; cuidar eso cuando el backup vaya a una carpeta pública.
  - **Falta de esta etapa:** escaneo periódico en segundo plano (WorkManager) y reescaneo al enchufar un USB.
  - Reemplazo de versión: resuelto (conserva todo, REQUISITOS §13).
- **Beta 4 (2026-12-04):**
  - Windows como NOVA: IP o nombre, usuario y contraseña. Lista las carpetas compartidas con smbj-rpc (dcerpc 0.12.1, sin bcprov-jdk15on).
    En cada una, "Indexar" o explorar subcarpetas. El usuario pidió explícitamente este flujo.
  - Actualizador: errores visibles en el aviso con "Reintentar", chequeo en cada onStart (cada 15 min) y plan B ACTION_INSTALL_PACKAGE.
    La beta 2 no se actualizaba a la 3: causa exacta sin confirmar.
- **Beta 5 (2026-12-05):** formulario de Windows navegable con el control (campos fijos sin LazyColumn, FocusRequester por campo, ↑↓ forzados, ImeAction Next/Done).
- **Beta 6 (2026-12-05):** formulario de Windows con renglones que abren un cartelito de un solo campo, caja negra (`files/ultimo-error.txt`, se muestra al abrir) y keep de guava/commons/slf4j en R8. APK 12,8 MB.
- **Beta 7 (2026-12-05):** tabla `pcs` (Room v2, migración probada con sqlite) y `sources.pcId`; host/usuario/contraseña se copian de la PC a sus carpetas. `Discover`: /24 de cada interfaz, puerto 445 (400 ms, 48 a la vez) y nombre por NBSTAT (UDP 137). No probado en la tele.
- **Beta 8 (2026-12-05):** navegación con el control según `docs/UI.md` → «Navegación con el control». **Toda pantalla nueva (niveles 2+) tiene que respetarla**: Volver sube un nivel y deja el foco en lo elegido.
- **Beta 9 (2026-12-05):** arreglo del cierre de la beta 8. **Lección:** nunca apuntar el foco (focusProperties, focusRestorer) a un FocusRequester de un ítem de LazyColumn: puede no estar dibujado.
- **Beta 10 (2026-12-06):** ver BITACORA. Escala por `LocalDensity` (TV ×0,75 × Chico 0,85 / Normal 1 / Grande 1,18), guardada en SharedPreferences «ajustes».
- **Beta 11 (2026-12-06):** TMDb. `NameParser` (NOVA), `Match.pickCandidate` (sin año pide título casi igual: mejor Otros videos que una carátula equivocada), `Tmdb` (un pedido de detalle con `translations`: es-AR → es-MX → es-ES → original), Coil para carátulas, Room v3 (`matches` por huella, `titles` con `addedAt` de la peli). Cartel de detalle con versiones; la ficha completa va en la etapa de pantallas. APK 13,3 MB.
- **Beta 12 (2026-12-06):** indexación paralela y pausable (`Engine.runPass`, `scan_state`, Room v4), TMDb a la par, Automática/Manual, actualizador con plan B. Segundo plano (app cerrada) queda para la 13.
- **Beta 13 (2026-12-06):** `ui/Levels.kt` (Nav con pila de niveles; la lista no se dibuja mientras hay ficha, así el foco no se escapa a ella; `LazyListState` conserva la posición). Corrección manual en `Library.correct/markOther/setEpisode/automatic`.
- **Beta 14 (2026-12-06):** `Version.locations` (buildLib recibe la raíz de cada fuente; `sourceBases` en MainActivity arma `//PC/compartida/raíz` o la ruta real del volumen). Paquete `bg`: `IndexService` (servicio en primer plano dataSync, se arranca desde `Library.start`/TMDb, se va tras 2 miradas sin trabajo), `Background` + `IndexWorker` (WorkManager, periódico 6 h y "usb"), `UsbReceiver` (MEDIA_MOUNTED). `Library.background()` y `awaitIdle()`.
- **Beta 15 (2026-12-06):** `scan/Sort.kt` (puro: `MovieSort`, `ShowSort`, `sortMovies`, `sortShows`, `is4K`; nulos al final), `ui/ViewPrefs.kt` (orden y 4K guardados en "ajustes"), `SortBar` y `posterRow` en Screens, `Movie/Show.backdrop` y `Screen(backdrop)` en Levels.
- **Beta 16 (2026-12-06):** `play/StreamServer.kt` (HTTP 127.0.0.1 con Range y clave al azar; probado en JVM), `play/Player.kt` (intent MX Player a `com.bersoage.justanotherplayer`, resultado vía `registerForActivityResult` en MainActivity, `mark`), `scan/Watched.kt` (`afterPlay`, `clock`), `WatchRow` + migración 4→5, `SourceFs.open(path, offset, size)` (Local y SMB con archivo abierto una vez), `WatchFilter` en Sort. Botones de opción: siempre el mismo tipo de botón y solo cambia el color, si no se pierde el foco.
- **Beta 17 (2026-12-06):** `Level.EpisodeL`, `Nav` guarda desde qué se abrió cada nivel (`froms`) y `cameBack`; `PlayButtons`/`Versions`/`EpisodeRow`/`EpisodeScreen` en Levels; `Player.returned` para devolver el foco.
- **Beta 18 (2026-12-06):** `scan/Tech.kt` (`analyze`, `Mkv`, `Mp4`, `dvRecord`, etiquetas `badges/videoLine/audioLine/subsLine`, `toRow/toTech`, `TECH_PARSER`), `TechRow` + migración 5→6, `Library.kickAnalyze/analyzePending/reanalyze` (por fuente en paralelo, 60 s por archivo), `Version.tech`, orden DV > HDR10, `TechCard` en Ajustes, filtros DV/español en `ViewPrefs`.
- **Beta 19 (2026-12-06):** `Player.players/pick/picking` + `PickPlayer` en MainActivity; `Tech.trackLang/forcedByName`, `TECH_PARSER = 2`, `unanalyzed(parser)`; `Library.pauseAnalysis/resumeAnalysis`; Levels: `Head(below)`, `VersionPicker`, `TechPanel` (`InfoBox`, `InfoLine`, `Table`), sin `Versions`.
- **Beta 20 (2026-12-06):** `Tech.langName/langBase/bcp` (Locale de Android + `B_CODES`), `trackLang(code, name, untagged)`, `TECH_PARSER = 3`; `Library.probe(s)` y conectada al abrir en `scanSource`; `Player.play` prueba la fuente antes de avisar "desconectada".
- **Beta 21 (2026-12-06):** `ui/FocusKeep.kt` (`FocusKeep`, `Modifier.keep(key, vecinas)`), `rescue()` y `inMenu` en `TvRoot`; `posterGrid` por número de fila + `key()` por peli; `Pill` siempre `Button`. `EpisodeInfoRow`/`SeasonFetchRow` (Room v7), `Tmdb.season`, `Library.fetchSeasons`, `Episode.name/airDate/still/overview`, `Show.latest/lastAired`, `buildLib(..., episodeInfos, base)`, `dayLabel` en Levels.
- **Beta 22 (2026-12-06):** subtítulos en 3 columnas, solo idioma (`TechPanel`).
- **Beta 23 (2026-12-06):** `ExcludedRow` (Room v8), `buildLib(..., excluded, base)`, `scan/Remove.kt` (`Remover.exclude/include/copies/delete`, `systemAsk` con `StartIntentSenderForResult` en MainActivity), `SourceFs.canDelete/delete` (SMB), `RemoveBox` en Levels, `ExcludedCard`. `Library.app` ahora público (solo lectura).
- **Beta 24 (2026-12-06):** `simkl/SimklSync.kt` + `simkl/Simkl.kt`, `BuildConfig.SIMKL_CLIENT_ID` (secreto `SIMKL_CLIENT_ID` o `simkl.clientId`), ganchos en `Player.play/onResult/mark`, `Simkl.syncSoon()` en `onStart`, `SimklCard`, `SimklLink`. DAO `titlesNow/watchesNow`.
- **Beta 25 (2026-12-06):** client_id de Simkl por defecto en `app/build.gradle.kts` (App #8277538, AUTH V2 con PIN, sin client_secret).
- **Beta 26 (2026-12-06):** `scan/Marks.kt`, `Library.episodesFor`, `Tmdb.seasonNumbers`, `Player.markMany/restore`, `Simkl.changedMany`, DAO `putWatches/watchesStarting`, `Show.upToDate`, `ViewPrefs.episodesNewest`, `Ask` (diálogo con foco en "sí").
- **Beta 27 (2026-12-06):** `Ask(title, note, danger)` en Levels (con `danger` el foco arranca en No), Quitar y Eliminar con Sí / No; `ui/Aviso.kt` (`Aviso.show`, `AvisoHost` en MainActivity: cartelito abajo, sin foco, 5 s).
- **Beta 28 (2026-12-06):** `Section.INDEX` ("Index", ícono Storage, entre Buscar y Ajustes) con SourcesCard, IndexCard, TmdbCard, TechCard y ExcludedCard; Ajustes con Update, Size, Player, Simkl y About. En el teléfono también en la barra. Los textos dicen "Index → …".
- **Beta 29 (2026-12-06):** `rememberLib` con un solo `combine` de los flujos del DAO + `conflate` + `transform` (el armado no se cancela; como mucho cada 500 ms) — antes `produceState` con 9 claves se reiniciaba con cada escritura y, indexando, la biblioteca no terminaba nunca (causa deducida del código, no confirmada en la tele). `Section.OTROS` eliminada: `Level.OthersL` + `OthersScreen` (Levels) y `OthersCard` al final de Index. `update/JustInstall.kt` (`JustInstallButton`, link fijo `releases/download/beta/JustAnotherPlayer.apk`), `Updater.downloadTo`, `Player.offerJust` para el cartel.
- **Beta 30 (2026-12-06):** `Simkl.syncSoon()` (umbral 1 min) desde `MainActivity.onStart` y un bucle cada 10 min que se corta en `onStop`. **Ojo:** desde la beta 24 `syncSoon()` existía pero nadie la llamaba (la bitácora decía lo contrario).
- **Beta 31 (2026-12-06):** `Library.every` (minutos: 0 a mano, 1 al abrir, 60/360/1440; migra `reindexAuto`), `usbScan`, `lastAutoScan` guardado; `Background.schedule` con el intervalo elegido (policy UPDATE si cambió); `Simkl.every` (10/30/60/0) y el bucle de `MainActivity` lo respeta.
- **Beta 32 (2026-12-06):** Próximamente. `scan/Soon.kt` (puro, probado: `calendarTimes`, `soonList`, `soonGroup`, `countdown`, `soonLine`), `scan/SoonRepo.kt` (prefs "proximamente": pinned, items en JSON; refresca cada 3 h o con "Actualizar"), `Tmdb.next`, `Simkl.watchingShows` + `parseWatching`, `ui/SoonUi.kt` (`soonItems`), Pill «Próximamente» en `ShowScreen`. Calendario público de Simkl con hora (~33 días, ~2 MB). 46 tests JVM.
- **Beta 33 (2026-12-06):** `missingInSimkl` + `addToListBody` (SimklSync, probados) y `Simkl.addMissing` al final de `sync` (si cambió el hash de lo del disco o cada 6 h; prefs `sentToList` para no reenviar; POST `/sync/add-to-list` de a 50). 47 tests JVM.
- **Beta 34 (2026-12-06):** `SimklCard` primera en Index, fuera de Ajustes.
- **Beta 35 (2026-12-06):** Sagas. `TitleRow.collectionId/collection` (Room v9, -1 = sin mirar), `Tmdb.Details.collectionId`, `Tmdb.collection`, `Library.fillCollections` (completa las viejas en `onStart`, 3 a la vez), `scan/Sagas.kt` (puro, probado: `sagas`, `sagaName`), `SagaRepo` (prefs "sagas", 30 días), `ViewPrefs.movieSagas`, `SagaPoster`, `Level.SagaL` + `SagaScreen` (`Screen(scroll = false)` porque adentro va un LazyColumn), fila «Sagas» en Inicio. 49 tests JVM.
- **Beta 36 (2026-12-06):** Sagas pasa a ser ítem del menú lateral (`Section.SAGAS`, debajo de Series), limpio, sin filtros; fuera el botón de Pelis.
- **Beta 37 (2026-12-06):** «¿Es esta?» para lo que TMDb no reconoce: búsqueda tolerante (`queryVariants`, `spelling`, `pickSuggestion`), `SuggestRepo`, `Library.suggestPending`, pregunta en la ficha del Otro video y `Level.ConfirmL` (Index › Por confirmar). Nunca asigna sola; "No" no vuelve a preguntar.
- **Beta 38 (2026-12-06):** Explorar: botón al lado de «Quitar» en cada carpeta de Fuentes; `Level.ExploreL`, `ui/ExploreUi.kt`, `scan/Explore.kt`, `Library.explore/addOne`, `SourceFs.listAll`.
- **Beta 39 (2026-12-06):** Explorar: Atrás vuelve a la carpeta elegida (no al menú).
- **Beta 40 (2026-12-06):** carpetas anidadas: cada archivo una sola vez (`scan/Nest.kt`, `SkipFs`, `dropNested`), Eliminar saca todas las filas del mismo archivo, aviso al agregar.
- **Beta 41 (2026-12-06):** capítulos por salir en gris en la ficha de la serie (con «Próximamente» prendido).
- **Beta 42 (2026-12-06):** retomar desde otro dispositivo con Simkl (`/sync/playback`).
- **Beta 43 (2026-12-06):** subtítulos externos (.srt, .ass…) en la ficha.
- **Beta 44 (2026-12-07):** el botón de Just compara la versión instalada con la última de GitHub (Instalar / Actualizar a beta N / Al día).
- **Beta 45 (2026-12-07):** Universo Marvel y Universo DC en Sagas (palabras clave de TMDb).
- **Beta 46 (2026-12-07):** el foco que Android tira al menú sin que el usuario vaya vuelve al contenido; regla de revisar el foco en cada pantalla nueva.
- **Beta 47 (2026-12-07):** Por confirmar: al responder Sí/No el foco pasa a la fila vecina antes de que la fila se vaya.
- **Beta 48 (2026-12-07):** asignar carpeta → serie desde Explorar, con vista previa; la regla vale para escaneos futuros.
- **Beta 49 (2026-12-07):** serie → temporada (nivel 3) → capítulo; tarjetas de temporada.
- **Beta 50 (2026-12-07):** imagen de TMDb en cada capítulo (si no, póster de la temporada).
- **Beta 51 (2026-12-07):** foco en la ficha nueva tras elegir en TMDb; Volver desde el menú con ficha abierta sube un nivel.
- **Beta 52 (2026-12-07):** carpeta asignada: capítulos sueltos sin temporada → temporada 1.
- **Beta 53 (2026-12-07):** reestrenos/ediciones, «Serie - 01» como capítulo, y por qué no se reconoció algo en su ficha.
- **Beta 54 (2026-12-07):** «SpiderMan» = «Spider-Man» al comparar con TMDb.
- **Beta 55 (2026-12-07):** filtro de subtítulos en el idioma de la tele (todas/con/sin), internos y externos.
- **Beta 56 (2026-12-07):** Otros videos: nombre del archivo y por qué no se reconoció en cada fila.
- **Beta 57 (2026-12-07):** «Volver a escanear esta carpeta» en Explorar.
- **Beta 58 (2026-12-07):** reconoce los que quedaban en Otros videos (cámara, títulos en otros idiomas, sin año, apóstrofo, [grupo], AKA, Sample).
- **Beta 59 (2026-12-07):** vuelve a buscar sola lo no reconocido (cada semana y con cada beta que reconoce mejor), botón en Otros videos, «Escanear» por carpeta, relee los .srt.
- **Beta 60 (2026-12-07):** quitar una serie entera (opción A), Excluidos agrupado, consejo de Just con traducción de subtítulos.
- **Beta 93 (2026-12-08):** el foco llega a «Buscar subtítulos online» (filas ancladas a la izquierda).
- **Beta 94 (2026-12-09):** Ajustes › Modo de pantalla (Automático/TV/Teléfono) e Importar backup desde otra carpeta (selector de Android o explorador de tele/USB/PC).
- **Beta 95 (2026-12-09):** modo TV forzado = siempre acostada.
- **Beta 96 (2026-12-09):** marca de Ber: Montserrat cursiva + Exo, azul #00B3FF, diafragma con destello en el menú, ícono con texto y banner nuevos.
- **Beta 97 (2026-12-09):** fondos a pantalla completa, renglón año · duración · ★ · géneros e insignias de borde fino (HDR10 + DV, Subs: Español).
- **Beta 98 (2026-12-09):** menú de TV de solo íconos que se despliega con el foco, por encima del contenido, sin borde (estilo A).
- **Beta 99 (2026-12-09):** animación de inicio (con sonido, solo al abrir desde cero), fondo de nebulosa, línea curva sutil del menú que se desliza con él, ícono y Acerca de solo con el diafragma.
- **Beta 100 (2026-12-09):** teléfono con el diseño C: encabezado fijo con degradado (logo = Inicio, lupa, botones Pelis/Series/Empezadas/Próximamente al 75 %), barra de abajo Inicio/Sagas/Index/Ajustes y nebulosa oscurecida al 75 %.
- **Beta 101 (2026-12-09):** encabezado del teléfono estilo banner (diafragma + FLAREBELT + «MOVIES · SERIES · EPISODES») y botones de arriba a su tamaño original (al 75 % de la beta 100 quedaban muy chicos; un primer intento sin «hacelo» se canceló).
- **Beta 102 (2026-12-09):** diafragma nuevo (paletas metálicas azuladas, destello largo) en ícono, menú de TV, encabezado del teléfono, Acerca de, widgets y banner de TV.
- **Beta 103 (2026-12-09):** encabezado del teléfono opaco hasta los botones (no se empasta al bajar) y 20 dp de aire bajo los botones. Maquetas, maqueta HTML y generador del diafragma guardados en el repo.
- **Beta 104 (2026-12-09):** animación de inicio nueva, con la caja negra borrada cuadro a cuadro y fundido a la app (no a negro).
- **Beta 105 (2026-12-09):** en el teléfono la intro se funde con un fondo azul noche que llega a negro en degradado, sin franja.
- **Beta 106 (2026-12-09):** ☕ Invitame un cafecito en Ajustes (Cafecito y PayPal). En la TV o sin navegador muestra QR, generados con un encoder propio (`util/Qr.kt`, testeado con zxing).
- **Beta 107 (2026-12-09):** las fuentes desconectadas se vuelven a probar al abrir la app (un escaneo fallido con la PC dormida las dejaba desconectadas) y el destacado de Pelis no desaparece si no hay pelis disponibles.
- **Beta 108 (2026-12-09):** Rankings personales (tus puntajes de Simkl de 1 a 10, solo lo del disco, filtros de estrellas múltiples y Todo/Pelis/Series), filtro «Mis favoritos» en Pelis y Series y Ajustes › Mis favoritos (desde 6 a 10).
- **Beta 109 (2026-12-09):** no se cierra al entrar a una carpeta de memoria o USB; «Memoria del teléfono» en el teléfono; «¿Es…?» con «Ver detalles» y el nombre completo del archivo.
- **Beta 110 (2026-12-09):** títulos latinos de TMDb al identificar; corregir un capítulo arregla todos los de esa serie.
- **Beta 111 (2026-12-09):** bienvenida en Inicio con 3 pasos y aviso al enchufar un USB, disco o SD nuevo.
- **Beta 112 (2026-12-09):** la bienvenida y el aviso de USB con íconos, borde en degradado y brillo, como la maqueta.
- **Beta 113 (2026-12-09):** textos de la bienvenida y código de Simkl visibles en el teléfono.
- **Beta 114 (2026-12-09):** «¿De dónde?» con íconos, tamaño y espacio libre; botones de «Quitar o borrar» acomodados.
- **Beta 115 (2026-12-09):** puntuar con estrellas desde la ficha (sube a Simkl) y fila de géneros en Rankings.
- **Beta 116 (2026-12-09):** filtro «Mis favoritos» con segundo click «Sin puntaje».
- **Beta 117 (2026-12-09):** tarjeta de apoyo con texto para todos los países, PayPal primero y logos; código de Simkl «desde un navegador».
- **Beta 118 (2026-12-09):** indexar la raíz del teléfono o del USB ya no falla por Android/data.
- **Beta 119 (2026-12-10):** fondo del destacado entero, bajando detrás de la primera fila y fundido en la galaxia.
- **Beta 120 (2026-12-10):** fondo grande al azar en Sagas, Empezadas, Próximamente y Rankings.
- **Beta 121 (2026-12-10):** el fondo sube con la lista sin cortarse; Próximamente translúcido.
- **Beta 122 (2026-12-10):** Buscar con fondo grande al azar.
- **Beta 123 (2026-12-10):** géneros con orden, filtros (compartidos con Pelis y Series) y fondo al azar.
- **Beta 124 (2026-12-10):** multi-idioma, 1ª parte: `Lang.kt` + `FlareApp`, Ajustes › Idioma con el ícono 文/A, textos en `strings.xml` (inglés por defecto + español neutro), README en inglés de portada y README.es.md. Faltan 11 idiomas (beta 125). TMDb sigue en `es-AR` (pregunta abierta).
- **Beta 128 (2026-12-10):** multi-idioma, 2ª parte: los 13 idiomas completos (textos, plurales y widgets), `ui_lang` por idioma para TMDb, validador `tools/i18n_check.py`.
- **Beta 129 (2026-12-10):** al cambiar de idioma también cambia el póster (salvo los elegidos a mano).
- **Beta 130 (2026-12-10):** reproducir por SMB: conexión reusada por fuente, lectura adelantada y reconexión sin cortar (adelantar se colgaba en el teléfono).
- **Beta 131 (2026-12-10):** aviso en primer plano mientras se reproduce, para que el teléfono no congele a FlareBelt.
- **Beta 132 (2026-12-10):** adelanto de lectura que crece de a poco: abrir videos grandes por red vuelve a ser rápido.
- **Beta 133 (2026-12-11):** filas en la pantalla de inicio de Android TV y «Seguir viendo» de Google TV.
- **Beta 125 (2026-12-10):** TMDb en el idioma de la app (`TmdbLang`) y `Library.relang()` al cambiar de idioma.
- **Beta 126 (2026-12-10):** vista y posición por carriles separados (`WatchRow.resumable`): se retoma aunque esté vista; Empezadas solo lo no visto.
- **Beta 127 (2026-12-10):** versiones como tarjetas con ícono MKV/MP4 (maqueta `design/mockups/versiones`), botón sin formato, TMDb con el idioma que muestra la pantalla (`ui_lang`).
- **Beta 92 (2026-12-08):** Eliminar archivo con la ruta entera en letra chica.
- **Beta 91 (2026-12-08):** sin el filtro Género (queda la fila de Géneros).
- **Beta 90 (2026-12-08):** «Vista» en vez de la tilde, info técnica a la derecha, Recientes sin nada encima, orden del widget Pelis sin ver.
- **Beta 89 (2026-12-08):** widget Próximos episodios con el orden de Próximamente.
- **Beta 88 (2026-12-08):** vista previa de los widgets con datos de ejemplo, ícono más grande.
- **Beta 87 (2026-12-08):** «agregada» = fecha de descarga del archivo (no la del escaneo).
- **Beta 86 (2026-12-08):** cuatro widgets del teléfono con Simkl (Ver a continuación, Próximos episodios, Pelis sin ver, Pelis por venir).
- **Beta 85 (2026-12-08):** menú con pastilla azul siempre, destacado configurable (5 s), más al azar y por sección.
- **Beta 84 (2026-12-08):** Recientes con pósters a la mitad del tamaño.
- **Beta 83 (2026-12-08):** botones azules con foco se vuelven blancos.
- **Beta 82 (2026-12-08):** destacado en Inicio, Series, Sagas y Empezadas; Géneros en Series.
- **Beta 81 (2026-12-08):** el destacado rota, info año · género · duración con insignias, «+» de versiones.
- **Beta 80 (2026-12-08):** filtros chicos con íconos y botón Género.
- **Beta 79 (2026-12-08):** foco estilo Dune (la luz es el borde del botón).
- **Beta 78 (2026-12-08):** ficha y Géneros sin cortes, capítulos de vidrio.
- **Beta 77 (2026-12-08):** fondo y menú casi negros, fundidos sin cortes.
- **Beta 76 (2026-12-08):** fila Géneros en Pelis (géneros de TMDb guardados en segundo plano).
- **Beta 75 (2026-12-08):** destacado rotativo y Recientes (10 + «Ver todas») arriba de Pelis.
- **Beta 74 (2026-12-08):** menú lateral épico (borde curvo de luz, pastilla brillante, logo con play), fondo espacial, fundidos a negro y tarjetas de vidrio.
- **Beta 73 (2026-12-08):** foco neón y renglones de escritura con forma de campo.
- **Beta 72 (2026-12-08):** «Eliminar archivo» abre con el foco en Cancelar.
- **Beta 71 (2026-12-08):** sin el cartel «Lo que viene» en Inicio.
- **Beta 70 (2026-12-07):** subtítulo siempre guardado (MediaStore o carpeta propia) y cartel claro.
- **Beta 69 (2026-12-07):** subtítulos online (la 68 es igual a la 67) (OpenSubtitles) con guardado al lado o en Documentos.
- **Beta 67 (2026-12-07):** borrar reescanea la carpeta; actualizaciones en rojo.
- **Beta 66 (2026-12-07):** filtros Calidad, HDR y Formato.
- **Beta 65 (2026-12-07):** ventanita de texto sin trabarse al cerrar el teclado.
- **Beta 64 (2026-12-07):** HDR10 y HDR10+ leídos del video HEVC (antes salían como SDR).
- **Beta 63 (2026-12-07):** buscador rediseñado con abecedario.
- **Beta 62 (2026-12-07):** Buscar ya no se cuelga con «Aceptar» (se cierra el teclado).
- **Beta 61 (2026-12-07):** buscador, backup y restauración, reparto, imágenes elegibles, subtítulos preferidos, interfaz de teléfono.
- **Para TMDb:** tres grupos Pelis / Series / Otros videos (REQUISITOS §2b). El índice agrupa por ID de TMDb (varias versiones por peli, lo visto es de la peli). Estreno: `release_date` mundial.
- **Ficha de peli:** REQUISITOS §13 (decisiones del 5 dic sobre la ficha de NOVA). Va en la etapa de pantallas de TV.
- **Orden de trabajo siguiente:** TMDb → pantallas de TV → reproducción con JAP → Simkl → análisis técnico →
  marcar en bloque y Próximamente → backup → teléfono.
