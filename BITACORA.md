# Bitácora

Cada charla agrega su entrada **arriba de todo** (lo más nuevo primero). Formato en [LEER-PRIMERO.md](LEER-PRIMERO.md).

## 2026-12-18 · FlareBelt · beta 135: el control llega a los botones de cada carpeta (Claude, FlareBelt)
- En Ajustes › Fuentes, Explorar/Escanear/Quitar de cada carpeta están a la derecha y "Agregar desde la TV" / "Agregar carpeta" a la izquierda: con arriba/abajo el control los salteaba (pasaba directo de un agregar al otro). Ahora se encadenan a mano con focusProperties: agregar ↔ Explorar de la carpeta vecina (`SourcesUi.kt`). Compila; no se vio en la tele.
- También 2026-12-14: licencia GPL-3.0 en el repo (sin beta, [skip ci]) para la ficha de AlternativeTo que cargó Ber (pendiente de aprobación).

## 2026-12-13 · FlareBelt · beta 134: la ficha no corta el título en la tele chica (Claude, FlareBelt)
- En una Android TV vieja (poca resolución) el título y la primera línea de la ficha de película quedaban cortados: Compose corría la pantalla para acomodar «Reproducir». Ahora, con el foco en los botones de arriba, la ficha vuelve al tope y baja solo lo justo si los botones no entran (`Levels.kt`, `FichaScroll`). Compila; no se vio en la tele vieja.
- Releases: a pedido de Ber se borraron las releases beta-1 a beta-130 (quedan 131-133; las etiquetas siguen). Efecto colateral: CI numeraba contando releases y publicó una "beta-4" sobre la etiqueta vieja; se borró (0 descargas), la 133 volvió a ser la última, y CI ahora numera por la etiqueta beta-N más alta + 1 (`build.yml`).
- Descargas al 2026-12-12: 284 en total; beta 132 con 19 (unas 17 ajenas), 3 estrellas de cuentas desconocidas, 33 visitantes únicos en 14 días, 1 desde Reddit.

## 2026-12-11 · Orejón · beta 5: sonido más limpio + balance (Claude, Orejón 1)
Ber: «hace las 2» (cartel claro en vez del 404 + sonido más limpio y balance). A mitad de camino avisó: «tiene mucho filtro anti ruido, se escucha bien lo que está cerca y lo lejos nada».
- **Beta 5** (a680d66): reductor de ruido con interruptor, **apagado por defecto**: apagado, el micrófono del teléfono/USB va crudo (`UNPROCESSED` si el equipo lo tiene, si no `MIC`) y oye lo lejano; prendido, `VOICE_RECOGNITION` + `NoiseSuppressor` del sistema (reinicia el audio). Bluetooth sigue con `VOICE_RECOGNITION`. Silencio limpio (expansor 1:3 bajo -50 dBFS, hasta -24 dB; apagado por defecto). Atajos de EQ Voces/Agudos+/Calle/Plano (biquads RBJ). En Ajustes: cortar retumbe (pasa altos 100 Hz, prendido) y balance I/D (solo baja el otro lado). Cadena: graves → EQ → silencio → volumen → limitador → balance.
- Actualizador: si GitHub da 404 (repo privado) lo dice claro en vez de «404». Hacer público el repo lo tiene que hacer Ber (Settings → Change visibility).
- Compila, 14 tests JVM pasan (5 nuevos: EQ, estantes, silencio limpio, balance). Emulador: escucha con fuente cruda y con reductor, cambia EQ en vivo, Ajustes bien; sin crash. No se probó en el teléfono.
- Ojo: el micrófono de un auricular Bluetooth trae su propio filtro de cerca (en el firmware): eso no se puede apagar desde Android.

## 2026-12-11 · Orejón · beta 4: Bluetooth sin filtros de llamada (Claude, Orejón 1)
Ber probó la 3: con el micrófono del FiiO BTR13 «casi no hay latencia», pero «se escucha horrible». «Hacelo».
- **Beta 4** (23831ca): micrófono Bluetooth con `VOICE_RECOGNITION` (antes `VOICE_COMMUNICATION`, con cancelación de eco/ruido de llamada) y `setPreferredDevice` a la entrada SCO/LE (`Routes.btMicInput`). `BandMeter` (pasa altos Butterworth de orden 8 a 6 y 11 kHz) mide del sonido si llegan ≈8 kHz, ≈16 kHz o banda completa; se muestra con micrófonos que no son el del teléfono. 4 tests nuevos.
- Sin confirmar en el teléfono: que `VOICE_RECOGNITION` siga tomando el Bluetooth en modo llamada (si suena como el del teléfono, volver a `VOICE_COMMUNICATION`).
- Pendiente de Ber: ¿repo público? (la app muestra 404 al buscar actualizaciones) y si aparece «USB» con el BTR13 por cable.

## 2026-12-11 · Orejón · beta 3: elegir el micrófono (Claude, Orejón 1)
Ber probó la 2: «anda», pero «mucho ruido, faltan modificadores de audio». Igual pidió primero «quiero poder usar el micrófono del fiio» (beta 3 ya aprobada). También pidió balance (propuesto para después, sin «hacelo»).
- **Beta 3** (ed6c027): selector «Escuchar desde» (teléfono, USB-C, cable, Bluetooth), guardado en Prefs. Bluetooth en modo llamada: Android 12+ `setCommunicationDevice` (prefiere LE Audio), antes `startBluetoothSco` esperando `SCO_AUDIO_STATE_CONNECTED`; `Bt.off` siempre al terminar. Fuente `VOICE_COMMUNICATION` para Bluetooth; si micrófono y salida son el mismo Bluetooth, salida `USAGE_VOICE_COMMUNICATION` y aviso de atraso. Todo el arranque pasa al hilo de audio. Si el elegido no está, usa el del teléfono y avisa; si se desconecta, pausa. 3 s de gracia al arrancar (el modo llamada mueve dispositivos). Permisos: MODIFY_AUDIO_SETTINGS, BLUETOOTH (≤30), BLUETOOTH_CONNECT (se pide al elegir Bluetooth).
- Compila, tests JVM pasan, emulador: el menú y el micrófono del teléfono andan. **El Bluetooth no se pudo probar** (el emulador no tiene).

## 2026-12-11 · Orejón · beta 2: menos atraso (Claude, Orejón 1)
Ber probó la 1: «hay mucha latencia». Usa un FiiO BTR13 (Bluetooth, también placa USB-C). Pidió el micrófono Bluetooth; se priorizó el atraso. «Hacelo».
- **Beta 2** (da6ea3d): reconoce placas USB-C (`TYPE_USB_DEVICE`/`USB_ACCESSORY`; antes el BTR13 por cable daba «Sin auriculares»). Cola de salida propia de 2 bloques que crece de a uno con cada corte; si la cola o el micrófono se atrasan, se tira lo viejo (no se confía en `bufferSizeInFrames`: el emulador lo ignora). Micrófono `VOICE_RECOGNITION`, siempre el del teléfono. Atraso aproximado en pantalla (timestamps de `AudioRecord` y `AudioTrack`).
- Consejo a Ber: el BTR13 por cable USB-C saca el atraso del Bluetooth; por Bluetooth, bajar de LDAC a AAC/SBC o usar aptX Adaptive/LL si aparece.
- Micrófono Bluetooth pasa a la beta 3 (aprobado: las dos formas, a distancia y todo en el mismo auricular, con aviso de atraso).
- Compila, tests JVM pasan, emulador sin crash (132 ms en el emulador, bloques de 22 ms). No se midió en el teléfono.

## 2026-12-11 · Orejón · beta 1: escuchar en vivo (Claude, Orejón 1)
Ber: «hacé la beta 1» (antes de contestar las 10 preguntas de `docs/PENDIENTES.md`).
- **Beta 1** (51acd7e): Kotlin + Compose, `app.orejon`, minSdk 28. Botón gigante ESCUCHAR/PARAR con anillo medidor; mic del teléfono (`MIC`) → auriculares (cable > USB-C > Bluetooth) con `AudioRecord`/`AudioTrack` de baja latencia; volumen con tope (raya roja, se cambia en Ajustes), rampa de 300 ms y limitador fijo a -3 dBFS siempre prendido; servicio en primer plano tipo micrófono con «Parar»; sin auriculares no arranca; si se desconectan, pausa y avisa (franja, notificación y vibración); aviso de volumen alto una vez. Ajustes: tope, actualizador (copiado de FlareBelt) y Acerca de. Inglés y español.
- Provisorio con la opción recomendada (anotado en `docs/PENDIENTES.md` del repo): 1 minSdk 28, 2 pausar y avisar, 9 diseño (oscuro/claro, acento naranja, ícono de oreja con ondas).
- Firma: keystore nuevo generado en la sesión (Ber estaba en el laburo sin admin, eligió esa opción); Ber cargó los 4 secretos a mano en GitHub y lo guarda en su Drive. Desde la nube no se pueden cargar secretos (`gh` sin sesión).
- Compila, 5 tests JVM (limitador y rampa) pasan. En emulador: arranca, escucha, para, avisa sin auriculares; sin crash. No se probó el sonido real ni la latencia.
- Ojo: el repo es privado → el actualizador de la app no ve las betas y el link pide estar logueado. Recomendado hacerlo público (Ber no decidió).
- El acceso de la app de Claude a Orejon se cayó a mitad de la charla; volvió cuando Ber lo agregó en github.com/settings/installations.

## 2026-12-11 · Orejón · charla nueva (Claude)
- Nació **Orejón**: audífono de emergencia para cuando Ber se olvida los audífonos (micrófono del teléfono o Bluetooth → auriculares, con mejoras y subtítulos).
- Se creó el repo privado `bersoage/Orejon` con `CLAUDE.md`, README y `docs/` (REQUISITOS, ARQUITECTURA, PENDIENTES). Sin código.
- Ficha nueva: [apps/orejon.md](apps/orejon.md).
- Decisiones de Ber: el nombre «Orejón» («me gusta»); la programa «su Claude del laburo» con estas ideas.

## 2026-12-11 · FlareBelt · beta 133: filas en el inicio de la tele (Claude, FlareBelt 5)
Ber: «Qué hace falta para tener una fila en el launcher como tiene nova y YouTube y smartube». «Dale».
- **Beta 133** (6149026): `widget/HomeChannels` con `androidx.tvprovider` 1.1.0. Canal «FlareBelt» (empezado + próximo capítulo de Simkl, aparece solo), «Películas sin ver» y «Próximos episodios» (la tele pregunta una vez cada uno, de a uno por apertura). Lo empezado va también a «Seguir viendo» de Google TV (si el usuario lo saca, no se repone).
- Cada tarjeta abre su ficha: TvRoot ahora atiende `WidgetNav.pending` con el foco en la ficha.
- Se actualiza con los widgets (al salir, al sincronizar) y al volver del reproductor.
- Compila y pasan los tests JVM. Ber la probó en la tele: «Quedó de 10». (También se probó y sacó tvOS Launcher de techgenius1.)
- Mismo día: en la tele de Ber se probó Aura (launcher, cookedzera/aura-tv v8.0) y se desinstaló; se sacaron 21 apps de fábrica (pm uninstall -k --user 0: streamings, apps de Japón/Australia, extras de TCL y Google) y animaciones a 0.5. Pluto TV se reinstaló desde el Play Store.

## 2026-12-10 · FlareBelt · beta 132: abrir videos grandes por red vuelve a ser rápido (Claude, FlareBelt 5)
Ber: con la 131 «más estable pero entra más lento a videos grandes». «Hacelo».
- Causa: desde la 130 cada pedido leía 8 MB por adelantado; al abrir un MKV Just hace varios pedidos chicos y cada uno traía 8 MB de la PC.
- **Beta 132** (14cf5a5): el adelanto empieza en 256 KB (pedazos de 64 KB) y crece con lo enviado hasta 8 MB. Test nuevo: un pedido chico cortado lee menos de 2 MB.
- Cartel en Just si la carga tarda: descartado (Ber: «Just lo dejamos entonces»).
- Compila y pasan los tests JVM. No se probó en el teléfono.

## 2026-12-10 · FlareBelt · beta 131: FlareBelt despierto mientras reproduce (Claude, FlareBelt 5)
Ber: con la 130 «anda mucho mejor pero no siempre»; «en la tele no pasa». «Hacelo».
- Causa: en el teléfono, con Just adelante, Android congela a FlareBelt (que le pasa el video por 127.0.0.1); al adelantar nadie contesta. La tele no congela apps así.
- **Beta 131** (85a78da): `bg/StreamService`, aviso en primer plano (dataSync) desde que se abre el reproductor hasta que se vuelve; WifiLock de alto rendimiento y WakeLock parcial (tope 6 h). Vale para toda reproducción, también local y USB (pasan por el mismo servidor). Textos en los 13 idiomas.
- Compila y pasan los tests JVM. No se probó en el teléfono.

## 2026-12-10 · FlareBelt · beta 130: adelantar por SMB ya no se cuelga (Claude, FlareBelt 5)
Ber: en el teléfono, al adelantar una peli de la PC el buffer quedaba en cero para siempre; desde «Gestor de archivos +» anda joya. «Hacelo ya ya ya».
- Causa (leyendo el código): cada salto abría una conexión SMB nueva con login, sin reintento; si fallaba, el pedido moría.
- **Beta 130** (4bacee4): `StreamServer` reusa una conexión por fuente, lee 8 MB por adelantado en otro hilo y, si la red se corta, reconecta y sigue desde el mismo byte (6 intentos). La conexión para reproducir espera 6 s (antes 20) antes de darla por caída.
- Tests JVM nuevos con cortes simulados y saltos; pasan. No se probó con la PC real ni en el teléfono.

## 2026-12-10 · FlareBelt · beta 129: el póster sigue el idioma (Claude, FlareBelt 5)
Ber: «Hacelo».
- **Beta 129** (72758a4): al cambiar de idioma, `Library.relang()` también actualiza el póster de cada título con el de TMDb en el idioma nuevo. Los elegidos a mano no se tocan (ArtRepo manda encima). El fondo queda igual.
- Compila y pasan los tests JVM. No se vio en un aparato.

