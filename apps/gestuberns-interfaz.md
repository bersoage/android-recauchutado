# GestuBernS · Especificación integral del rediseño para Claude

**Dirección vigente del 4 de diciembre de 2026.** El trabajo abarca el rediseño completo de GestuBernS (G2B) en Jetpack Compose. Revisá la temática, composición, jerarquía, densidad, estados, navegación y comportamiento de las pantallas y overlays reales. La revisión se hace pantalla por pantalla sobre una build. Un cambio de íconos por sí solo deja el trabajo incompleto.

**Código de la app:** [bersoage/GestuBernS](https://github.com/bersoage/GestuBernS), paquete `app.gestuberns`. Este repo guarda la especificación y los recursos. Leé [LEER-PRIMERO.md](../LEER-PRIMERO.md), [REGLAS.md](../REGLAS.md), [la ficha de G2B](gestuberns.md) y el [contrato con Q’App](../integracion/gestuberns-qapp.md).

## 1. Orden de referencia y reglas para interpretar las imágenes

1. Este documento define el alcance, los estados, las posiciones de los elementos y los criterios de aceptación. Si una imagen contradice una regla escrita, aplicá la regla escrita.
2. [Maqueta de vidrio ahumado aprobada](gestuberns-recursos/maqueta-aprobada.webp) define la dirección visual: fondo grafito, paneles de vidrio, amarillo y naranja de la marca, y vista previa de gestos. El alto de las tarjetas, el tamaño del logo y el brillo de los reflejos están exagerados para mostrar la dirección gráfica. La app debe usar la densidad de la referencia siguiente.
3. [Capturas de la versión compacta](gestuberns-recursos/capturas-implementacion.webp) fijan la referencia de escala y estructura en Gestos, Launchpad, Estado, Ajustes, Editar gesto y Nuevo gesto. Usalas como punto de partida y reconciliá cada pantalla con los requisitos de esta guía. La captura documenta una versión mostrada por el usuario. Confirmá el código actual antes de asumir que cada detalle ya existe.
4. [Logo original](gestuberns-recursos/logo-original.webp) fija la identidad. La mano marfil muestra dos dedos levantados y trazos de movimiento, sobre el degradé amarillo a naranja. Usá el recurso original disponible en el repo de la app para launcher y marca, y conservá el isologo. El logotipo de QuarentenApp pertenece a Q’App.
5. Nombres de acciones, grupos, cantidad de gestos, avisos, versión y estados visibles son ejemplos de las capturas. Tomá todos esos datos del runtime. Las maquetas pueden sugerir una función que haya cambiado de pantalla o nombre. Verificá los caminos reales antes de reorganizar.

## 2. Qué revisar antes de editar

- Leé rama y commits recientes de GestuBernS. Relevá qué partes del rediseño ya están implementadas y qué partes siguen pendientes. Buscá la entrada Compose desde `MainActivity`, que se verificó llamando a `GestuTheme { Root(tab) }`. Ubicá los composables por los entry points reales y por los rótulos de la interfaz. Preservá las rutas que usa la app para abrir pestañas desde notificaciones e intents.
- Armá un inventario de las cuatro pestañas, editor Básico y Avanzado, selectores, Launchpad flotante, diálogos, estados vacíos y puntos de entrada desde Android y Q’App. Ubicá las preferencias existentes antes de definir roles visuales. Reutilizá el código ya correcto y centralizá los valores repetidos donde simplifique la implementación.
- La UI consume los datos y callbacks actuales. Conservá el comportamiento de reconocimiento, ejecución, servicios, permisos, configuración, historial, respaldos y compatibilidad con datos anteriores. Los cambios a esos subsistemas requieren una tarea específica.
- Tomá como objetivo una interfaz legible, compacta y coherente. El vidrio se tiene que percibir en capas, bordes y reflejos sutiles. En la lista se priorizan reconocimiento visual de cada acción, texto y espacio útil.

## 3. Sistema visual

### 3.1 Roles para Vidrio ahumado oscuro

Valores iniciales de implementación para reproducir la referencia. Compartilos mediante el tema, de modo que cada componente use el rol que corresponde. Adaptá los equivalentes a temas existentes.

| Rol | Valor inicial | Aplicación |
| --- | --- | --- |
| Fondo principal | `#141415` | Base grafito de las cuatro pestañas y del editor |
| Variación de fondo superior | `#211E17` | Reflejo cálido difuso junto al borde alto |
| Superficie | `#222226` | Tarjetas de Gestos, bloques de Ajustes y Estado |
| Superficie elevada | `#2A292D` | Menús, selectores y cabecera destacada |
| Superficie de control | `#1B1B1E` | Buscador, chips sin seleccionar y áreas de previsualización en reposo |
| Borde de superficie | `#353438` | Delimitación fina de tarjetas y controles |
| Separador interno | `#303034` | Filas dentro de bloque y listas secundarias |
| Texto principal | `#F4EFE5` | Títulos, nombres de acciones y textos decisivos |
| Texto secundario | `#B9B4AB` | Descripción, modo, conteos y detalles |
| Texto atenuado | `#A09C94` | Apoyo visual de menor jerarquía. Revisar contraste real |
| Marca inicial y final | `#FFD308` → `#FF9F0A` | Botones principales con degradé y logo original |
| Texto sobre marca | `#211A0B` | Texto e ícono sobre amarillo |
| Selección de baja intensidad | `#3B321A` + `#F5C948` | Píldora seleccionada, íconos de movimiento, modo activo |
| Indicador operativo | `#75D39A` | Punto o ícono acompañado por estado legible |
| Aviso / error | `#F0BC66` / `#F0AAA6` | Estado detenido, permiso pendiente o error real |

### 3.2 Cómo reproducir el vidrio

- Fondo mayormente mate. Ubicá un reflejo cálido muy suave cerca de la cabecera y disminuí su intensidad al bajar. Como punto de partida, una mezcla de amarillo cálido con grafito de **3–7 %**, más visible en la parte alta y casi nula antes de la lista. Evitá aplicar saturación uniforme a toda la pantalla.
- Tarjeta de primer nivel con una capa gris humo y borde fino de aproximadamente **1 dp**. Iluminá sutilmente el borde alto, con reflejo visible más que nada en la tarjeta de último gesto, la vista previa del editor y el Launchpad flotante. Limitá sombras y brillos a superficies elevadas. Sobre fondos oscuros, asegurá separación por tono y borde.
- Confiá en color, capas y opacidad para el aspecto base. Si se incorpora desenfoque donde está disponible, acotalo y medí su rendimiento. En las versiones de Android soportadas sin ese efecto, el vidrio se lee por la superficie tonal y los bordes.
- Usá íconos de acción consistentes y compactos. Cuando haga falta un contenedor, elegí una baldosa de grafito cálido con trazo ámbar y diferenciá el símbolo de la acción del símbolo del movimiento. Los controles que ya muestran un ícono de app o acceso directo deben seguir mostrando ese recurso.
- El color de gestos activos, indicadores de dedos, navegación seleccionada y llamadas principales se deriva del acento vigente. Si existe un acento manual, Material You u otros temas, conservá su selección y usá roles equivalentes legibles. La marca original de G2B conserva su propio arte. En tema claro, usá texto oscuro, bordes discretos y selección con contraste equivalente. En OLED, usá fondo negro del modo correspondiente y preservá jerarquía de superficies.

### 3.3 Escala y forma

| Elemento | Referencia inicial |
| --- | --- |
| Dispositivo | 360–412 dp de ancho lógico. Referencia visual en FHD+, con ajuste por densidad y tamaño de fuente |
| Márgenes de pantalla / espacios | 16 dp laterales, 8 dp entre piezas cercanas, 12–16 dp entre secciones |
| Barra superior | 52–60 dp según el contenido. Título 20–22 sp. Logo de encabezado 32–36 dp |
| Texto secundario / fila | 12–14 sp / 14–16 sp semibold para títulos |
| Filas de lista | 52–60 dp de base. Permitir altura variable para texto grande o descripciones largas |
| Buscador / botones principales | 44–48 dp visuales; objetivo táctil mínimo 48 dp. Botones de 48–52 dp |
| Íconos / contenedor de acción | 18–24 dp / 36–40 dp |
| Tarjetas / controles | Radios 12–16 dp / 10–14 dp. Píldoras solo para chips, selecciones o estado breve |
| Navegación inferior | Barra compacta de aproximadamente 60–64 dp más inset. Etiqueta e ícono siempre identificables |

- Usá la fuente del sistema o la que ya tenga el producto. Mantené pesos consistentes. Reservá semibold para títulos de pantalla, filas y botones. Alineá títulos y cuerpos a una grilla clara.
- Las capturas de referencia muestran varias filas completas en Gestos. Mantené al menos unas cinco filas visibles en el dispositivo de referencia con contenido suficiente y fuente normal, según insets y tamaño de la tarjeta de último gesto. Evitá un hero alto y márgenes decorativos. Con font scale alto, priorizá lectura y desplazamiento.
- Incluí insets de status bar, navegación y teclado. La última fila debe poder entrar completa por encima de las acciones fijas. Considerá pantallas más angostas, nombres extensos y modos de navegación por gestos o por botones.

## 4. Composición por pantalla

### 4.1 Navegación y encabezados

- Conservá orden y rótulos **Gestos · Launchpad · Estado · Ajustes**. Uso: ícono y etiqueta, selección con cápsula ámbar suave, ícono de acento y texto legible. Las pestañas no seleccionadas usan grises de contraste suficiente.
- Gestos muestra símbolo original de mano, **GestuBernS** y un único subtítulo con el total real y cuántos se encuentran activados si los datos están disponibles. Las demás vistas usan encabezados de sección compactos. Editar y Nuevo usan flecha de retorno y las acciones de menú existentes.
- La navegación respeta la pestaña abierta por accesos existentes y el menú Atrás. Guardá el estado de pantalla cuando corresponda, por ejemplo búsqueda y desplazamiento al volver de un editor, sin conservar estados obsoletos del motor.

### 4.2 Gestos

Orden vertical: **encabezado → Último gesto → búsqueda → Tus gestos → lista desplazable → Nuevo gesto → navegación**.

- **Último gesto.** Tarjeta compacta. Arriba, rótulo y estado real breve. Debajo, ícono del movimiento a la izquierda, descripción de dedos y movimiento, y acción detectada si corresponde. La tarjeta se alimenta del último resultado del motor. Estado vacío con texto corto cuando todavía no hay detección. Si el servicio está apagado, mostrá ese hecho aunque Root esté disponible. Distinguí capacidad de acceso, servicio efectivo e interruptor general.
- **Buscador.** Lupa y texto **Buscar gesto o acción**. Conservá la forma en que la búsqueda existente trata la acción y los gestos. Mostrá limpiar cuando haya texto y un estado vacío claro si no hay coincidencias. Los datos filtrados deben coincidir con la consulta.
- **Fila.** Ícono de la acción, nombre en primera línea, cantidad de dedos y movimiento debajo. Usá puntos ámbar o pictograma como refuerzo visual y mantené una descripción accesible. Interruptor alineado a la derecha. Tap sobre el cuerpo abre edición; el interruptor ejecuta el cambio de estado previsto por la app y evita que el mismo tap abra edición. Indicá el estado de un gesto con su switch, independiente del estado global.
- **Nuevo gesto.** Botón de ancho útil completo, degradé de marca, texto e ícono grafito, fijo encima de navegación cuando el layout lo permita. La lista mantiene scroll y margen inferior que evite filas escondidas. Si el teclado está visible, conservá el comportamiento correcto de la búsqueda y el acceso a resultados.
- Cubrí lista vacía, búsqueda sin resultados, muchos gestos, acción sin ícono, nombres largos, motor detenido y último gesto pendiente. El ejemplo de las capturas usa datos ilustrativos.

### 4.3 Editor de gestos (Nuevo y Editar)

Orden inicial: **barra de título → control Básico/Avanzado → vista previa → campos → Guardar gesto**. Ambos flujos conservan opciones y validaciones actuales.

- **Básico / Avanzado.** Dos segmentos del mismo ancho. Predeterminado y persistencia según comportamiento actual. Cambiar la pestaña debe conservar el borrador, incluidos campos que se oculten temporalmente.
- **Vista previa.** Panel de vidrio más destacado que el resto, con retícula tenue solo aquí si aporta lectura. Dibujá puntos, trayectoria o indicación coherente con la selección. Deslizamientos usan orientación real. Pellizcar y separar se distinguen visualmente. En rotación indicá el sentido si está disponible. Toque, toque doble, triple y mantener deben tener una señal visual coherente. Representá de uno a cinco dedos sin desbordar ni simular datos inexistentes. El texto breve de dedos y movimiento, el interruptor del gesto y un resumen contextual se ubican al pie de la vista previa según la referencia.
- **Campos.** Rótulo pequeño arriba y valor principal debajo, icono o pictograma a la izquierda según corresponda, chevrón a la derecha para campos que abren selector. Básico incluye **Acción, Movimiento, Dedos y Ejecutar**. En Avanzado ubicá las posibilidades reales de acciones por aplicación, superficies en las que funciona, zonas y bordes, temporización y demás opciones disponibles. Las filas del mismo bloque usan separadores finos.
- **Dedos.** Cinco opciones de 1 a 5, en grilla lineal cuando entren. Selección ámbar y estado accesible. Si una combinación está deshabilitada por las reglas reales de reconocimiento, reflejalo de forma legible y evitá guardar un valor inválido.
- **Guardar gesto.** Ubicado al pie con insets y sin tapar campos, incluido cuando aparece teclado. Mostrá disponibilidad y error según validación existente. Una edición persiste los datos previos y los cambios reales de todas las pestañas. Conservá eliminación y demás acciones existentes desde el menú, con los flujos de confirmación vigentes.

### 4.4 Selectores y superficies secundarias del editor

- Usá misma paleta, forma y densidad en seleccionar acción, movimiento y aplicación, acciones por app, áreas y bordes y selector de lanzamiento. Títulos claros, lista desplazable, encabezado o búsqueda si existe, selección actual marcada.
- Conservá los tipos de acción y sus parámetros. Las categorías, las listas y los permisos se alimentan del código actual. Conservá los íconos cargados de apps, accesos directos, comandos y atajos previamente guardados.
- Áreas y bordes: mantené el diagrama y controles reales, mostrales selección y resumen equivalentes en ambos temas. Para superficies con muchas opciones evitá que botones o gestos del sistema tapen elementos cercanos al borde.
- Los mensajes de error, estados de carga y confirmaciones deben quedar dentro del mismo sistema de superficies. Cerrar un selector devuelve el foco y el borrador a la pantalla que lo abrió.

### 4.5 Pestaña Launchpad y edición

Orden de referencia: título y texto breve de uso si corresponde, **Launchpads existentes**, **Nuevo launchpad**, bloque de grupos de Q’App y **Carpetas** según las rutas actuales.

- Fila compacta por launchpad con ícono de grilla, nombre, indicación de ítems, dimensiones y posición si se dispone de ellas, y acción **Probar** separada. Tap de edición y tap de prueba deben conservar su destino actual.
- En edición, aplicá el tema a nombre, tamaño, posición, filas, columnas, colores, transparencia, recientes y gestión de ítems. Usá la misma jerarquía para apps, acciones, carpetas, accesos y grupos vinculados. Los nombres de grupo y carpetas deben seguir siendo legibles bajo colores personalizados.
- Bloque **Grupos de Q’App** con el estado real y las entradas existentes de importación directa o desde respaldo. Conservá textos y acciones de instalación/detección cuando Q’App no esté disponible. Grupos de Q’App se mantienen alfabéticos según [REGLAS.md](../REGLAS.md). Para ítems propios respetá preferencias y orden existente.
- Carpetas y recientes conservan su contenido, gestión y puntos de entrada. Mostrá estados vacíos pequeños y el control correspondiente.

### 4.6 Launchpad flotante

- Mostrá la capa de vidrio en la ventana del launchpad, con un tono que mantenga contraste sobre wallpapers o apps claras, oscuras y saturadas. Los bordes, sombras y translucidez deben respetar la configuración vigente y quedar acotados al contenedor visual. Conservá el manejo exterior, cierre, foco y posicionamiento que usa la app actual.
- Respetá posiciones, límites del sistema, orientación admitida, dimensiones configuradas y recorte explícito del contenido. Grilla con tamaño consistente de celdas y etiquetas de una o dos líneas donde corresponda. Carpetas, recientes, secciones, acciones y franja de Q’App se renderizan con sus datos reales.
- Revisá apertura desde un gesto, la acción **Probar**, volver atrás, carpetas, Q’App y accesos externos habilitados. Probá un launchpad vacío y otro de máxima densidad que usen los perfiles actuales.
- Conservá la accesibilidad y permisos de superposición de la app. Si un permiso falta, usar el mensaje o recorrido previsto por la app. No agregar pedidos de permisos para conseguir un efecto estético.

### 4.7 Estado

- Orden de la referencia: título y subtítulo breve, recuperación desde backup cuando corresponda según la lógica actual, interruptor principal **Gestos activados**, bloque **Estado**, último gesto y recomendaciones existentes.
- **Estado** distingue método de acceso disponible o usado (Root, Shizuku o accesibilidad según el código), servicio en ejecución y habilitación general de gestos. Usá texto inequívoco y símbolo. Mostrá opciones como **Arrancar**, **Usar accesibilidad** e **Info de la app** solo cuando correspondan en el flujo actual.
- Mostrá permiso faltante, servicio apagado, transición al iniciar y error accionable como estados distintos. El resumen de **Último gesto** debe ser coherente con Gestos. Conservá accesos a ajustes del sistema y avisos de HyperOS cuando sean aplicables.
- La recomendación de Q’App conserva sus condiciones y acción de ocultar o recuperar desde Ajustes según el comportamiento vigente. El contenido de recuperación de backup conserva accesos y datos.

### 4.8 Ajustes y Acerca de

- **Apariencia** primero según la referencia. Modos existentes: respetá el actual catálogo, incluyendo el tema **Vidrio ahumado** donde esté disponible, el comportamiento **Según el sistema** y la selección de variante oscura. Presentá opciones como chips legibles con selección marcada. Mantené color personalizado, acentos y Material You cuando existan y respetá preferencias previas.
- Ajustes de gestos, motor, respaldo, importación, actualizaciones y demás bloques existentes usan títulos claros y separadores. Conservá el rango, unidad, valor y comportamiento de sliders, switches y selectores. Los resúmenes explican la opción cuando agregan información.
- **Acerca de** usa marca original, nombre y versión real. Firma según [REGLAS.md](../REGLAS.md): **Creada por Bernardo Soage** y **Corrientes, Argentina · 2026**, texto a la izquierda e ícono grande a la derecha. Conservá accesos existentes y la referencia a Q’App. Revisá que el texto largo se reacomode sin tapar el ícono.
- El estado de tema y preferencia de acento se mantiene al reiniciar y sigue las reglas actuales de la app. Si se agrega una migración visual indispensable, documentá el caso y comprobá configuración de una versión anterior.

## 5. Revisión de comportamiento, accesibilidad y compatibilidad

| Caso | Qué comprobar |
| --- | --- |
| Gestos existentes y nuevos | Buscar, abrir, activar/desactivar, editar y guardar acciones ya configuradas. Crear uno nuevo y confirmar que aparece y se ejecuta según permisos y método disponibles. |
| Básico y Avanzado | Cambiar pestaña preserva borrador. Movimiento y dedos actualizan la vista previa. Cancelación, validación y guardado mantienen la semántica anterior. |
| Motor | Ejecutando, detenido, iniciando, sin permiso y sin último gesto. Contrastar estado de Gestos con Estado. Validar modos de servicio que el dispositivo permita. |
| Launchpad | Crear, editar y probar. Verificar apps, carpetas, recientes, acciones, escala, transparencia y lectura sobre distintas apps. |
| Q’App | Con y sin instalación. Importar desde los métodos disponibles, abrir grupo desde gesto y launchpad, verificar orden alfabético y apariencia de íconos compartidos. |
| Temas | Vidrio ahumado, Claro y otras preferencias que ya existan. Cambiar tema/acento y reiniciar. Verificar controles activos, deshabilitados y texto sobre fondo. |
| Interacción | Touch targets de 48 dp, lectura de TalkBack con acción y estado, foco visible, fuente ampliada, teclado, nombres largos e insets. |
| Android | Probar al menos en un entorno reproducible con los permisos que estén disponibles. Revisar comportamiento visual en versión baja soportada y, si se tiene acceso, en Xiaomi/HyperOS con la configuración habitual del usuario. |
| Regresiones | Restaurar datos existentes, abrir pestañas desde notificaciones e intents, comprobar accesibilidad, permisos y respaldos según los flujos actuales. |

## 6. Entrega que se revisa

1. Implementá por etapas en este orden: **tema y componentes → Gestos → editor y selectores → Launchpad y overlay → Estado → Ajustes y Acerca de → revisión integral**. Al cierre de cada etapa compará la pantalla con estas reglas, revisando layout, densidad, estilos y estados reales.
2. Corré los comandos de build y tests que correspondan al entorno. El README actual documenta `gradle :app:testReleaseUnitTest :app:assembleRelease`. Si el checkout trae wrapper y la infraestructura del repo lo usa, preferilo. Declarar qué pruebas se ejecutaron, resultado y qué depende de un dispositivo o permiso todavía no disponible.
3. Adjuntá capturas de una build real con **Gestos**, **Launchpad**, **Estado**, **Ajustes**, **Editor Básico**, **Editor Avanzado**, **Acerca de** y **Launchpad flotante** sobre otra app. Mostrá Gestos con motor operativo o detenido según el caso comprobado, y el editor con al menos un deslizamiento y un pellizco. Mostrá el tema claro y oscuro en alguna pantalla representativa.
4. En la descripción del cambio, enumerá por pantalla lo que cambió y lo que ya estaba implementado. Vinculá las capturas con cada requisito y listá cualquier diferencia deliberada, incluido cualquier efecto visual que haya requerido una alternativa compatible. Identificá como pendientes los casos no ejecutados. Las capturas que abren esta guía son referencias, no evidencia de implementación.
5. Criterios para aceptar: marca original visible, amarillo/naranja aplicado con jerarquía, vidrio perceptible con buen contraste, densidad compacta, datos reales, editor y launchpad funcionales, navegación coherente, integración intacta y evidencias de toda la UI. Actualizá bitácora, ficha o pendientes según se haya documentado, implementado o probado. Seguí el flujo de ramas y publicación ya definido en el repo de GestuBernS. El trabajo de esta guía no publica una beta por sí mismo.
