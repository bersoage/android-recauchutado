# FlareBelt: todo lo que dijo Ber, desde el arranque

Mensajes textuales de Ber en la charla de GestuBernS que hizo FlareBelt (del 4 al 6 de diciembre de 2026, betas 1 a 26).
Sirve para que una sesión nueva entienda cómo piensa y pide Ber, no solo lo que quedó decidido (eso está en
`apps/flarebelt.md`, `BITACORA.md` y los docs del repo de FlareBelt, que mandan). Horas en UTC.
Los "dale", "hacelo" y similares son la confirmación de la propuesta anterior de Claude.


## 2026-12-04

- `22:25` Podés ver FlareBelt en github?
- `22:27` sí, sumalo a android-recauchutado
- `22:30` Cómo doy permisosm
- `22:32` Ahora?
- `22:34` es para android tv y se los reproduce en justanotherplayer
- `22:36` pendrive y red, sin TMDB, charla nueva. Antes de proponer nada, leé los docs del proyecto en FlareBelt/: CLAUDE.md primero, después REQUISITOS.md, UI.md, ARQUITECTURA.md, NOVA-REFERENCIA.md y PENDIENTES.md. Ahí está todo lo definido. Respuestas:
  1) Videos: (a) y (b). En la TV o en un USB, y sobre todo en una carpeta compartida de mi PC por SMB. Nada de Jellyfin, Plex ni DLNA.
  2) Carátulas: (a) TMDb. Yo saco la clave.
  3) Lo que sí ya está definido: la sincronización es con Simkl (no Trakt), y JustAnotherPlayer ya devuelve end_by, position y duration (API de MX Player, en PlayerActivity.finish()).
  Armá la propuesta de la beta 1 siguiendo el orden de trabajo de CLAUDE.md. No programes hasta que diga "hacelo".
- `22:39` *(subió FlareBelt-docs.zip, los docs del repo)*
- `22:41` 1 si, 2ok 3 ok 4.11 5. Siempre
- `22:41` 3 paso por paso
- `22:42` Hacelo
- `22:53` ya puse los secrets podes comprobarlo
- `22:59` ya hice todo
- `23:05` ya instalo correctamente pero solo puedo navegar con el contrrol remoto en e menu lateral.. no puedo hacer nada a la derecha
- `23:05` dale
- `23:11` anda todo
- `23:12` hacelo
- `23:12` *(cortó la respuesta)*
- `23:12` windows samba usb y memoria local de la tv
- `23:13` *(cortó la respuesta)*
- `23:13` igual siempre lee los docs por que estan re completos
- `23:47` la beta 2 no actualiza a 3 che
- `23:52` no me gusta  tu manera de ver carpetas compartidas de windows. fijate como lo hace novaplayer ip o nombre de pc. usuario contraseña y escanea las carpetas compartidas y ahi uno ve todas, elije la que quiere y le da explorar carpetas internas moviendose por ellas o indexar esa carpeta raiz o alguna interna
- `23:53` gacelo

## 2026-12-05

- `01:03` solo esta habilitado para escribir el renglon
- `01:03` de contraeñas
- `01:04` cuando voy desde el panel lateral va directo a contraseña y no sube a los otros renglones solo contraseña
- `01:05` dale
- `01:12` no anda, me deja escribir pero al pasar a la contraseña se enciman lso renglones igual escribi y al darle enter sale y no da error ni niun cartel de nada
- `01:13` dale
- `01:28` Ahora dinindexa pero al querer agregar una segunda carpeta me obliga a poner otra vez la IP el usuario y contraseña
- `01:30` No es mejor agregar PC en red y PC ya  agregadas
- `01:31` Dale con extra
- `19:42` Anda bien el.ultiml cambio pero hay un comportamiento muy molesto al hacer click en el dial a lamizquierda vuelve al panel lateral y no al botón que está a la izquierda. Creo que para volver al panel lateral debería ser con el botón volver estando en el primer nivel de pantalla
- `19:46` Espera razonemos. En algún momento la app vamos a poner por ejemplo series (nivel 1) después los anillos del poder (nivel 2) temporada 3 (nivel 3) capitulo 4 con toda su info y menús de reproducción (nivel 4) el botón volver tiene que ir a los niveles anteriores no directamente al menú lateral (nivel 0) . El tema es que botón izquierdo también servía para saltar del capítulo 4 al menú. Lo ideal es que izquierdo si haga eso pero primero pasando por todos los botones que tiene antes. No directamente
- `19:46` De más está decir que la misma regla es para arriba abajo y derecha
- `19:46` Ahora sí
- `20:21` *(captura)*
- `20:21` Dale