## 2026-12-10 · FlareBelt · beta 128: traducción completa a 13 idiomas (Claude, FlareBelt 5)
Ber: «Ya te dije que arranques» (el «Dale» incluía la 128; lo había tomado solo para la 127).
- **Beta 128** (e795115): 874 textos + 22 plurales traducidos a pt-BR, zh-CN, ja, ko, de, fr, it, ru, tr, id e hi (un subagente por idioma). Cada uno con su `ui_lang`, así TMDb trae la info en ese idioma.
- Widgets traducidos a los 13 (`widgets.xml` estaba solo en rioplatense; ahora la base es inglés).
- Español: 25 textos habían perdido el espacio del borde («Versiónbeta 127», «agregado10/12»); arreglado. El «y» fijo en 4 lugares sale de `and_join`.
- `FlareBelt/tools/i18n_check.py`: valida nombres, placeholders, espacios, apóstrofos y cantidades de plurales contra `values/`.
- Compila, lint sin errores, pasan los tests JVM. No se vio en un aparato.

## 2026-12-10 · FlareBelt · beta 127: versiones como tarjetas (Claude, FlareBelt 5)
Ber: «Me gusta tu maqueta» y «Dale».
- **Beta 127** (3dc3d02): las versiones de la ficha son tarjetas (no píldoras) con ícono de película y etiqueta MKV/MP4, calidad grande y tamaño abajo; la elegida con borde de luz y tilde, las desconectadas atenuadas con enchufe tachado. Título «Versiones». Maqueta en `FlareBelt/design/mockups/versiones/`.
- «Reproducir» / «Reanudar desde…» sin el formato (también el botón de la serie).
- TMDb pide el idioma que muestra la pantalla (`ui_lang` en strings.xml), no el elegido: con Deutsch elegido la pantalla caía al español pero los resúmenes salían en alemán (error de la 125).
- «desconectada» y «y» pasan a strings.xml.
- Compila y pasan los tests JVM. No se vio en un aparato.
- **Próxima, beta 128:** los otros 11 idiomas de FlareBelt (hoy solo hay inglés y español).

## 2026-12-10 · FlareBelt · TMDb en el idioma de la app y carriles separados (Claude, FlareBelt 5)
Ber: «Hacelo» (las dos cosas).
- **Beta 125** (fe69363): títulos, resúmenes, capítulos, temporadas, sagas, reparto y Próximamente se piden en el idioma de la app (`tmdb/TmdbLang.kt`; en español igual que antes: es-AR → es-MX → es-ES; al final inglés). Al cambiar de idioma, `Library.relang()` vuelve a pedir en segundo plano título, resumen y saga de cada peli o serie y todos los capítulos; lo visto, el progreso, las imágenes y las correcciones no se tocan. Si falla algo, se reintenta al abrir la app. La búsqueda para identificar archivos sigue en es-AR (los nombres de archivo vienen en castellano).
- **Beta 126** (abebc2d): vista y posición por carriles separados. Se retoma desde la posición aunque esté vista (un recap a medias), con «Retomar desde» y «Desde el principio». Empezadas y «Seguir viendo» siguen siendo solo lo no visto. Marcar vista o no vista ya no borra la posición. A Simkl se manda lo mismo que antes.
- Ojo: la beta 125 que tenía anotada la sesión de idiomas (los otros 11) pasa a ser la próxima libre.
- Compilan y pasan los tests JVM (8 de `TmdbLangTest`, 3 de `ResumeTest`). Nada probado en un aparato.

## 2026-12-10 · JustAnotherPlayer · capturas reales en la portada (Claude, FlareBelt 5)
Ber: «Sí, subilas» (sus capturas del teléfono con Just beta 23).
- README y README.es.md (62cdaf0, sin beta): los 4 dibujos se reemplazan por capturas reales en `docs/capturas/`, en inglés para README y en español para README.es: panel de sonido, efectos, sincronía flotante, subtítulos en inglés traducidos al español (nueva, en ambos) y barra (ahora en su sección).
- Barra de estado y nombre del archivo borroneados. «Efectos» en español es la captura de la tele (no había del teléfono).
- Se borra la línea «las imágenes son ilustraciones». Se borraron los 4 dibujos.

## 2026-12-10 · FlareBelt + JustAnotherPlayer · idiomas (1ª parte) e ícono de idioma (Claude, FlareBelt 5)
Ber: «arranca ambas» (lo último de JAP y FlareBelt).
- **JustAnotherPlayer beta 24** (81522a5): el botón de Ajustes del reproductor está siempre habilitado (antes solo con video), y Ajustes › Idioma lleva el ícono 文/A en el renglón y en el diálogo.
- **FlareBelt beta 124** (3c012c6): `Lang.kt` + `FlareApp` (idioma por app en Android 13+; abajo guarda y reabre), 871 frases + 22 plurales a `strings.xml`, inglés por defecto y **español neutro** (Movies/TV Shows/Episodes · Películas/Series/Episodios). Enums, géneros, cuenta regresiva de Próximamente, widgets y fechas siguen el idioma; las comparaciones de idioma de audio/subs usan `langKey`.
- **Ajustes › Idioma** con el ícono 文/A, después de «Actualizar» (el foco al abrir no cambia). «¿Error de traducción?» en Acerca de, solo texto (no agrega foco).
- README en inglés como portada y README.es.md en español neutro, con «🌍 En 13 idiomas».
- Quedan en español a propósito: el informe de fallos, el leeme del backup, regex del analizador de nombres, y TMDb sigue pidiendo `es-AR` (pregunta abierta para Ber).
- Compiló y pasan los 100 tests JVM; nada se probó en un aparato. **Beta 125:** los otros 11 idiomas.

## 2026-12-10 · JustAnotherPlayer · README sin contradicción en la traducción (Claude, FlareBelt)
Ber notó que la portada de Just no tiene capturas reales (son 4 dibujos marcados «illustration») y pidió: «arreglá ambos idiomas antes de las capturas».
- **README.md y README.es.md** (3022431): arriba decía que traduce los subtítulos «sin descargar nada», y la sección de subtítulos dice que baja el idioma. Ahora: se traduce en el aparato, la primera vez baja ese idioma y después anda sin conexión. El CI ignora los `.md`: no salió beta.
- Sigue: reemplazar los dibujos por capturas reales (hay 2 en `FlareBelt/design/capturas`; las demás hay que sacarlas de la tele con permiso de Ber o que las saque él).

## 2026-12-10 · GestuBernS · 13 idiomas e ícono de idioma (Claude, FlareBelt 5)
Sigue el pedido de Ber de que todas las apps sean multi-idioma, con el ícono universal de idioma.
- **GestuBernS beta 21** (6645b1e): todos los textos a `strings.xml` (484 frases + 8 plurales) en los mismos 13 idiomas; inglés por defecto, español neutro (el original era rioplatense: «tienes», «activar», «teléfono»). No falta ninguna clave en ningún idioma.
- Acciones, movimientos, áreas, lugares, posiciones del launchpad, fondos y modo del motor son enums con `@StringRes`: se traducen al mostrarse, y la configuración guardada no cambia.
- Quedan como dato, sin traducir: el nombre por defecto «Launchpad 1» y «Carpeta» de las carpetas ya creadas, y los comandos shell.
- **Ajustes › Idioma** arriba de todo, con el ícono 文/A en el renglón y en el diálogo. Usa el mismo `Lang.kt` que Q'App: idioma por app en Android 13+ y, en los anteriores, guarda la elección y reabre la pantalla. «¿Error de traducción?» en Acerca de abre los issues.
- README y README.es.md: sección «🌍 13 idiomas» y hoja de ruta al día. Se borró el aviso «por ahora en español».
- **FlareBelt:** Ber: «123 ocupada usa la 124». Lo mío va **desde la beta 124**.
- Compiló; nada se probó en un aparato.

## 2026-12-10 · Q'App · 13 idiomas e ícono universal de idioma (Claude, FlareBelt 5)
Ber: «al idioma de todas las app pongámosle un ícono universal por si alguien se equivoca de idioma pueda saber que ahí se cambia» (mandó una imagen: globo gris con 文 y globo azul con A, con flechas). Después: «lo del ícono podés hacerlo ya directamente en las que aún no empezaste».
- **Q'App beta 29** (84fd6cb): todos los textos a `strings.xml` (554 frases + 10 plurales) en los mismos 13 idiomas de JAP; inglés por defecto, español neutro. Widgets, notificaciones, accesos directos, mosaicos y nombres de íconos de grupo también.
- `Lang.kt`: en Android 13+ usa el idioma por app del sistema (`locales_config.xml`); en los anteriores guarda la elección y reabre la pantalla. `t()`/`tp()` para textos y plurales.
- **Ajustes › Idioma** arriba de todo, con el **ícono de idioma** (`res/drawable/ic_language.xml`, vector propio dibujado igual a la imagen de Ber) en el renglón y en el diálogo. «¿Error de traducción?» abre los issues de GitHub.
- El canal de notificación sigue con id `activas` (no se traduce el id, solo el nombre).
- README y README.es.md con la sección «🌍 13 idiomas» (146441b).
- El ícono va también en JAP (al final, junto con lo de Ajustes), G2B y FlareBelt desde que se empiecen.
- **FlareBelt:** Ber avisó que las betas 121 y 122 también están ocupadas por el otro chat: lo mío va **desde la 123**.
- Compiló; nada se probó en un aparato.

## 2026-12-10 · JAP, G2B y Q'App · portadas en inglés (Claude, FlareBelt 5)
Ber: «si necesitas tiempo enfocate en las portadas». Y sobre FlareBelt: «mandé a hacer la beta 119 y 120, fijate hacer tu cambio recién en la 121 cuando esté lista».
- **README.md en inglés** (la portada que ve todo el mundo) y **README.es.md** en español neutro, con un enlace arriba para cambiar de idioma. Commits: JAP 143d2a8, G2B 7068685, Q'App c6fd408 + 5b241ad.
- JAP: sección «🌍 En 13 idiomas» con cómo avisar errores de traducción. G2B y Q'App avisan que la app por ahora está en español y que los otros idiomas vienen.
- JAP: el CI ahora ignora cualquier `.md` (antes solo `README.md`); se subió con `[skip ci]`, así que no salió ninguna beta.
- **FlareBelt** queda para después de la beta 120 del otro chat: la portada y los idiomas van recién en la 121.
- Q'App en idiomas: empezado en local, sin subir (`Lang.kt`, `t()`/`tp()` y la tabla de unas 400 frases en inglés y español neutro).

## 2026-12-10 · JustAnotherPlayer · 13 idiomas (Claude, FlareBelt 5)
Ber pidió que todas las apps sean multi-idioma («necesito el mejor resultado por el tema de las donaciones»). Eligió todo dentro del APK, español **neutro** y README en inglés y español. Orden: JAP, Q'App, G2B, FlareBelt.
- **JustAnotherPlayer beta 23** (15e61ff): inglés (por defecto), español neutro, portugués de Brasil, chino simplificado, japonés, coreano, alemán, francés, italiano, ruso, turco, indonesio (`values-in`) e hindi. No falta ninguna clave en ningún idioma.
- `values-es` pasó a neutro: «Reproduce», «mantén presionado», «tienes», «toca».
- **Ajustes › General › Idioma**: «Igual que el sistema» o cualquiera de los 13, con nombres nativos. Al cambiarlo se reabre Ajustes (`Utils.withAppLanguage`, `attachBaseContext` en las 3 actividades). En Acerca de, «¿Error de traducción?» abre los issues de GitHub.
- `locales_config.xml` ya existía (venía del original); se sumaron en, ko e hi, así Android 13+ también lo ofrece en la configuración del sistema.
- Riesgo conocido: el reproductor puede mostrar el idioma viejo hasta que se reabra. Nada se probó en un aparato.
- Segunda tanda, más adelante: vietnamita, polaco, ucraniano, chino tradicional y árabe.

## 2026-12-10 · Las 4 apps · portadas de GitHub al día (Claude, FlareBelt 5)
Ber pidió el cartel de apoyo con logos en los 4 README, que se describan las funciones nuevas («en Just veo muchas») y capturas reales («Q'App y G2B tienen UI viejas», «G2B no tiene capturas y debería», «FlareBelt está tan lindo que es una desgracia no tener capturas reales»). Vio las vistas previas y dijo «publicalo».
- **Las 4:** sección «Ayuda a que <App> siga creciendo» con botones SVG propios de PayPal y Cafecito con logo (`docs/apoyo/`).
- **GestuBernS:** «📸 Así se ve» con 5 capturas (`docs/capturas/`: gestos, editor, launchpad con la franja de Q'app, estado, ajustes). En el texto, vidrio ahumado y pantalla dividida.
- **Q'App:** capturas nuevas del pastel claro y oscuro (grupos, ventana flotante, filtros y búsqueda, candado), tira de íconos con copito (`docs/iconos.png`) y marca actual (`docs/marca.png`). Se borraron las imágenes viejas de widgets y los logos celestes. En el texto, las secciones en fila y el actualizador.
- **JustAnotherPlayer**, solo texto: idioma detectado, altura y tamaño de subtítulos, barra para el control, ⋮ en vertical, Salvavidas, eco con tiempo y rebote, y en Instalación el link fijo.
- **FlareBelt:** portada nueva con todo lo que hace. Por ahora usa las maquetas; **faltan capturas reales de la tele y el celu, que las saca Ber** (adb screencap).
- Las capturas de G2B y Q'App salieron del arnés de Robolectric con datos de mentira (solo local; el `build.gradle.kts` quedó como estaba). El CI ignora los README, así que no salió ninguna beta.
- Quedó una rama `claude/portadas` en cada repo: el proxy no deja borrar ramas. Se puede borrar desde GitHub.

## 2026-12-10 · GestuBernS, Q'App y JAP · cartel de apoyo nuevo (Claude, FlareBelt 5)
Ber pidió el mismo cartel de colaboración de FlareBelt beta 117 en las otras 3 apps. Le mostré el texto y dijo «hacelo para los 3». Solo las apps: los README quedan pendientes.
- **Texto:** «Ayuda a que <App> siga creciendo» y «<App> es gratuito y libre de publicidad. Tu apoyo nos ayuda a mantener el proyecto, incorporar mejoras y desarrollar nuevas funcionalidades.» Botones **PayPal primero** y Cafecito, con los logos dibujados de FlareBelt, y abajo «PayPal: desde cualquier país, con tarjeta o cuenta PayPal · Cafecito: desde Argentina, con Mercado Pago».
- **GestuBernS beta 20** (5801f44) y **Q'App beta 28** (1c89bd8): pieza común `ui/Apoyo.kt` (`Apoyo.title/text/where`, `ApoyoButtons`, `ApoyoLogo`), la misma en las dos.
- **JustAnotherPlayer beta 22** (209914e): textos nuevos en español e inglés, logos como vectores (`logo_paypal.xml`, `logo_cafecito.xml`) en las preferencias y junto al nombre debajo de cada QR, con PayPal primero también en los QR y «O escanea con el celular:».
- Q'App no compilaba por una caché vieja de Kotlin (`app/build/kotlin`). La borré y compiló.
- Las tres compilan. Nada se probó en un aparato.

## 2026-12-09 · Las 4 apps · ☕ Invitame un cafecito (Claude, FlareBelt 5)
Ber dio la tarea entera con «hacelo»: tarjeta en Ajustes, abajo de Acerca de, con «<App> es gratis y sin publicidad. Si te sirve, podés invitarme un café.» y dos opciones: **Cafecito** (https://cafecito.app/bersoage, Argentina, con Mercado Pago) y **PayPal** (https://paypal.me/bersoage, resto del mundo, con tarjeta). Sin recordatorios ni avisos (REGLAS, regla 6), sin Belo ni cripto.
- **QR propio, sin bibliotecas:** modo byte, corrección M, versiones 1 a 10. En FlareBelt `util/Qr.kt`, con 4 tests JVM en `tools/jvmtest` que lo leen con zxing (pasan). En JAP lo porté a Java (`Qr.java`). También verifiqué los QR dibujados con zxing-cpp.
- **FlareBelt beta 106** (6d09f37): `ui/Cafecito.kt`. En el teléfono hay botones; en la TV, un QR por link. Si no hay navegador, solo los QR. Botones con foco y anillo, y la tarjeta enfocable si no hay botones. `<queries>` para ver si hay navegador.
- **GestuBernS beta 19** (e6d924c): sección en Ajustes con dos botones.
- **Q'App beta 27** (ed32f86): sección en Ajustes con dos botones. La captura con Robolectric se colgó, así que se publicó solo con la compilación.
- **JustAnotherPlayer beta 21** (6c80545): categoría en Ajustes. Los links aparecen si hay navegador y los QR aparecen en TV o si no hay navegador (`CafeQrPreference`). En inglés y en español.
- Nada se probó en un aparato.

## 2026-12-09 · FlareBelt · charla de FlareBelt (Claude, 4)
Ber pidió rehacer la pantalla del teléfono: no le gustaba el corte de caja donde aparecen los nombres de las secciones. Vio maquetas y eligió la C: el logo como Inicio, botones arriba, la lupa y una barra de cuatro. Las primeras maquetas tenían cortes de caja y las rechazó porque le había prometido degradados. Después pidió los botones al 75 % y el fondo más oscuro: primero 50 %, después 25 % más. «Hacelo».
- **Beta 100** (3e34a92), solo teléfono:
  - **Encabezado fijo:** logo FLAREBELT (lleva a Inicio), lupa a la derecha (Buscar) y botones Pelis · Series · Empezadas · Próximamente al 75 % (letra 9,5 sp). Se funde con un degradado azul noche, sin franja.
  - **Barra de abajo:** Inicio · Sagas · Index · Ajustes. Se va «Más».
  - **Fondo:** nebulosa con un velo `#020612` al 75 % (`spaceBackground(veil)`). La TV no cambia.
- Compila. Nada se probó en un aparato.
- Ber probó la 100 y le gustó, pero los botones al 75 % quedaron muy chicos en el celu. La maqueta engañaba: sus px no equivalen a los dp reales. Pidió volverlos al tamaño de la primera maqueta. **Ojo con las maquetas:** medir tamaños contra una captura real antes de achicar.
- **Me mandé sin su «hacelo»:** subí el cambio a main (4e42cc1, letra 12,5 sp) y Ber me frenó. **Cancelé el CI, así que la beta 101 NO se publicó**; la última sigue siendo la 100. El cambio quedó en main sin publicar: sale con el próximo push, o se revierte si Ber lo pide.
- Ber pasó una imagen del banner (diafragma + FLAREBELT + «MOVIES · SERIES · EPISODES») para el encabezado del teléfono. Vio la maqueta, dijo «sip» (le pregunté si era «hacelo») y después «hacelo».
- **Beta 101** (1f893a2): encabezado del teléfono estilo banner (diafragma con destello, FLAREBELT 22 sp y la bajada en Exo) y los botones a su tamaño original (12,5 sp).
- Ber pasó un ícono nuevo (diafragma metálico azulado dentro de un cuadro con borde, 234×213). Vio pruebas con y sin borde y entendió por qué va sin borde: la forma la pone cada celu. Lo pidió con el diafragma ocupando casi todo el círculo, con el destello largo, y en todos los usos del logo. «Hacelo».
- **Beta 102** (1868349): diafragma nuevo con el destello largo, que dibujé yo (#00B3FF con centro blanco), en el ícono, el menú de TV, el encabezado del teléfono, Acerca de, los widgets (`diafragma.png`) y el banner de TV. Original en `design/marca/icono-app-ber-2026-12-09.png`. Es una imagen chica: si Ber pasa una en alta, regenerar con el mismo método (recorte del disco y destello sumado). El generador quedó en `design/marca/generador/` del repo de FlareBelt.
- Ber mostró que «Actualizar» quedaba casi pegado a los botones y que, al bajar, el contenido se empastaba detrás del encabezado. Vio sobre su captura la propuesta de 20 dp de aire y, con scroll, el encabezado opaco. «Hacelo y guardá todo en el repo».
- **Beta 103** (99dc38d): encabezado del teléfono opaco (`#020612`) hasta los botones, con fundido en los últimos 22 dp, y 20 dp de aire bajo los botones. Al repo: maquetas (`design/mockups/telefono-*.png`, `icono-*.png`), la maqueta HTML del diseño C (`design/fuente/telefono/`) y el generador del diafragma.
- Ber pasó una animación de inicio nueva (2,7 s). Pidió arreglar otra vez la caja negra y que el fundido no fuera a negro sino a la app. Vio el antes y después y una vista previa. «Hacelo».
- **Beta 104** (b728c43): video nuevo con la caja negra **borrada cuadro a cuadro**, no cortada: se ve la animación entera. Cortado en 1,78 s, antes de que se vaya a negro, y la capa se desvanece hacia la app. Original y script en `design/intro/` del repo de FlareBelt.
- Ber pidió que en el teléfono el video no pareciera pegado sobre un fondo oscuro. Vio la maqueta. «Hacelo».
- **Beta 105** (43857d4): teléfono parado: fondo azul noche `#000814` que llega a negro en degradado y aparece de a poco (0,9 s), con los bordes del video fundidos (18 %). En la tele no cambia.
- Ber vio que Pelis había perdido el banner. Con su permiso entré por adb a la tele: las fuentes de la PC estaban marcadas desconectadas desde un escaneo fallido a las 5:08 (PC dormida) y la app no las volvía a probar al abrir; el destacado de Pelis solo usa pelis disponibles, así que quedaba vacío. Al escanear a mano se conectó. «Hacelo».
- **Beta 107** (bd7ad80): al abrir la app se prueban las fuentes desconectadas (sin escanear) y se marcan conectadas si responden; si no hay ninguna peli disponible, el destacado de Pelis usa igual las que tienen fondo.
- Ber preguntó si Simkl tiene favoritos o estrellas personales: tiene puntajes del 1 al 10 (`/sync/ratings`), favoritos no. Pidió una sección «Rankings personales» con todo de 1 a 10 y filtrado múltiple (solo lo del disco), un filtro «Mis favoritos» en Pelis y Series, y en Ajustes darle valor a favoritos (de 6 a 10). «Hacelo».
- **Beta 108** (48988b4): puntajes traídos de Simkl cuando cambia `rated_at` o cada 6 h, guardados en el aparato. Sección Rankings personales (menú de TV y botón en el teléfono) agrupada de 10 a 1, con Todo/Pelis/Series y estrellas que se prenden de a varias. Filtro «Mis favoritos». Ajustes › Mis favoritos: desde 6 (por defecto) a 10. Por ahora no se puntúa desde FlareBelt.
- **Beta 109** (44de056): el explorador de carpetas (memoria, USB y PCs) ya no cierra la app al entrar a una carpeta (NPE por `dirs!!` dentro del LazyColumn). En el teléfono dice «Memoria del teléfono». Tarjeta «¿Es…?»: «Ver detalles» y el nombre completo del archivo con su formato. Anotado para la 110: que corregir un capítulo a mano arregle todos los de esa serie, y comparar contra los títulos alternativos de TMDb (latino: «La Teoría del Big Bang» vs «Big Bang»). Después: incorporación automática de videos (índice de Android) y explorador propio del dispositivo para memoria y USB.
- **Beta 110** (323316a): si TMDb no da un resultado parecido, se comparan los 3 primeros con sus títulos alternativos y traducciones («La Teoria del Big Bang»). Reglas de reconocimiento v110: se vuelve a buscar lo que estaba en Otros videos. Corregir un capítulo a mano asocia el nombre de serie del archivo a la serie elegida: pasan en el momento los demás capítulos con ese nombre y los que lleguen después; «Volver a lo automático» lo olvida. Test JVM AltTitlesTest.
- **Beta 111** (9b04c27): Inicio sin videos con bienvenida y 3 pasos (memoria y USB, PC en red, Simkl opcional), cada botón abre la acción ahí mismo. Aviso arriba de Inicio al enchufar un USB, disco o SD sin carpetas indexadas: Buscar mis videos (indexa el volumen entero), Elegir carpeta, Ahora no, No preguntar por este. Maqueta en design/mockups/inicio-vacio. Falta: notificación con la app cerrada, incorporación automática por el índice de Android y explorador propio del dispositivo. Ber instaló ECC (affaan-m/ECC) por su cuenta; trae un hook que pide hechos antes del primer Bash.
- **Beta 112** (510b4f6): bienvenida y aviso de USB como la maqueta (Ber marcó que faltaban íconos y colores): íconos USB, PC, nube y SD, tarjetas con borde en degradado y halo, número del paso con brillo y pastilla «opcional». Pendiente (Ber eligió orden): A) estrellas para puntuar en la ficha + géneros en Rankings + botones de «Quitar o borrar» que se apilan en el teléfono; B) Index con «Buscar mis videos» y explorador de Android.
- **Beta 113** (6e7d898): en el teléfono se ven los textos de los pasos de la bienvenida y el código de Simkl aparece grande en el mismo paso.
- **Beta 114** (993292b): «¿De dónde?» como la opción B que eligió Ber (design/mockups/de-donde): un renglón por lugar con ícono (teléfono o tele, USB, SD), tamaño, espacio libre y barrita de uso. Los botones de «Quitar o borrar» bajan de renglón en el teléfono.
- **Beta 115** (f5e6c4c): «Tu puntaje» con 10 estrellas en la ficha de pelis y series; se guarda primero en el aparato y sube a Simkl (POST /sync/ratings y /sync/ratings/remove, verificado en api.simkl.org), con cola sin conexión. Rankings personales con fila de géneros que filtra. Test JVM RatingBodiesTest.
- **Beta 116** (82dfda4): el chip «Mis favoritos» de los filtros cicla: favoritos, sin puntaje, todo.
- **Beta 117** (564887d): tarjeta de apoyo «Ayuda a que FlareBelt siga creciendo» con texto de Ber en español neutro, PayPal primero y logos de PayPal y Cafecito; Simkl dice «Desde un navegador, entrá a simkl.com/pin». Ber pidió registrar el mismo texto para las 4 apps y sus GitHub (en pendientes.md).
- **Beta 118** (4e66429): indexar la raíz del teléfono o de un USB («· todo») fallaba entero al chocar con Android/data (ilegible desde Android 11) y la fuente quedaba «Desconectada · 0 videos». Ahora se saltean Android/data y Android/obb al recorrer y en el explorador; Android/media se lee. La raíz ilegible sigue contando como «no responde».
- **README de FlareBelt con capturas reales** (2dc059a, 2026-12-10): capturas por adb en la TCL con FlareBelt beta 118 y JustAnotherPlayer beta 22 (se actualizaron las dos en la tele). Portada nueva en `design/portada` y galería en `design/capturas`, sobre el borrador de README que había subido otra sesión. La captura de Index no se publicó (muestra IP y usuario de la PC). Notas: la TCL antepone texto al PNG de `screencap` (hay que recortar hasta la firma PNG) y el video 4K DV sale verde (capa protegida): para el reproductor usar un video SDR.
- **Beta 119** (4dd659c): en la tele, el fondo del destacado (Inicio, Pelis, Series) va entero 16:9 a todo el ancho y baja por detrás de la primera fila (que se dibuja encima, sin moverse); al pie se funde en la galaxia violeta. Antes se recortaba a 330 dp y cortaba las cabezas. Maqueta: design/mockups/fondo-hero. Teléfono sin cambios.
- **Beta 120** (46a4b8e): Sagas, Empezadas, Próximamente y Rankings, en la tele, con fondo grande al azar de lo que hay en cada pantalla, sin datos ni botones, con el título encima; rota con fundido y no toma el foco. README: sección destacada de subtítulos traducidos y pastilla en la portada.
- **Beta 121** (742431d): el fondo grande de las 7 pantallas se dibuja detrás de la lista (HeroBackdrop), enganchado al destacado o al título y siguiendo el scroll con las medidas de los ítems que pasaron; antes se cortaba de golpe cuando la lista descartaba ese ítem. Filas de Próximamente translúcidas con borde de vidrio.
- **Beta 122** (c9f0476): Buscar también con fondo grande al azar (cualquier peli o serie de la biblioteca); el foco sigue entrando al cuadro de búsqueda.
- **Beta 123** (99707a6): pantalla de cada género con la fila de orden y filtros de Pelis/Series (compartida: shownWithFilters, FilterCount) y fondo grande al azar en la tele. Foco: primera carátula, o el primer botón del orden si el filtro deja vacío. Maqueta: design/mockups/genero-filtros.

## 2026-12-09 · FlareBelt · charla de FlareBelt (Claude, 3)
Ber pidió la animación de inicio (su video), el fondo de nebulosa y que volviera la línea curva sutil del menú ("como un flare"). El ícono con texto de la beta 96 no le gustó: lo quiere solo con el diafragma. Me retó por arrancar sin su «hacelo»: el ícono quedó en una rama de espera hasta que lo dio. «Hacelo».
- **Beta 99** (d770b79):
  - **Animación de inicio:** `res/raw/intro_flarebelt.mp4`, con sonido, solo al abrir la app desde cero. Usa MediaPlayer sobre TextureView para poder fundirla. Cualquier botón (`dispatchKeyEvent`) o toque la saltea, y en Ajustes se apaga o se silencia. El video original tenía una caja negra detrás de FLAREBELT desde 1,3 s, así que lo corté en 1,28 s.
  - **Fondo:** la nebulosa de Ber (`fondo_nebulosa.webp`) en lugar de las estrellas dibujadas.
  - **Menú:** vuelve la línea curva de la beta 74, más sutil (degradé que se apaga en las puntas y brillo tenue). Se desliza con el menú, que ahora mide 84 dp cerrado y 240 abierto.
  - **Ícono y Acerca de:** solo el diafragma con el destello entero.
- Compila y el CI salió bien. Nada se probó en un aparato.
- Ber también mostró que el cartel de actualización muestra el commit entero (Co-Authored-By, Claude-Session, firma) y solo la última beta. Propuse notas limpias y acumuladas; falta su «hacelo». Lo de «Unable to resolve host github.com» era de su conexión.

## 2026-12-09 · FlareBelt · charla de FlareBelt (Claude, 2)
Ber pidió el modo TV acostado, fondos más grandes y un menú de solo íconos. Vio maquetas y eligió el estilo A (menú sin borde que se funde) y las insignias de la maqueta (estilo y contenido). Pasó su guía de marca (logo, Montserrat/Exo en cursiva, #00B3FF, ícono) y pidió que el destello no se corte en el círculo. «Hacelo».
- **Beta 95** (490360b): con Modo de pantalla › TV en un celu, la app queda siempre acostada (`SENSOR_LANDSCAPE`). Automático y Teléfono quedan libres. Quedó por confirmar si Ber quería acostada *toda* la app.
- **Beta 96** (4c3b836), marca:
  - Montserrat cursiva (700/800) para títulos y logotipo, Exo para el resto (OFL, convertidas desde Fontsource).
  - Azul #00B3FF y azul oscuro #0B1A2B.
  - Logo del menú: el diafragma con el destello entero (`diafragma_flare`, sacado de `logo-diafragma.jpg`) en lugar del triángulo de play.
  - Ícono adaptativo con FLAREBELT abajo, dentro de la zona segura, y banner de TV con «MOVIES · SERIES · EPISODES».
  - Guía, ícono de referencia y licencias en `design/marca/`. UI.md y CLAUDE.md actualizados.
- **Beta 97** (899b277):
  - Fichas: el fondo ocupa todo el contenido, oscurecido a la izquierda, y se funde recién abajo. En Inicio, el destacado ocupa todo el ancho.
  - Renglón de datos: año · duración · ★ · géneros.
  - Insignias de borde fino: resolución, HDR10 y DV por separado, audio y «Subs: Español» (los del archivo o, si no hay, los de afuera).
- **Beta 98** (ae5f345), menú de TV:
  - Cerrado es una columna de íconos de 76 dp.
  - Con el foco se despliega por encima del contenido, sin moverlo. Sin el borde curvo de luz: negro que se funde.
  - El contenido no se reacomoda al abrir el menú.
- Todas compilan y el CI salió bien. No hay emulador, así que nada se probó en tele ni en celu: falta revisar el foco y el aspecto.

## 2026-12-09 · FlareBelt · charla de FlareBelt (Claude)
Ber pidió poder probar la UI de tele desde el celu y un botón para importar un backup desde otra carpeta. Dio su OK para hacerlo sin esperar.
- **Beta 94** (8b8a825): Ajustes › **Modo de pantalla**: Automático (como antes), TV o Teléfono. Se guarda en `ajustes/modo_pantalla` (`UiModePref` en `ui/Size.kt`), `MainActivity` lo usa en lugar de `isTv()` y la pantalla se reinicia al cambiarlo.
- Ajustes › Backup › **Importar desde otra carpeta**: arriba, el selector de Android (solo si el aparato tiene uno). Abajo, un explorador propio por memoria de la tele, USB y carpetas de la PC, que muestra subcarpetas y .zip. Al elegir un archivo pasa por la misma confirmación de Restaurar (`RestoreDialog(picked = …)`).
- Compila y el CI salió bien. Falta probarlo en tele y en celu, y revisar el foco con el control.

## 2026-12-09 · FlareBelt · Codex
- Se abrió la [rama de prueba del rediseño de Android TV](https://github.com/bersoage/FlareBelt/tree/prueba/ui-cinematografica-tv), con Inicio y ficha de película. Queda pendiente la prueba con control remoto en TV. La rama no comparte el flujo automático de publicación de main.

## 2026-12-08 · JustAnotherPlayer · charla de JustAnotherPlayer (5)
Ber: en red, a veces adelanta medio video y queda colgado; hay que salir y volver a entrar (pasaba también con el Just original y NOVA). "Hacelo" al salvavidas en Just; lo de FlareBelt después.
- **Beta 20** (73f9d0b): salvavidas. Si está en «reproducir», sin pausa del sistema, y ni la posición ni lo cargado se mueven en 15 s, avisa «Se trabó: reconectando…» y rearma el reproductor en la misma posición. Máximo 3 intentos cada 2 minutos.
- Probado en emulador con un servidor que se cuelga después de mandar las cabeceras: Media3 ya reintenta solo (corte de lectura de 8 s) y siguió en 3:00, así que el salvavidas no hizo falta ahí. El cuelgue de Ber debe ser otro (decodificador trabado o conexión que gotea), que es lo que cubre el salvavidas. No se forzó un caso donde salte.
- Sospecha del lado de FlareBelt: el `StreamServer` abre una conexión SMB nueva (login incluido) por cada pedido HTTP; al adelantar, eso tarda. Propuesta aprobada para después: reusar la conexión por fuente.

## 2026-12-08 · JustAnotherPlayer · charla de JustAnotherPlayer (4)
Ber preguntó si faltaba posición de subtítulos (sí: estaba fija en el código) y pidió texto de ejemplo para ajustarla. "Hacelo".
- **Beta 19** (ba36031): en el menú de subtítulos, «− Altura +» (pasos de 4% desde abajo, 0..12, el 1 es donde estaba) y «− Tamaño +» (50..250%, multiplica el tamaño de los subtítulos del sistema). Se guardan para todos los videos (`subtitlePosition`, `subtitleSize`). Con el foco ahí se ve «Así se ven los subtítulos. / Segunda línea de ejemplo.» si no hay un subtítulo real. El video se pausa con el menú abierto y sigue al cerrarlo. El foco vuelve al botón de subtítulos (con `postDelayed`, porque la barra lo agarraba primero).
- Probado en emulador con flechas: altura y tamaño en vivo, ejemplo con «Ninguno», el ejemplo se va al cerrar, foco vuelve al botón. Subtítulos ASS con posición propia no se mueven (a propósito).
- Ber también preguntó por 5.1/7.1 → estéreo: Just ya lo hace siempre (`AudioAdjustProcessor`, voces adelante con el control «Voces», el .1 se descarta). Y se investigó qué puede hacer Claude con su Google TV (ADB, MCP, sacar publicidad, otro launcher): quedó en propuesta, falta saber qué tele tiene.

## 2026-12-07 · JustAnotherPlayer · charla de JustAnotherPlayer (3)
Ber: "anda todo de 10" con la 17. Pidió (sí/sí): idioma de pistas sin etiqueta y README con lo lindo de usar Just con FlareBelt. PGS/VobSub: no.
- **Beta 18** (e12981d): ML Kit Language ID (`language-id:17.0.6`, modelo adentro del APK, sin libs x86) adivina el idioma de pistas de texto sin idioma con sus primeras 6 líneas / 120 letras (en el parser, durante la extracción). La pista se llama «Inglés (SRT) (detectado)» y se traduce como las demás. Al detectar se vuelve a elegir la pista automática, salvo que se hayan tocado los subtítulos a mano (`SubtitleMenu.userChose`).
- README: sección «🤝 Mejor con FlareBelt» y la traducción en «Subtítulos».
- Probado en emulador con mkv de subtítulo SRT «und»: detectó inglés, eligió la pista sola y el menú dice «Inglés (SRT) (detectado) → Español (traducido)». La traducción en sí no se vio (el emulador no bajó el paquete). Vertical en emulador: se vio el ⋮.
- Ojo: los subtítulos externos cargados aparte (archivo .srt al lado) no pasan por el detector.

## 2026-12-07 · JustAnotherPlayer · charla de JustAnotherPlayer (2)
Ber: al volver de Ajustes el video quedaba en negro (video en red desde FlareBelt), y en el teléfono vertical la barra quedaba aplastada. "Hacelo".
- **Beta 17** (49a11a0): la ruedita pausa y conserva el reproductor (antes se liberaba en onStop y se rearmaba en onStart); al volver sigue si estaba reproduciendo. No se reprodujo el negro en emulador; sospecha: «Igualar frecuencia de cuadros» esperando el cambio de pantalla (preguntado a Ber).
- Teléfono vertical: quedan Subtítulos y Pista de audio, el resto va a un ⋮ (PopupMenu). En TV y horizontal, todo igual.
- No probado: vista vertical en emulador (la app fuerza horizontal con video apaisado).
- Ber probó la 17: "anda todo de 10 por ahora".

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
- Beta 63: buscador con forma de buscador (lupa, micrófono) y botonera Todo/0-9/A-Z con Ñ; la letra ignora artículos (El, La, The…).
- Beta 64 (Ber: "mkv con HDR10+ sale como SDR"): el HDR se lee también del video HEVC (SPS) cuando el MKV no trae datos de color, y se detecta HDR10+ por su marca en el video; DV + HDR10+ se muestran juntos. Reanaliza todo una vez.
- Beta 65 (Ber: "si cierro el teclado no puedo hacer nada"): en la ventanita de texto, con el teclado cerrado, abajo va a Aceptar, OK reabre el teclado y Atrás la cierra.
- Beta 66 (Ber: "filtros 4K, HDR, HDR10, HDR10+, 1080p, 720p, mp4 y mkv"): botones Calidad, HDR y Formato en Pelis y Series (reemplazan Solo 4K y Dolby Vision); el buscador ya no une palabras con menos de 4 letras.
- Beta 67 (Ber: "borrar algo debe reindexar esa carpeta"; "el botón de Just y el de Flare en rojo si hay actualización"): borrar desde la ficha reescanea esa carpeta; botones de actualización en rojo. Se le explicó OpenSubtitles: 5/día sin cuenta (por IP), 20 con cuenta gratis, 1000 VIP; una clave por app y cada usuario con su cuenta.
- Beta 69 (Ber: "hacelo", subtítulos como NOVA; la beta 68 salió repetida de la 67 porque GitHub demoró el push y además se lanzó a mano): OpenSubtitles en la ficha (por TMDb y moviehash; ★ = archivo exacto; uno solo se baja directo), guardado al lado del video «Peli.es.srt» o, si la carpeta es de solo lectura, en Documentos/FlareBelt/Subtitulos con registro por huella; Flare le pasa a Just los externos por el extra «subs». Cuenta propia en Ajustes (5/día sin cuenta, 20 con cuenta). Clave en el secreto OPENSUBTITLES_API_KEY. Ojo: los push a main tardan varios minutos en arrancar CI; no lanzar a mano o sale una beta repetida.
- Beta 70 (Ber probó con la carpeta del video en solo lectura: «open failed: EPERM» en Documentos): Android 11+ no deja crear .srt en Documentos con File; ahora prueba MediaStore y, si no, la carpeta propia de Flare (getExternalFilesDir); cartel en castellano. Ber: sin cuenta bajó perfecto, Just toma los externos. Ber: «anduvo todo» (lectura desde Documentos OK).
- Beta 71 (2026-12-08): sale el cartel «Lo que viene» de Inicio (los 10 puntos del orden de trabajo ya estaban hechos). Ber probó todas las betas viejas: todo anda. Ber descartó publicar en el inicio de Google TV (Watch Next).
- Beta 72 (2026-12-08): «Eliminar archivo» abre con el foco en Cancelar (arrancaba en «Borrar de…»; se vio al sacar 51 capturas de la tele por adb, que ahora está en 192.168.1.50:5555).
- Betas 73 y 74 (2026-12-08, estilo épico; el commit «Beta 75» salió publicado como beta 74 porque GitHub canceló la corrida pendiente de la 74, Ber aprobó el mockup design/mockups/pelis-nuevo y dijo «hacelo en toda la app»): 73 foco neón (borde celeste + halo azul, agranda 1.07) y renglones de escritura con forma de campo (caja, texto de ejemplo y lápiz); 74 (commits 74 y 75) menú lateral negro con borde curvo de luz, pastilla azul brillante, logo con play y Biblioteca al pie, fondo espacial (nebulosas y estrellas), fundido a negro abajo de lo que se desplaza y tarjetas de vidrio con borde en degradado. Regla de Ber: bordes siempre en degradado, nunca línea seca. Pendiente para después: destacado rotativo y géneros en Pelis.
- Betas 75 y 76 (2026-12-08, Ber: «no se parece en nada, falta el banner, los géneros, la épica»): 75 destacado rotativo arriba de Pelis (fondo de TMDb fundido, título con brillo, año, duración, puntaje, insignias 4K/HDR, sinopsis; rota cada 8 s y se frena con el foco adentro; Reproducir/Retomar y Más info fuera del fundido) y Recientes (10 + «Ver todas» = agregadas en el último año); 76 Géneros: se piden a TMDb de a una en segundo plano y quedan guardados, fila con tarjetas de fondo borroso, ícono con brillo y nombre, cada una abre sus pelis. Falta: chip «Género» en los filtros y lo mismo en Series.
- Betas 77 a 82 (2026-12-08, Ber probó la 76 y describió todo con fotos de la tele antes del «hacelo»): 77 fondo y menú casi negros (en la tele el azul se veía fuerte y en franjas) y fundidos con máscara en vez de rectángulos (cortes de caja en banner y filas); 78 fondo de la ficha con máscara, capítulos y temporadas de vidrio, Géneros más oscuros con imagen distinta cada uno; 79 foco estilo Dune (la luz es el borde mismo del botón: se sacó el margen invisible de Material que dejaba un segundo óvalo; en carátulas, hueco oscuro y línea fina casi blanca con halo); 80 filtros chicos de esquina redondeada con íconos (mockup aprobado) y botón «Género»; 81 el destacado rota aunque el foco esté en Reproducir (se frena con teclas o sobre «+»), info año · género · duración, insignias redondeadas, audio con ícono, también en la ficha de la peli; sinopsis en otro idioma no se muestra; «+» redondo elige versión; 82 destacado en Inicio (reemplaza la bienvenida), Series, Sagas y Empezadas, y Géneros en Series.
- Betas 83 y 84 (2026-12-08, pedidos de Ber con fotos): 83 los botones azules rellenos con foco se vuelven blancos con letras azules (sobre el azul el foco no se notaba), en fichas, filtros, letras, Ajustes, destacado y menú; 84 Recientes con pósters a la mitad del tamaño (proporcional).
- Betas 85 y 86 (2026-12-08, Ber: «celo» a los 5 pedidos y al mockup de widgets): 85 el menú lateral vuelve a la pastilla azul brillante aunque tenga el foco (solo el menú; los demás botones azules siguen poniéndose blancos), Ajustes › cada cuánto cambia el destacado (5 s por defecto; 8, 15, 30 o nunca), más al azar, y por sección: Inicio y Empezadas lo que estás viendo, Pelis las mejor puntuadas y Series las más nuevas según el filtro; 86 cuatro widgets del teléfono: Ver a continuación (próximo capítulo ya emitido sin ver de cada serie que estás viendo en Simkl, con cuadrito para marcarlo), Próximos episodios (de Próximamente, con días), Pelis sin ver (del disco, con cuadrito) y Pelis por venir (Plan to watch de Simkl sin estrenar, fecha de TMDb, con días). Tocar el título abre la ficha (o la página de Simkl si no está en el disco); el cuadrito marca acá primero y después sube a Simkl. Sin sesión invitan a conectar. A Simkl se le piden las listas solo cuando /sync/activities cambió o cada 12 h.
- Beta 87 (2026-12-08, Ber: «tiene que ser la fecha del download», «hacelo»): la fecha de «agregada» (Recientes, orden por agregadas) ya no es la del escaneo sino la del archivo: en el teléfono/USB la de modificación; en la PC la más vieja entre creación y modificación (copiar de C a D cambia la de creación pero no la de modificación). Fechas antes del 2000 o en el futuro no cuentan. Lo ya indexado se corrige solo en el próximo escaneo. Test JVM nuevo (90 en total, todos bien).
- Beta 88 (2026-12-08, Ber: en la lista de widgets solo se veía el ícono; pidió una imagen esquemática, aprobó el mockup y dijo «hacelo»): vista previa de cada widget con datos de ejemplo (previewLayout, Android 12+; en Android 11 sigue el diafragma) e ícono del encabezado de 18 a 22 dp.
- Beta 89 (2026-12-08, Ber probó los widgets en el teléfono: Ver a continuación bien; Próximos episodios ponía primero las series sin capítulo anunciado «T00 E00 ? sin fecha»): el widget usa el mismo orden que la pantalla Próximamente (soonList) y las series sin capítulo dicen «Sin capítulo anunciado», sin cuenta. Ber también confirmó que Recientes quedó bien tras reindexar con la 88 (fecha de descarga).
- Beta 90 (2026-12-08, Ber vio el mockup design/mockups/poster-vista.png y dijo «hacelo»): la tilde azul de vista parecía selección; ahora es la palabra «Vista» chiquita, blanca sobre azul, pegada arriba a la izquierda (pelis, series vistas enteras, sagas y temporadas); la info técnica va arriba a la derecha. Recientes nunca lleva nada encima (solo póster, título y año). Widget Pelis sin ver ordenado con la fecha de descarga, como Recientes (tomaba la del primer escaneo).
- Beta 91 (2026-12-08, Ber: «¿para qué pusiste filtro género si ya teníamos la fila de géneros?», «sacalo»): el botón «Género» de los filtros de Pelis y Series lo había agregado Claude por su cuenta en la beta 80; se sacó, y lo que quedaba elegido deja de filtrar. Queda solo la fila de Géneros.
- Beta 92 (2026-12-08, Ber con foto: «la letra azul debe ser mucho más chica para que se vea toda la dirección», «hacelo»): en Eliminar archivo cada opción es un botón de vidrio con «Borrar de <fuente>» y abajo la ruta completa en 11 sp; la ventana pierde el tinte azul de Material (tonalElevation 0). Visto en la foto: ese archivo estaba «en 2 lugares» porque las fuentes «Torrents» y «01 - Torrents 4K» se pisan (una adentro de la otra); se le ofreció a Ber verlo después.
- Beta 93 (2026-12-08, Ber: «no puedo llegar al botón Buscar subtítulos, pasa de largo»; pidió probarlo por adb y dio permiso para esa sesión): reproducido en la tele (de la fila de idiomas bajaba a «Nombre» de Archivo, y subiendo igual). Causa: las filas de información enfocables ocupan todo el ancho; Android pesa la distancia al centro y la fila siguiente, centrada, le ganaba al botón chico de la izquierda. Arreglo: la fila se ilumina entera pero lo enfocable es su nombre (a la izquierda), en InfoLine, tablas de audio y grilla de subtítulos. La tele se dejó en la entrada de la PC y adb desconectado.
- Beta 62: Ber probó la 61 (backup, reparto y teléfono bien). Buscar se colgaba con «Aceptar» de la ventanita: se cierra el teclado antes de cerrarla, en todas las ventanitas de escribir.
- Beta 61 (Ber: "todos los pendientes en una beta"): buscador de la biblioteca, backup .zip con todo (con contraseñas y sesión de Simkl, a pedido de Ber) en Documentos/FlareBelt y en «FlareBelt backup» de la PC con copia diaria, restaurar con reinicio y oferta al resetear la tele; ficha con reparto, elegir póster/fondo y subtítulos preferidos; teléfono con barra Inicio/Pelis/Series/Buscar/Más. Subtítulos online quedan: necesitan una cuenta y clave de OpenSubtitles.

## 2026-12-07 · JustAnotherPlayer · charla de JustAnotherPlayer
Ber probó la beta 15: "anda perfecto". Pidió el interruptor de traducción en el menú de subtítulos, velocidad y pista de audio como íconos en la barra, y Ajustes con un solo click. "Hacelo".
- **Beta 16** (b0e431f): barra con Abrir, Subtítulos, Pista de audio, Velocidad, Aspecto, Sonido, PiP, Ajustes. Pista y velocidad son los botones `exo_audio_track` / `exo_playback_speed` de Media3 (abren sus listas). La ruedita abre los Ajustes de Just con un click.
- `SubtitleMenu`: panel propio a la derecha con Ninguno, pistas, «Traducir al …» y «Mostrar también el original»; los cambios se ven al momento (`SubtitleTranslator.refresh`). Volver de Ajustes también aplica en el video que corre (en la 15 no).
- Probado en emulador: barra y menú se ven bien, cambiar de pista anda. No probado: foco con control remoto (el emulador estaba en modo táctil) y la ruedita.

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
- Beta 60: «Quitar la serie de la biblioteca» (opción A: solo local, sin Simkl, lo nuevo entra solo), Excluidos agrupado por serie, y el consejo de Just dice que traduce los subtítulos incorporados (Ajustes y README).

## 2026-12-07 · JustAnotherPlayer · charla de JustAnotherPlayer
Ber pidió traducir los subtítulos incrustados como PotPlayer, versión "fiaca": todo automático, nada de bajar cosas a mano.
- **Beta 15** (c71cc24): `SubtitleTranslator` con ML Kit Translate (en el aparato, sin clave). Sin subtítulos en el idioma destino, elige sola la mejor pista (inglés primero, evita forzadas) y la muestra traducida; si el audio ya está en ese idioma, nada. Traduce por adelantado al leer el archivo (envoltura del `SubtitleParser.Factory`) y en pantalla (envoltura del `TextOutput`); si una línea no está en 0,7 s, muestra la original.
- Ajustes › Subtítulo: «Traducir subtítulos automáticamente» (prendido), «Traducir siempre al» (idioma del aparato de entrada), «Mostrar también el original» (apagado; chico y gris). Menú de pistas: «Inglés → Español (traducido)».
- Paquete de idioma: se baja solo al abrir Just (DownloadManager); Google no deja meterlo en el APK. Decisión de Ber: así, sin cartel.
- Arreglo: `setSelectedTracks` aplicaba solo la última pista recordada (audio), se perdía la de subtítulos.
- APK 47 MB (antes 54): bibliotecas comprimidas (`useLegacyPackaging`) y sin el traductor para x86.
- Probado en emulador: abre, elige la pista sola, arranca la descarga. La traducción en pantalla no se vio (el paquete no bajó en el emulador). Ber dijo que tiene videos para probar: pedírselos la próxima.
- Quedan afuera: pistas sin idioma anotado y subtítulos de imagen (PGS/VobSub).

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
- Beta 59: búsqueda automática de lo no reconocido (semanal y al cambiar las reglas, `RECOGNIZER` en Library: subirlo cuando cambie el reconocimiento), botón en Otros videos con fecha, «Escanear» por carpeta en Fuentes, y relectura de .srt externos (una vez por día por fuente). Con la beta 58, Ber bajó de 18 a 6 no reconocidos.

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
- Beta 58: análisis de todos los no reconocidos de Otros videos y arreglos: filtro de cámara roto (tomaba «Wake…2025», «War…2026», «Watchmen…» como videos de celular), título de TMDb al principio del nombre con el mismo año (Star Wars, F1), segunda búsqueda en es-ES y en-US, búsqueda sin año (Godfather Coda), apóstrofo, [grupo] adelante, AKA (Love and Monsters, Thunderbolts), carpetas Sample y aviso de extras. Test JVM con los nombres reales.

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: "Hacelo" (reescanear por carpeta).
- **Beta 57** (CI verde): `Library.scanFolder/scanDir`: `runPass` con la cola arrancando en la carpeta y un `ScanStore` filtrado a esa carpeta (faltantes solo de ahí) que no guarda estado (no pisa el escaneo pausado de la fuente). Usa el mismo lugar de trabajos que la fuente (si ya se escanea, avisa). Botón en el encabezado de Explorar con avance y resumen; la lista se pone al día al terminar. Test `FolderScanTest`.

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: Spider-Man sigue sin reconocerse; quiere mandar capturas de todo lo no reconocido y reescanear por carpeta.
- **Beta 56** (CI verde): `OtherRow` muestra el nombre exacto del archivo y el «por qué» de `WhyRepo`.
- Spider-Man: se le preguntó si usó «Volver a buscar» y qué dice el por qué. Hipótesis: TMDb no devuelve nada para «SpiderMan 3» (habría que buscar también separando palabras pegadas). Sin clave TMDb en local.properties no se puede probar acá.
- Propuesto «Volver a escanear esta carpeta» en Explorar. Esperando "hacelo".

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: "Hacelo" (filtro con/sin subtítulos en el idioma de Android).
- **Beta 55** (CI verde): `SubFilter` + `subsIn` en `scan/Sort.kt` (internos no forzados + externos; serie «con» si todos los capítulos, «sin» si falta alguno; desconocido solo en «todas»). `ExtSubsRepo` (prefs «subs_externos») se llena en segundo plano después del análisis (`scanExternalSubs`, una lectura por carpeta) y al abrir la ficha. Botón rotativo en Pelis y Series, guardado en `ViewPrefs`. Tests `SubFilterTest` (2).
- Limitación: un .srt agregado después de mirar la carpeta no se ve en el filtro hasta abrir la ficha de ese video.

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: «SpiderMan.3.2007.720p…YIFY» no se reconoció.
- **Beta 54** (CI verde): causa: «SpiderMan» vs «Spider-Man» contaban como palabras distintas (parecido 0,3). `NameParser.similarity`: igual si coinciden sin espacios, y compara también con guiones entre letras pegados. Tests en `EditionTest.hyphens`.
- Ber pidió filtro «con / sin subtítulos en mi idioma» (idioma de Android). Propuesto, esperando "hacelo".

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: "Hacelo" (A, B, C y leer «Serie - 01»).
- **Beta 53** (CI verde): `NameParser.parseDashEpisode` («Serie (x) - 07 [2022…]» → T1E7, año de los corchetes). `Match.stripEdition` + `pickRerelease` (sin palabras de edición, título ≥0.9 y año TMDb ≤ año del archivo) como segundo intento en `findMovie`. `WhyRepo` (prefs «porque»): cómo se buscó y qué contestó TMDb, en la ficha del Otro video; la búsqueda de parecidos agrega "tampoco encontré algo parecido". Tests `EditionTest` (3).
- Lo que ya estaba en Otros se reprocesa con Index › «Volver a buscar los no reconocidos».

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: Avengers.Endgame.Encore.2026.IMAX no se reconoció ni fue a Por confirmar; Three Body Problem «- 01 [2022…]» asignada como serie daba «0 capítulos · 15 sin número» y seguía en Por confirmar como peli.
- Avengers: el nombre se lee bien (Avengers Endgame Encore, 2026); TMDb tiene Endgame 2019 → palabra extra + año distinto. Propuesto A (ignorar palabras de edición), B (reestreno: año posterior y título igual → aceptar), C (mostrar en la ficha por qué no se reconoció). Esperando "hacelo".
- **Beta 52** (CI verde): `folderItem`: capítulos sueltos en la raíz de la carpeta asignada sin temporada en el nombre → temporada 1. Al aplicar, sus «¿Es esta?» se borran (`SuggestRepo.done`).
- Propuesta pendiente: que el lector automático entienda «Serie - 01 [..]» como capítulo.

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: al elegir en TMDb desde Por confirmar abre la ficha pero el foco queda en Inicio; y Volver con el foco en Inicio sale de la app.
- **Beta 51** (CI verde): causa 1: la ficha nueva (MovieL/ShowL) se abre antes de que la biblioteca la tenga, se dibuja «ya no está» y el foco cae en su botón, que después desaparece. `LevelScreen` ahora vuelve a dar el foco cuando el nivel pasa a estar listo (`LaunchedEffect(top, ready)`). Causa 2: Volver con el foco en el menú lo manejaba Android (salir). `TvRoot` tiene `BackHandler` cuando hay niveles abiertos y el foco no está en el contenido → `Nav.back()`.

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber probó 48 y 49: "quedó todo muy bien". Pidió imagen en cada capítulo y, si no hay, el póster de la temporada. "Hacelo".
- **Beta 50** (CI verde): `EpisodeRow` con la imagen del capítulo (`still` de TMDb, w300, apagada si está visto); sin imagen, póster de la temporada (`seasonPoster`, de `/tv/{id}`) o de la serie. En la pantalla del capítulo, el póster de la cabecera es el de la temporada.
- Excluir serie: Ber dijo "solo local"; se le preguntó si significa "sin tocar Simkl" u "opción A". Sin respuesta todavía.

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: 30 temporadas de Los Simpsons y 12 de Big Bang, solo reconoció un capítulo; no puede aceptar uno por uno. Pidió asignar carpeta raíz → serie y carpetas de temporada, y que la temporada sea nivel 3. "Hacelo".
- **Beta 48** (CI verde): carpeta → serie. Explorar › adentro de una carpeta «Es una serie» → TMDb (solo series) → vista previa `FolderL` (capítulos y temporadas que salen, subcarpetas sin número: «Es la temporada…»/«Ignorar», archivos sin número) → Aplicar. La regla (`scan/Folders.kt` puro + `FolderRepo`, prefs «carpetas») manda sobre el nombre también en escaneos futuros (`identifyOne`). Ficha de la serie: «Carpeta asignada» + Quitar asignación. Tests `FoldersTest` (4).
- **Beta 49** (CI verde): serie nivel 2 con tarjetas de temporada (póster TMDb de `/tv/{id}`, una consulta, en memoria), temporada nivel 3 (`SeasonL`), capítulo nivel 4. Series de una temporada: capítulos directo.
- Limitación conocida: si la carpeta asignada está indexada por una fuente anidada aparte, los capítulos nuevos de esa fuente no toman la regla solos (Aplicar sí los pasa).
- Sigue sin respuesta: excluir serie entera (A quitar / B excluir por TMDb, recomendada B).

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: el foco en Por confirmar se sigue yendo al menú al responder Sí o No (la 46 no alcanzó).
- **Beta 47** (CI verde): en vez de rescatar después, el foco se mueve antes: al tocar Sí/No pasa al Sí de la fila vecina (abajo, si no arriba) antes de que la fila se borre; si era la última, a "Volver". Segundo intento con scroll si la vecina no estaba en pantalla. Las filas tienen `Nav.mark` para volver de "Ver".

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: «Por confirmar» pierde el foco y se va a Inicio del menú; pasa en las secciones nuevas. Pidió que revisar y arreglar el foco sea regla.
- **Beta 46** (3791606, CI verde): causa: al borrarse lo enfocado, Android pone el foco en el primer enfocable de la ventana (Inicio del menú) antes de que corra el rescate, y el rescate no actuaba si el foco estaba en el menú. Ahora `MainActivity` sabe si el usuario fue al menú (← o Volver, `userToMenu`); si el foco cae en el menú solo (hasta 1 s después de perderlo el contenido), se devuelve al contenido.
- Regla nueva en `CLAUDE.md` de FlareBelt y `docs/UI.md` "Foco": revisar el foco al abrir, al volver y cuando algo desaparece, antes de publicar.
- Ber solo tiene archivos HDR10 y DV+HDR (ya se detectan): HDR10+/DTS-HD/DTS:X/3D quedan sin muestras, se dejan.

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: "seguí, hacelo" (después de probar la 44). Se hizo lo que quedaba programable sin archivos de prueba.
- **Beta 45** (12aec73, CI verde): Universos en Sagas. `Universe`/`UNIVERSES` y `sagas(movies, universes)` en `scan/Sagas.kt` (probado; universos primero, id negativo), `Tmdb.moviesWithKeywords` (`/discover/movie?with_keywords=a|b`, hasta 10 páginas), `SagaRepo.universes` + `fillUniverses()` (prefs "u-1"/"u-2", cada 7 días, un intento por hora como mucho). Palabras clave verificadas en themoviedb.org: MCU 180547 (83 pelis), DCEU 229266 (17), DCU 312528. Sin carátula propia: usa la de la primera peli y dice "N pelis".
- Queda: análisis HDR10+/DTS-HD/DTS:X/3D (hace falta un archivo de muestra de cada uno).

## 2026-12-07 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: el botón de Just en Ajustes decía «Actualizar» y bajaba una y otra vez sin mirar la versión. Eligió la opción B (comparar con GitHub).
- **Beta 44** (f9e2b40, CI verde): `Player.justBeta` (lee "beta N" del versionName de Just), `JustInstall.latest()` (título de la release `beta` como el UpdateChecker de Just; API y, si falla, la página; caché 1 h). El botón: Instalar / «Actualizar a beta N» / «✓ … al día» (tocarlo vuelve a fijarse). Sin saber la última, no baja a ciegas.
- Aparte, en la PC: se instalaron 55 skills de usuario (frontend-design, last30days sin su hook Stop, 53 de marketing) y `~/.claude/CLAUDE.md` con las 6 reglas de claude-token-efficient, sin su hook de auto-commit con `--no-verify`.

## 2026-12-06 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: "seguí con todos los pendientes que puedas de una vez". Se hicieron los que no piden decisión ni prueba en la tele, de a una beta y esperando cada CI:
- **Beta 41** (CI verde): Próximamente en la ficha de la serie (REQUISITOS §9): `upcomingEpisodes`/`upcomingLine` en `scan/Soon.kt` (probados), `Library.upcomingFor`, `UpcomingSection` (renglones grises enfocables solo para que la lista baje).
- **Beta 42** (bbcf770, CI verde): Simkl `/sync/playback` (formato confirmado en la doc nueva, api.simkl.org/openapi.json; Apiary se apaga en oct 2026): `parsePlayback`/`applyPlayback` en `SimklSync.kt` (probados), `Simkl.pullPlayback` en cada sync. La pausa de allá gana si es más nueva que `lastPlayed` + 1 min y no se vio después; % → ms con la duración guardada o la del análisis.
- **Beta 43** (34c9709, CI verde): subtítulos externos en el cuadro Subtítulos: `scan/Subs.kt` (`externalSubs`, probado), `Library.externalSubsOf` (mira la carpeta al abrir la ficha, caché por huella). 67 tests JVM.
- Quedan para Ber: probar betas; Marvel/DC por palabra clave (él lo dejó para más adelante); análisis HDR10+/DTS-HD/3D (necesita archivos de prueba).

## 2026-12-06 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: al eliminar un archivo seguía visible y reproducible. Causa (él mismo la encontró): una carpeta indexada adentro de otra indexada, el archivo estaba dos veces en el índice y «Eliminar» sacaba una sola fila. Beta 38 probada: "anda todo". "Hacelo" para el arreglo.
- **Beta 40** (a5a5dc0, CI verde): `scan/Nest.kt` puro (`placeOf`, `pathKey`, `insideOf`, `skipDirs`, `underSkip`, `samePlace`, `overlapping`, `SkipFs`; 59 tests JVM). `scanSource` saltea las subcarpetas con fuente propia (`SkipFs` + `storeSkipping`, así no cuentan como faltantes) y `dropNested` borra las filas repetidas que la de adentro ya tiene. `Remover.copies` muestra una copia por archivo y `delete` saca todas las filas del mismo archivo. Al agregar carpeta, `Dlg.Nested` avisa. Explorar cuenta lo indexado por la de adentro (`indexedPaths`). Lección: `SourceFs by fs` delega también `walk()`, hubo que pisarlo con `super<SourceFs>.walk()` (lo atrapó un test).

## 2026-12-06 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: al salir de una carpeta en Explorar, el foco se iba al menú lateral.
- **Beta 39** (28322f8, CI verde): la lista de Explorar arranca en la fila elegida al volver (LazyListState con el índice de `Nav.returnKey`; si no, esa fila no estaba compuesta y el foco se escapaba) y `first` va en la primera fila (antes solo en «Volver» mientras cargaba). Lección: en un nivel con LazyColumn, `Nav.mark` solo sirve si la fila está compuesta.

## 2026-12-06 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber quiere recorrer las carpetas indexadas con el control para ver si falta algo. Pidió: botón «Explorar» al lado de «Quitar», portada chiquita en lo indexado, video sin indexar → agregar buscando en TMDb, quitados tachados con ✗ roja que preguntan si sacarlos de Excluidos. "Hacelo".
- **Beta 38** (3d99771, CI verde): `SourceFs.listAll` (Local y SMB, todos los archivos), `scan/Explore.kt` puro (`exploreEntries`, `fromIndex`, probado; 54 tests JVM), `Library.explore` y `Library.addOne` (huella + Otro video con MatchRow "other" para que el identificador no lo pise mientras se busca), `Level.ExploreL` + `ui/ExploreUi.kt`. `Ask`, `Pill` y `openSearch` pasaron a `internal`. No probado en la tele.

## 2026-12-06 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: Sagas tiene que ser un ítem del menú, debajo de Series, limpio (sin vistas/no vistas/4K). Y para "Piter Acending" quería que la app pregunte si es Jupiter Ascending. "Hacé todo".
- **Beta 36** (24b87d5, CI verde): `Section.SAGAS` debajo de Series (también en la barra del teléfono), sin filtros ni orden; se sacó el botón «Sagas» de Pelis (`ViewPrefs.movieSagas`). La fila de Inicio sigue.
- **Beta 37** (3752572, CI verde): «¿Es esta?». `queryVariants`, `spelling` (Dice de pares de letras) y `pickSuggestion` en `scan/Match.kt` (probados, 52 tests JVM); `SuggestRepo` (prefs "sugerencias": sugerencia por huella, ya buscados, respondidos No); `Library.suggestPending` después de identificar (Otros videos no marcados a mano, 3 a la vez). Ficha del Otro video: Sí / No / Buscar otra; Index › Por confirmar arriba de Otros videos. Comprobado en la web de TMDb: "piter acending" no trae nada, "acending" trae Jupiter Ascending. Sin clave de TMDb en la PC no se probó en vivo.

## 2026-12-06 · JustAnotherPlayer · charla de GestuBernS
Ber quiere un nombre prolijo del APK de Just para recomendarlo desde el código de FlareBelt.
- **Beta 14** (508c725, CI verde): cada beta sube `JustAnotherPlayer.apk` (nombre fijo) a la release `beta`. Link fijo: `https://github.com/bersoage/justanotherplayer/releases/download/beta/JustAnotherPlayer.apk` (probado, baja). El número va en el título de la release ("JustAnotherPlayer beta 14") y `UpdateChecker` lo lee de ahí; si no, busca el nombre viejo con número.
- Transición: también sube `JustAnotherPlayer-betaN.apk` para que el Just instalado (beta 13) vea la actualización. Sacarlo cuando la tele tenga la 14 o más nueva.
- Se le pasó a la sesión de FlareBelt: botón que baje e instale Just con ese link (a proponer a Ber).

## 2026-12-06 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: Simkl tiene que ser la primera tarjeta de Index, y pidió pelis agrupadas (Marvel, Batman, los 4 John Wick). "Hacé todo": Sagas de TMDb con botón en Pelis, nivel de saga, fila en Inicio; Marvel/DC enteros quedan para después.
- **Beta 34** (7338a66) y **Beta 35** (d12ed00), CI verde. Error de la sesión: se subió la 35 sin esperar el CI de la 34 y las dos calcularon "34"; la 35 pisó la release `beta-34`. Arreglado: se re-corrió (salió `beta-35`), notas de la 34 corregidas y `concurrency` en `build.yml` (4e81ba2, `[skip ci]`).

## 2026-12-06 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: Vision Quest está en el disco pero no en Simkl (la vio afuera; en FlareBelt 0 vistos). Eligió que lo del disco que Simkl no tiene se agregue solo.
- **Beta 33** (e5a0f22, CI verde): al sincronizar, lo del disco que no está en ninguna lista de Simkl y no tiene nada visto acá va a «Plan to watch», todo junto, una sola vez por título. REQUISITOS §9 al día.

## 2026-12-06 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: que el usuario elija cada cuánto indexar y sincronizar, y una sección Próximamente como el "Next" de Simkl (captura). "Hacé todo": opciones recomendadas, y en Próximamente entran las series que se ven en Simkl + las del interruptor.
- **Beta 31** (7cc4b6c, CI verde): Index → «Revisar el disco» (al abrir / 1 h / 6 h / 1 día / a mano) y «Al enchufar un USB»; Ajustes → Simkl «Traer cambios» (10 min / 30 / 1 h / a mano).
- **Beta 32** (e12d19a, CI verde): pantalla Próximamente (Hoy / Esta semana / Más adelante, cuenta regresiva), interruptor en la ficha, apagado solo al terminar la serie. Falta la sección gris en la ficha.
- Nada probado en la tele.

## 2026-12-06 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: lo que cambia en Simkl solo aparece con el botón manual. Causa: `Simkl.syncSoon()` no se llamaba desde ningún lado (la entrada de la beta 24 decía que estaba en `onStart`). "Hacelo" a 1 y 2.
- **Beta 30** (5783d96, CI verde): sincroniza al entrar (como mucho cada 1 min) y cada 10 min con la app a la vista. Primero `/sync/activities`, baja datos solo si cambió algo.
- Ber pidió una sección **Próximamente** como el "Next" de la app de Simkl (captura): pendiente de propuesta.

## 2026-12-06 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: con la indexación automática Pelis y Series quedaban vacías ("la indexación debe ser de fondo mientras veo lo ya indexado"), que Otros videos vaya dentro de Index, y un botón para bajar Just desde Ajustes (Just publicó un APK con nombre fijo). Ber dijo "hacé todo": van las opciones recomendadas.
- **Beta 29** (1b575a3, CI verde): biblioteca que no se vacía (armado que no se cancela), Otros videos como tarjeta y nivel 2 de Index, botón Instalar/Actualizar JustAnotherPlayer en Reproducción y en el cartel de "no hay reproductor".
- No se pudo confirmar la causa con `adb`: la tele está en otra red (192.168.2.x) que la PC (192.168.1.x).

## 2026-12-06 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber: "agregá un ítem lateral que se llame Index, quiero todo lo que es índice de archivos separado". "Hacelo" a la propuesta.
- **Beta 28** (d306aa1, CI verde): ítem **Index** entre Buscar y Ajustes con Fuentes, Indexación, TMDb, Análisis técnico y Excluidos. Ajustes solo con lo general. `docs/UI.md` al día.

## 2026-12-06 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Ber, probando la 23: al quitar una peli no sabía cómo traerla de vuelta. Pidió que Quitar y Eliminar pregunten "¿estás seguro? sí / no". "Hacelo" a la propuesta de tres puntos.
- **Beta 27** (2ec64fb, CI verde, compilada antes en la PC): Quitar con Sí / No y "Para volver a mostrarla: Ajustes → Excluidos" resaltado; aviso abajo al quitar; Eliminar con Sí / No, "No se puede deshacer" y el foco en No.
- Gh logueado con la cuenta de Ber; se borraron `build-log-2/14/19` con su OK.
- Ber pidió un ítem lateral **Index** con todo lo del índice aparte: propuesto, sin hacer.

## 2026-12-06 · FlareBelt · sesión local de FlareBelt (PC de Ber)
Primera sesión propia de FlareBelt, corriendo en la PC (`C:\dev\FlareBelt`). Ber dijo "hacelo" a preparar la PC.
- Instalado: GitHub CLI (winget), SDK de Android (cmdline-tools, android-35, build-tools 34, platform-tools/adb) en `C:\Android\Sdk`, Gradle 8.9 en `C:\Android\gradle-8.9`. Licencias del SDK aceptadas. `ANDROID_HOME`, `JAVA_HOME`, `PATH` y `JAVA_TOOL_OPTIONS` (arreglo del loopback de Java) como variables del usuario. `local.properties` con `sdk.dir` (no va al repo).
- Beta 26 compila acá (`assembleDebug`) y pasan los 42 tests JVM. Sin cambios de código.
- Falta: `gh auth login` lo hace Ber.

## 2026-12-06 · FlareBelt · charla de GestuBernS
Ber: "meté todo desde que arrancamos FlareBelt y le damos su propia sesión".
- [apps/flarebelt-charla.md](apps/flarebelt-charla.md): todos los mensajes de Ber sobre FlareBelt, textuales (sin secretos).
- `apps/flarebelt.md` → "Cómo trabaja una sesión de FlareBelt": arranque, trato con Ber, compilar/publicar, lecciones del foco, Simkl, red.
- Repo de FlareBelt: `tools/jvmtest/` con los 42 tests JVM (antes vivían en un directorio temporal de la sesión).
- Se abre una sesión nueva solo para FlareBelt; la charla de GestuBernS deja de tocar FlareBelt.

## 2026-12-06 · Herramientas · charla de GestuBernS
Ber pidió instalar graphify y ver cómo ahorrar tokens con eso. Se instaló en el contenedor y se probó con una copia de FlareBelt. Todo anotado en [herramientas/graphify.md](herramientas/graphify.md) para que lo aprendan las charlas nuevas.
- Sirve: grafo del código sin gastar tokens, preguntas ~5 veces más baratas que leer los archivos.
- Falla en Kotlin con `; private set` en el mismo renglón (24 renglones en FlareBelt y GestuBernS): propuesto pasarlos a dos renglones, sin hacer.
- PC de Ber (BER-PC): las carpetas "Desktop" y "FlareBelt" de Remote Control figuran como no disponibles para las sesiones en la nube. Ber preguntó si usar D: en vez de C:. Ver pendientes.

## 2026-12-06 · FlareBelt · charla de GestuBernS
Ber pidió marcar temporada, ofrecer los anteriores al marcar (y los siguientes al desmarcar) y ordenar capítulos del primero o del más nuevo. Ber dijo "hacelo" a la propuesta con las opciones recomendadas: no preguntar al terminar en el reproductor, contar también lo emitido según TMDb y usar un orden para todas las series.
- **Beta 26** (d47c8de, CI verde): `scan/Marks.kt` (puro, probado), `Library.episodesFor` (trae de TMDb las temporadas que falten, `Tmdb.seasonNumbers`), `Player.markMany/restore`, `Simkl.changedMany` (un solo envío), DAO `putWatches/watchesStarting`, `Show.upToDate`. En la ficha: "Al día" con "Deshacer", marcar o desmarcar la temporada, pregunta "Sí, todos / Solo este", "Orden: del primero / del más nuevo" (`ViewPrefs.episodesNewest`), botones de la cabecera en FlowRow. 42 tests JVM. No se probó en la tele.

## 2026-12-06 · FlareBelt · charla de GestuBernS
Ber registró FlareBelt en Simkl (AUTH V2, PIN, App #8277538, sin client_secret) y pasó el client_id, que Simkl marca como público.
- **Beta 25** (4d58c47, CI verde): client_id de Simkl por defecto en `app/build.gradle.kts` (el secreto `SIMKL_CLIENT_ID` o `simkl.clientId` lo pisan). Probado en vivo: `POST /oauth2/device` devolvió un código. Los tokens del usuario solo quedan en el aparato. Falta que Ber lo pruebe con su cuenta.

## 2026-12-06 · FlareBelt · charla de GestuBernS
Ber: "hacelo" a Quitar/Eliminar y a seguir con Simkl en paralelo.
- **Beta 23** (ed96900, CI verde): cuadro "Quitar o borrar" en las fichas de peli, capítulo y Otros (versión elegida): "No es peli ni serie", "Quitar de la biblioteca" (tabla `excluded`, Room v8, Ajustes → Excluidos) y "Eliminar archivo" (`scan/Remove.kt`: SMB con permiso DELETE revisado antes y otra vez al borrar; local con `MediaStore.createDeleteRequest` o directo con acceso a todos los archivos; doble confirmación; se elige la copia).
- **Beta 24** (a933abe, CI verde): Simkl con AUTH V2 (el V1 se da de baja ~abril 2027). `simkl/SimklSync.kt` (puro, probado: parseo de all-items, merge "gana lo más reciente / la cola local manda", cuerpos de history y scrobble) y `simkl/Simkl.kt` (device flow, refresh, cola en prefs, activities + date_from, ids_only para lo sacado, scrobble start/pause, `pageUrl`). Tarjeta en Ajustes y "Ver en Simkl". 38 tests JVM. **Sin probar contra Simkl:** falta el client_id. Se creó el entorno "Android recauchutado" (red con api.simkl.com y los docs).

## 2026-12-06 · FlareBelt · charla de GestuBernS
Beta 21 probada: foco, orden de series por el último capítulo y nombres de capítulos andan bien. Ber pidió los subtítulos en 3 columnas, solo el idioma.
- **Beta 22** (5bd6e7f, CI verde): `TechPanel` → Subtítulos sin Formato ni Nombre, idiomas en 3 columnas llenadas de arriba abajo.
- Siguiente: Simkl. Bloqueado: hace falta el `client_id` de Simkl (secreto `SIMKL_CLIENT_ID`, lo carga Ber) y que la red de la sesión deje entrar a api.simkl.com para leer los docs y probar.

## 2026-12-06 · FlareBelt · charla de GestuBernS
Ber: al indexar, cada peli nueva mandaba el foco a "Inicio" del menú ("hay muchas cosas que llevan al mismo foco, buscá todas"), y Series → Estreno debe ordenar por el estreno del último capítulo del disco ("una serie de 2024 con un capítulo de ayer no puede quedar en 2024").
- **Beta 21** (702c33d, CI verde): red de seguridad del foco (`ui/FocusKeep.kt`, `Modifier.keep`, `rescue()` en TvRoot: si el contenido pierde el foco y no está en el menú, vuelve a lo mismo o a una vecina). Causas arregladas: filas de la grilla con clave de la primera peli (ahora por número y cada carátula por su peli), filas de Inicio, Otros que pasan a Pelis, capítulos de la serie, `Pill` que cambiaba de tipo, botones de Indexación que se van, renglón "sin analizar" enfocable. Capítulos desde TMDb (`Tmdb.season`, tablas `episode_info` y `season_fetch`, Room v7, `fetchSeasons` tras identificar), `Show.latest/lastAired`, orden Estreno por el último capítulo, "Último: T2 E5 · fecha" en la carátula, nombre/argumento/imagen en capítulos. 34 tests JVM. Lo del foco no se pudo probar sin la tele.

## 2026-12-06 · FlareBelt · charla de GestuBernS
Beta 19 probada: el selector de reproductor, los botones de versión y la detección de DV/Atmos andan. Fallaban los idiomas de subtítulos (faltaban idiomas y los MKV sin marca salían sin idioma) y al pausar una fuente nueva lo indexado quedaba "desconectada".
- **Beta 20** (ab1bc0e, CI verde): idiomas como NOVA (`langName` con la lista de Android en castellano y variante, `langBase`, códigos B→ISO; MKV sin marca = inglés salvo que el nombre diga otro; "und" = sin idioma; `TECH_PARSER` 3). La fuente queda conectada apenas se abre en `scanSource`; `Library.probe` al reproducir algo "desconectado" (idea de Ber). 33 tests JVM. Duda resuelta como NOVA: si la pista está marcada, manda la marca aunque el nombre diga "Latino".

## 2026-12-06 · FlareBelt · charla de GestuBernS
Beta 18 probada: "Preguntar cada vez" iba derecho a Just y los idiomas de subtítulos se leían mal. Ber pidió botones de versión en el encabezado (siempre con una elegida) y abajo todo el espacio para los datos técnicos, con los subtítulos en un cuadro aparte en columnas.
- **Beta 19** (18d7807, CI verde): lista propia de reproductores (`Player.players/pick/picking`, diálogo `PickPlayer`, en Ajustes se fija cualquiera); idioma por nombre de pista si no hay etiqueta (`trackLang`, `forcedByName`, sin asumir inglés, `TECH_PARSER` 2 → se reanaliza todo); `VersionPicker` en el encabezado con la mejor preelegida, `TechPanel` con cuadros Video / Audio / Subtítulos / Archivo; "Pausar" también frena el análisis (`Library.pauseAnalysis`). Esto corrige lo que decían mal las notas de la 18.

## 2026-12-06 · FlareBelt · charla de GestuBernS
Beta 16 probada: la reproducción anda y Just devuelve el % (16%). Ber pidió: ver qué versión se reproduce, el capítulo como nivel 3, que el foco no se vaya al menú al volver del reproductor, que tocar una sección del menú vuelva siempre a su nivel 1, y el análisis técnico (HDR, DV, audio). Decidió que lo visto y la posición se comparten entre versiones (no tocar).
- **Beta 17** (bc3d278): nivel 3 de capítulo, Nav con "desde dónde" por nivel, botón único Reproducir/Retomar con la calidad, foco al botón al volver del reproductor (`Player.returned`), menú siempre al nivel 1.
- **Beta 18** (991141c): `scan/Tech.kt` lector propio MKV/MP4 (29 tests JVM con archivos de ffmpeg y un MKV con DV armado a mano), tabla `tech` (Room v6), análisis en segundo plano, insignias, tres renglones por versión, "Reproducir 4K DV", filtros Dolby Vision y Audio en español. Ojo: las notas de la beta 18 dicen que el análisis "pausa con el resto", pero "Pausar" solo frena los escaneos; el análisis sigue.

## 2026-12-06 · FlareBelt · charla de GestuBernS
Beta 15 anda, pero el foco se iba al menú al tocar un orden (cambiaba el tipo de botón). Beta 16 (304f776, CI verde; un intento antes falló por un `source()` duplicado en el DAO, log `build-log-19`): arreglo del foco + reproducción con JustAnotherPlayer. Todos los archivos van por un servidor HTTP propio en 127.0.0.1 (como NOVA, que ya andaba con Just), API de MX Player con `return_result`; visto por umbral (80–95%, 90 por defecto) o `playback_completion`, si no empezada con posición. Tabla `watch` (Room v5). Retomar/Desde el principio/Marcar vista, Seguir viendo, Empezadas y filtro Todas/No vistas/Empezadas. Simkl sigue pendiente.

## 2026-12-06 · FlareBelt · charla de GestuBernS
Beta 14 confirmada por Ber ("anda bien"). Beta 15 (dd3a687, CI verde): orden en Pelis (Estreno, Nombre, Agregada, Puntaje, Tamaño) y Series (Nombre, Estreno, Último en el disco, Puntaje), en las dos direcciones, filtro "Solo 4K", todo guardado; Inicio con filas Estrenos más nuevos, Series con capítulos nuevos, Mejor puntuadas y En 4K; fondo de TMDb en las fichas. Decisión: "No vistas"/"Empezadas"/"Seguir viendo" esperan a la reproducción (el visto sale de ahí; Simkl solo sincroniza).

## 2026-12-06 · FlareBelt · charla de GestuBernS
Beta 14 (7500fdc, CI verde): tercera línea con la ruta completa de cada archivo (`//PC/compartida/…` o `/storage/…`), indexación y TMDb siguen con la app cerrada (aviso de Android con "Pausar"), WorkManager cada 6 h y al enchufar USB (solo en Automática), maqueta de serie a "Próximamente", nota de TMDb comercial en PENDIENTES. Las releases `build-log-2` y `build-log-14` no se pudieron borrar desde la sesión (403): las borra Ber a mano.

## 2026-12-06 · FlareBelt · charla de GestuBernS
- **Beta 12 confirmada** por Ber ("parece que anda bien").
- **Beta 13:** nivel 2 (ficha de peli, serie u otro video a pantalla completa, reemplaza al cartel flotante) y nivel 3 "Buscar en TMDb" para corregir como NOVA: título/año editables, Peli/Serie, todas o una versión, "No es peli ni serie", corregir temporada/capítulo, "Volver a lo automático". Corrección manual por huella (`matches.manual`). Volver sube un nivel y devuelve el foco a la carátula.

## 2026-12-06 · FlareBelt · charla de GestuBernS
- **Beta 12:** con la 11, Ber vio "150 videos esperando TMDb" y el escaneo trabado en Desktop (TMDb esperaba a que terminara todo). Ahora: motor de escaneo por carpeta (`scan/Engine.kt`, probado en JVM: pausar/seguir, red cortada, archivo lento, movidos) con estado guardado en `scan_state` (Room v4); fuentes en paralelo; TMDb en paralelo (4 a la vez) disparado por cada tanda nueva; Ajustes → Indexación (Automática/Manual, Pausar/Seguir/Cancelar); cartel al abrir con pausadas; huella con límite de 30 s. Actualizador: plan B por github.com/…/releases/latest (la API sin token tiene 60/h por IP y con CGNAT se agota) y errores con la causa.
- Intento de usar la PC de Ber (BER-PC) por Remote Control: aparece pero "not available" para sesiones en la nube. Se sigue desde la nube.

## 2026-12-06 · FlareBelt · charla de GestuBernS
- **Beta 11: TMDb.** Parser de nombres adaptado de NOVA (Apache 2.0, con créditos), identificación por huella (tabla `matches`) y pelis/series de TMDb (tabla `titles`, Room v3). Tres grupos: Pelis (grilla por estreno mundial), Series (grilla) y **Otros videos** (sección nueva). Varias versiones = una sola peli; la fecha de agregada es de la peli, así que reemplazar 1080p por 4K no la vuelve "recién agregada". "Agenda" pasó a "Próximamente". Atribución de TMDb en Acerca de. Probado en JVM (parser, armado de la biblioteca y elección del resultado); TMDb real sin probar (desde la sesión no hay acceso a TMDb).

## 2026-12-06 · FlareBelt · charla de GestuBernS
- **Docs con lo de la ficha de NOVA** (charla del 5 dic en claude.ai, con capturas en `docs/charlas/` de FlareBelt): "Próximamente" / "Soon" reemplaza a Agenda; fecha de estreno siempre mundial; el reemplazo de versión conserva todo; REQUISITOS §13 (ficha de peli: versiones, subtítulos preferidos, póster y fondo elegibles, reparto con fotos, Quitar / Eliminar con doble confirmación solo si la fuente se puede escribir) y §14 (subtítulos online al final). Se mantuvieron §2b y la regla de navegación, que el zip no traía.

## 2026-12-06 · FlareBelt · charla de GestuBernS
- **Beta 10:** botones que nunca se desactivan (un botón desactivado perdía el foco y la tele saltaba a Inicio), menú que solo cambia de sección si el usuario se mueve en él, interfaz 25 % más chica en TV con «Tamaño de la interfaz», menú lateral que entra entero y tecla Atrás.
- Anotado en `docs/REQUISITOS.md` de FlareBelt: tres grupos Pelis / Series / **Otros videos** (pedido de Ber, para la etapa de TMDb). Reglas nuevas en `docs/UI.md`.

## 2026-12-05 · FlareBelt · charla de GestuBernS
- **Beta 9:** la caja negra atrapó un cierre en la beta 8 (→ desde el menú: «FocusRequester is not initialized» por el plan B de `focusRestorer` hacia un ítem perezoso no dibujado). Ahora `focusRestorer()` sin plan B.

## 2026-12-05 · FlareBelt · charla de GestuBernS
- **Regla de navegación con el control** acordada con Ber y escrita en `docs/UI.md` de FlareBelt: flechas de a un elemento; ← sin nada más a la izquierda va al menú (sección actual); Volver sube un nivel; → desde el menú vuelve adonde estabas.
- **Beta 8:** implementada para el nivel 1 (focusProperties exit + focusRestorer + BackHandler).

## 2026-12-05 · FlareBelt · charla de GestuBernS
- **Beta 7:** «PCs en red» (idea de Ber): cada PC guardada con sus carpetas; agregar carpeta sin repetir datos, editar PC vale para todas sus carpetas, búsqueda de PCs en la red (puerto 445 + nombre NetBIOS) y ✓ en lo ya indexado. Migración de Room 1→2.

## 2026-12-05 · FlareBelt · charla de GestuBernS
- **Beta 6:** en la tele los campos del formulario de Windows se encimaban con el teclado, y al darle Enter se salía sin cartel (posible crash). Ahora cada dato se edita en su propio cartelito, hay caja negra que muestra el último error al abrir y más reglas de R8 para smbj/dcerpc.

## 2026-12-05 · FlareBelt · charla de GestuBernS
- **Beta 5:** el formulario de Windows ahora se maneja con el control: foco inicial en la IP, ↑↓ entre renglones y "Siguiente" del teclado. Antes el foco caía en la contraseña y no subía.

## 2026-12-04 · FlareBelt · charla de GestuBernS
- **Beta 4:** carpetas de Windows al estilo NOVA (lista las compartidas, indexar o explorar) y actualizador que muestra los errores y chequea cada vez que se entra.

## 2026-12-04 · FlareBelt · charla de GestuBernS
- **Beta 3:** fuentes de video (tele, USB, carpeta de Windows) con selector de carpetas propio, índice en Room, huella para movidos y renombrados, escaneo al abrir con pregunta antes de sacar, y "Reindexar y limpiar" con backup.

## 2026-12-04 · FlareBelt · charla de GestuBernS
- **Beta 2:** en la tele solo se podía navegar el menú; ahora las tarjetas de la derecha toman el foco, ← o Atrás vuelve al menú y el APK bajó de 42 MB a 3,3 MB.

## 2026-12-04 · FlareBelt · charla de GestuBernS
- Se subieron los docs de diseño del usuario y se armó la **beta 1**: esqueleto para Android TV, menú con el control,
  Ajustes con actualizador desde GitHub y Acerca de con firma. Compila en CI.
- Firma con keystore propio fuera del repo (secretos de GitHub). Secretos cargados: beta 1 publicada y firmada.

## 2026-12-04 · FlareBelt · charla de GestuBernS
- Se sumó **FlareBelt** al proyecto (biblioteca de películas, series y episodios; repo recién creado). Ficha inicial en `apps/flarebelt.md`.
- Se agregó su `CLAUDE.md` (después de darle permiso a la app de Claude sobre el repo).

## 2026-12-04 · general · charla de Claude (Claude Code) · todo lo pendiente (con el OK del usuario para publicar sin esperar)
- **GestuBernS beta 18** (rama `claude/g2b-integral` → `main`): repaso con la [especificación integral](apps/gestuberns-interfaz.md).
  - Vidrio ahumado con los valores exactos de la guía 3.1 (fondo #141415, superficies #222226/#2A292D, control #1B1B1E, texto #F4EFE5/#B9B4AB).
  - Reflejo cálido muy suave arriba que se apaga antes de la lista (`glassBackground`).
  - Barra de abajo propia y compacta (64 dp + inset) con cápsula ámbar; reemplaza la `NavigationBar` de 80 dp.
  - Gestos: logo 36 dp y título 22 sp, filas de ~60 dp (entran 6 + «Nuevo gesto»), buscador con cruz para limpiar y aviso «Ningún gesto coincide».
  - Selector de acción con filas de vidrio; listas sin el fondo propio de `ListItem`.
  - Íconos de grupos de Q'app pastel, iguales a los de Q'app (`ui/QappIcon.kt`). Textos: «Q'app» en vez de «Q'App».
  - Franja de Q'app del launchpad en lavanda oscuro (#302A3D); migración de config v5 solo para quien tenía el azul de fábrica. La paleta suma lavanda claro y lavanda.
  - Acerca de: se sacó la frase de GMD (pedido del usuario: ya es una app independiente).
  - Verificado: `testReleaseUnitTest`, `assembleRelease` y capturas de todas las pantallas en oscuro y claro (Robolectric, solo local). No se pudieron capturar los diálogos (editor de launchpad, Áreas y bordes).
- **QuarentenApp beta 26** (rama `claude/pastel` → `main`): encabezado con **QuarentenApp** entero y las secciones en fila (GRUPOS · TODAS LAS APPS · AUTO AGRUPAR · AJUSTES · ACERCA DE) en vez del menú ⋮, como la captura del usuario.
  - La capa monocromo del ícono ya era calada (el aviso de la entrada anterior era un error de la vista previa).
- **README de GestuBernS:** «Mejor con Q'app» ampliado con grupos por gesto, franja del launchpad y sincronización (sin beta, `[skip ci]`).
- **Promo solo de GestuBernS** (`promo/gestuberns-solo-promo.html`) pasada a `main` desde `claude/promo-g2b-solo`.
- **Quedan para el usuario** (necesitan el celular o una decisión suya): probar las betas 18 y 26, las 3 preguntas de HyperOS, si los ítems sueltos del launchpad van en orden alfabético, y la licencia para traducciones de la comunidad. El multi-idioma (inglés por defecto, después ruso, alemán y chino) es un trabajo grande y no se arrancó en esta charla.

## 2026-12-04 · Q'App · charla de Claude (Claude Code) · rediseño pastel
- **Rediseño pastel** según [la especificación](apps/qarentenapp-interfaz.md) y [los recursos](apps/qarentenapp-recursos/README.md), salió como **beta 25** (reemplaza la ciruela de la beta 24; con el OK del usuario después de ver las capturas).
  - Temas «Claro pastel» y «Oscuro pastel» (lavanda #CDB4F7), «Según el sistema» por defecto. Fuente Nunito (OFL en `licenses/`). Piezas en `ui/Pastel.kt`; `Glass.kt` se borró.
  - Migración de config v4: vidrio y azul noche de fábrica pasan a oscuro pastel; el acento de fábrica pasa a lavanda.
  - Sin barra inferior: «Todas las apps», «Auto agrupar», «Ajustes» y «Acerca de» van al menú ⋮. Encabezado con la Q escarchada, «Q’app» y estado del motor (Root/Shizuku/inactivo).
  - Estados con pastillas: copo «congelada(s)» azul y llama «descongelada(s)» ámbar, con singular/plural. Filas con chevron, sin switch.
  - Íconos de grupo pastel con relieve (accesos directos y widgets también), copito si están congelados. Ícono de inicio adaptativo de GPT (con monocromo).
  - Panel flotante, Ajustes (marca + onda), Acerca de y detalle de grupo rehechos. Nombre visible: «Q’app» / «QuarentenApp».
- Verificado: `assembleRelease`, tests y capturas claro/oscuro (Robolectric, solo local).

## 2026-12-04 · Q'App · charla de Claude (Claude Code) · rediseño
- **Rediseño «vidrio ciruela»** según [la guía](apps/qarentenapp-interfaz.md), salió como **beta 24** (2026-12-04, con el OK del usuario).
  - Fondo «Vidrio ciruela» por defecto de noche (migración v3: el azul noche de fábrica pasa a vidrio). Piezas en `ui/Glass.kt`.
  - Cian = congelar, ámbar = activas, siempre con texto. «Nuevo grupo» con degradé violeta a fucsia.
  - Grupos: encabezado compacto, buscador y filtro «Con apps activas», filas de ~54 dp con estado real. Orden alfabético intacto.
  - Panel flotante: vidrio dentro del contorno y la pantalla de atrás **sin oscurecer** (`backgroundDimEnabled=false`).
  - Falta: logo completo «QuarentenApp» con la Q multicolor y el ícono de inicio nuevo. Las maquetas son links privados de ChatGPT; hacen falta las imágenes.
- Verificado: `assembleRelease` y capturas en oscuro y claro (solo local).

## 2026-12-04 · GestuBernS · charla de Claude (Claude Code) · rediseño
- **Rediseño «vidrio ahumado»** implementado según [la guía](apps/gestuberns-interfaz.md), salió como **beta 17** (2026-12-04, con el OK del usuario).
  - Tema nuevo «Vidrio ahumado» y resaltado «Sol» (amarillo del logo), por defecto. Componentes en `ui/Glass.kt`.
  - Gestos: tarjeta del último gesto con el estado del motor, filas nuevas, «Nuevo gesto» abajo.
  - Editor: vista previa animada (`ui/GesturePreview.kt`), Acción/Movimiento/Dedos/Ejecutar juntos, dedos 1–5 en línea, «Guardar gesto».
  - Launchpad flotante con brillo y borde fino; se lee sobre apps claras y oscuras. Respeta los colores elegidos.
  - Migración de config v4: los colores de fábrica pasan al look nuevo; lo elegido a mano no se toca.
- Verificado: tests del motor, `assembleRelease`, capturas en oscuro y claro (Robolectric, solo local, no se subió).
- Decisión: el multi-idioma (en por defecto, es/ru/de/zh) va **después** del rediseño.

## 2026-12-04 · GestuBernS · Codex
- Se amplió la [especificación integral del rediseño](apps/gestuberns-interfaz.md) y se adjuntaron [maqueta, capturas de densidad y logo](apps/gestuberns-recursos/README.md). El código y la prueba de una build quedan pendientes.

## 2026-12-04 · Q’App · Codex
- Se publicaron las marcas con alfa y las tres capas adaptativas del launcher en [los recursos visuales](apps/qarentenapp-recursos/README.md).

## 2026-12-04 · Q’App · Codex
- Se incorporaron al repo [los archivos visuales del rediseño pastel](apps/qarentenapp-recursos/README.md) para acompañar la guía de implementación.

## 2026-12-04 · Q’App · Codex
- Se guardó la [especificación integral del rediseño pastel](apps/qarentenapp-interfaz.md), con temas, marca, ondas, motor, estados y criterios de prueba.

## 2026-12-04 · Q’App · Codex
- Se aprobó para prueba la [interfaz compacta de QuarentenApp](apps/qarentenapp-interfaz.md), con fondo sobrio, íconos escarchados multicolor y panel flotante sin alterar el fondo del celular.
## 2026-12-04 · GestuBernS · charla de Claude (Claude Code)
- **Video de promoción solo de G2B** (sin Q'App), 34 s, 1920×1080, sin voz: `promo/gestuberns-solo-promo.html`.
  Escenas: toques que van y vienen → 3 dedos ↑ recientes → 4 dedos • linterna → 2 dedos ↘ launchpad → placas → cierre.
  La placa "Root o Shizuku" se cambió por "Cada gesto, lo que quieras" (regla 9: no hablar de permisos). Pendiente de visto bueno del usuario.
- Decisión del usuario: las apps van a ser multi idioma (mínimo inglés, ruso, alemán y chino). Inglés como idioma por defecto.

## 2026-12-04 · GestuBernS · Codex
- Se documentó la interfaz elegida de vidrio ahumado con el degradé amarillo a naranja del logo en [la guía de interfaz](apps/gestuberns-interfaz.md).

## 2026-12-04 · general · charla de GestuBernS
- Se creó este repo como memoria compartida de las tres apps.
- Se agregó un `CLAUDE.md` en este repo y en los de GestuBernS, Q'App y JustAnotherPlayer que manda a leer este repo primero.

## 2026-12-03 · Q'App · charla de Q'App (anotado por la charla de GestuBernS, según los commits)
- Grupos siempre en orden alfabético y Acerca de con el ícono grande (pendientes C y D).
- "Mejor con GestuBernS": tarjeta, línea en Acerca de y sección en el README.
- Antes (2026-12-02): actualizar desde la app sin navegador, lista al instante, aviso de versión nueva.

## 2026-12-03 · GestuBernS · charla de GestuBernS
- **Video de promoción** G2B + Q'App en HTML (37 s, 1920×1080, sin voz, efectos sutiles): `promo/gestuberns-promo.html`.
  Decisión: primero la versión final horizontal (YouTube / Play Store); los otros formatos (vertical) después.
- **Beta 16:** pantalla dividida con mensajes según la causa y plan B con atajo de teclado por root.
- **Beta 15:** lee los grupos de Q'App desde el espacio global (aislamiento de Android 11+) y los ordena alfabéticamente.
- Se pasó a la charla de Q'App el documento de integración y los pendientes C y D.

## 2026-12-02 · GestuBernS · charla de GestuBernS
- **Betas 1 a 14:** nació GestuBernS (reemplazo de GMD).
  - Motor con root o Shizuku, editor de gestos como GMD, modos con y sin accesibilidad, tiras de borde.
  - Launchpad flotante, íconos dibujados, triple toque, importación del backup de GMD, íconos embebidos en backups.
  - "Mejor con Q'App", grupos de Q'App (importar, franja en el launchpad, acción para gestos), Acerca de con firma y logo.
- Reglas del usuario anotadas en [REGLAS.md](REGLAS.md).