## 2026-12-06

- `01:16` ra cosa indeppendienteente que ande o no el actualizador. al hacer click en buscar actualizacion vuelve a la pantalla inicial en ves de esperar una respuesta ahi mismo
- `01:17` hay que arreglar en todos.per espera a ver si veo otyra cosa
- `01:21` no encontre nada, lo que si veo todo muy gigante como exagerado, pero funcionar parece que bien, el boton ATRAS no me dio bola nomas, despues vas a tener que diferenciar entre lso video sindexados caules son peliculas y series y cuales no estan en ningna base de datos, como video sd emi perro los personales (videos no clasificados)
- `01:22` lo de la ui gigante por ejemplo ahora hace que la palabra settings abajo del lateral este cortada
- `01:22` dale
- `01:34` muy lindo nada que decir
- `01:35` si la aplicacion se vende y+ miles de usuarios usan a misma cuenta tmd no seria un problema?
- `01:36` como hace nova?
- `01:39` si es codigo abierto por que esas cosas que no te fuuncionan las copias directamente de ellos en vez de hacerlas vos desde cero
- `01:39` que formato le doy a TMDB_API_KEY
- `01:41` *(captura)*
- `01:42` *(captura)*
- `01:42` *(captura)*
- `01:45` *(captura)*
- `01:46` solo la corta pego
- `01:46` listo
- `01:47` te muestro como ve nova si tiene ambas versiones (yo bajo 4k y 1080p veo 4k pero guardo 1080p despue s0borro.
- `02:05` *(subió FlareBelt-docs_2.zip y pegó el documento "Charla del 5 dic 2026: ficha de NOVA → decisiones para FlareBelt"; está en docs/charlas/2026-12-05-ficha-nova.md del repo de FlareBelt y las decisiones en docs/REQUISITOS.md §13)*
- `02:30` celo
- `02:35` dale
- `03:03` la 10 no ve la 11 online otrra vez engo que actuaizar con usb
- `03:06` dice 150 videos esperando reconocer en tmdb . ademas queda indexcando e desktop
- `03:08` 1 me gustaria que sean procesos paralelos. 2do habria que ver la opcion de poder ppausar o cancelar la indexacion en caso de que sean millones de archivos hay discos muy grandes , luego que siga donde quedo
- `03:09` ahora estamos en mi pc, no te ayudaria instalar cosas locales?
- `03:10` si que quede pausada y si ce cerro la app  que avide al abrir hay una indexacion pausada, quiere s seguui o mas tarde
- `03:10` instala todo lo que necesites en mi pc
- `03:14` *(pegó la salida de `winget install --id Google.PlatformTools -e` en su PC: bajó Platform-Tools 37.0.3 pero "Failed to extract the contents of the archive")*
- `03:17` ya esta todo
- `03:19` fiajte si esta
- `03:20` no entendiç
- `03:22` cual es la diferencia de la de la web y 0la de store y por que son distintas
- `03:23` y ahora?
- `03:25` ahora?
- `03:25` hacelo
- `04:08` ece que anda bien. no me gusta que las pelis se habrane una ventana flotante pero creo que es por que no existe el nivel 2 aun. 
  
  lo que si hay que hacer igual que en nova la posibilidad de cambiar y buscar la peli o la serio si es que tmdb se equivo co
- `04:09` hacelo
- `05:05` andub bien. en el archivo pone una tercera linea que diga la direccion carpeta completa //pc/C/torrenst/peli/... etc
- `05:05` hace todo lo pendienghte ya
- `05:24` anda bien que falta
- `05:25` como vamos a tener no vistas si aun no tenemos simlk
- `05:26` havelo
- `05:35` anda pero cuando cliqueo un filtro el foco buelve a inicio en lalateral
- `05:35` hacelo pero no solo esio segui con just tambein
- `05:36` *(cortó la respuesta)*
- `05:36` acordate que just ya anda con nova
- `05:52` voy co lo qu eencuentro reproducir no se que version estoy reproducionecdo si la de 1090P o la de 4k
- `05:52` al salir de la reporduccion anda bien 16% vista
- `05:52` pero el foco vuelve al inicio lateral
- `05:54` me gust aque el porcentaje reproducido se comparta con ambas versiones... no lo cambies
- `05:55` la info del video es mas que 4k . tambien si es hdr si es dolby vision y caracteristicas de audio
- `05:57` en las series.. el capitulo es un nivell mas no te olvides
- `05:59` si estooy dentro de una serie no importa el nivel y vuelvo a la teral y clickeo serie debe mostrarme nuevamente el nivel 1
- `05:59` hacelo todo
- `06:14` 17 preguntar cada vez reproductor no funciona
- `06:16` cuando pongo preguntar con que reproductor no pregunta va derechi a just
- `06:17` no esta leyendo bien los idiomas de los subtitulos
- `06:19` cuandi hay mas de un archivo  vamos a poner un boton en el encabezado de la imagen el boton dira 4k 1080p 720p y recien al hacer click ahi abaj tod ese espacio sera para los datos tecnicos los stubtitulos un cuadro aparte en cvolumnas no uno al lado del otro
- `06:20` mas alla de que al hacer click en la version del archivo muestre el primero, el unico, o el mejor ya debe estar seleccionado
- `06:20` hacelo
- `07:01` 1. si 2. no solo algunos (fijate en nova como lo hace) 3. si 4. despues de pausar me muestra lo que indexo pero me lo marca como dfesconectada 5.si
- `07:02` en todo caso si eso lo hace para poder terminar mas rapido la indexacion al darle rerpoducir podria comprbar si realmente etsa desconectada o no
- `07:03` las pista de audio andan bien pero las de subtitulos no muestra todos los diciomas
- `07:04` dale
- `07:15` cuando esta indexando agregando pelis nuevas a la base de peli esa accion de agregar lleva el foco al inicio  del lateral
- `07:16` *(cortó la respuesta)*
- `07:16` hay  muchas cosas que llevan al mismo foco. busca todas
- `07:18` en la serie  cuando ordeno pongo fecha de estreno debe tomar la fecha de estreno del ultimo capitulo. si son 5 debe tomar el 5to como el mas nuevo y ordenar las series tomando en cuenta ese ultimo
- `07:19` metel oen la beta 21. una serie que se estreno en 2024 pero que su ultimo capitulo fue ayer no puede quedar ordenada en 2024
- `07:32` en los subtitlos las columnas de formato y nombre no hace falta mejor utiliza esas 3 copulnas para que la lista de idiomas no sea tan larga
- `07:34` 1, bien 2. bien  3. muy bien hacelo y ya segui con el siguiente punto tambien
- `07:54` si hacelo
- `08:12` *(captura)*
- `08:13` *(captura)*
- `08:14` *(pegó el client_id de Simkl; es público y está en app/build.gradle.kts)*
- `08:26` loguee con simlki pero a travez de un pin creo que reconocio mi cuenta, la reconocio por el androd tv o todos usaran mi cuenta personal.. no ponen su usuario y contraseñas propio?
- `08:36` falta, marcar temporada como vista
- `08:37` tambien si marco como visto el ultimo me ofresta opner visto todos los anteriores
- `08:37` tambien algo que esta visto poder  ponerlo como no visto
- `08:38` en las series podes ordenar por temporada (cronologicamente o por capitulo el mas nuevo primero
- `08:39` hacelo
- `21:07` Instalame esto: https://github.com/Graphify-Labs/graphify
- `21:08` Busca como ayudarme a gastar menos tokens con eso
- `21:36` hace todo y fijate antes de seguir avanzando que falla con la parte local en mi pc: tal vez en ves de C: usar D:
- `21:36` *(cortó la respuesta)*
- `21:37` espera. la solucion entonces e una sesion nueva? pone todo en el repo y que la sesion nueva aprenda de ahi
- `21:38` me te todo desde que arrancamos flarebelt y le damos su propia sesion
