# QuarentenApp · Especificación del rediseño pastel

**Decisión vigente del 4 de diciembre de 2026.** Esta guía reemplaza la propuesta anterior de fondo ciruela con reflejos intensos, marca multicolor con microbio e íconos escarchados por grupo. Implementá la interfaz completa. La entrega incluye temas, componentes, composición, arte de marca, estados y panel flotante en sus puntos de entrada habituales.

## Referencias aprobadas

**[Abrí los archivos visuales directamente en este repositorio](qarentenapp-recursos/README.md).** El índice tiene las maquetas, los dos isologos, los dos íconos de inicio y muestras individuales de los íconos pastel.

1. [Grupos en claro y oscuro con el encabezado de motor](https://chatgpt.com/library?file_id=libfile_0266ef1285508191b3a141390d9ab30e&account_id=personal). Referencia principal de composición y jerarquía.
2. [Indicadores con llama y copo](https://chatgpt.com/library?file_id=libfile_97713967108081919127688ae36434d4&account_id=personal). Referencia de los estados. El orden de ejemplo allí cede ante el orden alfabético.
3. [Q escarchada clara y oscura](https://chatgpt.com/library?file_id=libfile_36c133a0b83081919a07b2df4e51e3bd&account_id=personal) e [isologos Q’app y QuarentenApp](https://chatgpt.com/library?file_id=libfile_ceb6a30eb8dc81918c7a17a1b929bc59&account_id=personal).
4. [Ondas de la Q en la app](https://chatgpt.com/library?file_id=libfile_28ecc818744881919de7455c59fb3cef&account_id=personal). El número de versión de la imagen es ilustrativo.
5. [Densidad del rediseño de GestuBernS](https://chatgpt.com/library?file_id=libfile_a5ed4ab87dac8191a622c9b34283e1dc&account_id=personal). Usá como referencia la proporción de encabezados, filas, márgenes y controles.

Los enlaces son referencias visuales que pueden requerir acceso desde ChatGPT. La especificación que sigue define la implementación con independencia de las imágenes. Los colores y medidas numéricos son valores iniciales elegidos para reproducir la maqueta de forma consistente. Las cantidades y nombres de grupos visibles son ejemplos. Mostrá siempre datos reales de la app.

## Sistema de color

| Uso | Claro pastel | Oscuro pastel |
| --- | --- | --- |
| Fondo general | `#F8F4FC` | `#1E1928` |
| Barra superior | `#F1E9FA` | `#292334` |
| Tarjeta y fila | `#F7F1FB` | `#302A3D` |
| Buscador y control neutro | `#ECE3F5` | `#383143` |
| Borde | `#DED0EC` | `#4C425B` |
| Texto principal | `#2C173B` | `#F7F2FC` |
| Texto secundario | `#5B4A64` | `#C9BED5` |
| Acción principal y selección | `#CDB4F7` | `#CCB7F6` |
| Texto sobre acción principal | `#261534` | `#261534` |
| Congelada, fondo / texto y copo | `#DFEBFC` / `#235C87` | `#2D435A` / `#B0DEFF` |
| Descongelada, fondo / texto y llama | `#FCE8D1` / `#7A410A` | `#4D3828` / `#FFD292` |
| Motor activo, indicador | `#267953` | `#78D9A0` |
| Motor inactivo, indicador | `#985214` | `#FFC171` |

Aplicá estos roles desde el tema de Compose y reutilizalos en pantallas y componentes. Ofrecé Claro pastel, Oscuro pastel y la opción de seguir el sistema donde se elige el tema. Integrá las preferencias existentes de apariencia. Conservá contraste de texto y estado en ambos temas.

## Escala, tipografía y formas

- Diseñá en **dp y sp**. Referencia de revisión: Android FHD+ de 1080 px de ancho, con ancho lógico aproximado de 393 dp; también probá 360 dp y fuente ampliada.
- Márgenes de pantalla **16 dp**. Separación estándar **8 dp**, separaciones de sección **12–16 dp**. Barra superior **56–64 dp**, con zona táctil del menú de **48 dp**. Encabezados de pantalla **22 sp semibold**, títulos de filas **15–16 sp semibold**, texto secundario **12–14 sp**.
- Filas de base **52–56 dp** con crecimiento cuando hay texto ampliado, un título o estados que ocupan más líneas. Íconos de grupo **32–36 dp**, a la izquierda; texto alineado a la izquierda, chevrón a la derecha. Radio **12–14 dp**, borde fino aproximado de **1 dp** y relieve suave limitado a los íconos.
- Buscador **44–48 dp** con lupa, claro y compacto. Filtros con pastilla visual **32–36 dp** y objetivo táctil de **48 dp**. **Nuevo grupo** de **48 dp** de alto, radio **14–16 dp**, alineado a los márgenes. Respetá las áreas seguras del sistema y el teclado.
- La maqueta enfocada en los estados muestra tres filas para ilustrarlos. Mantené la densidad acordada para que, con datos disponibles y tamaño de letra normal, entren aproximadamente cinco o seis filas en una pantalla alta sin esconder búsqueda o acción principal.

## Marca y ondas

Usá los [tres PNG transparentes y las capas adaptativas del launcher](qarentenapp-recursos/README.md#png-para-integrar-en-android) como recursos de implementación.

- **Símbolo.** Q formada por una cinta de cristal lavanda, ligeramente asimétrica, con facetas azul hielo en el arco superior y una cola inferior derecha curva. En el centro hay una baldosa azul con cuatro cuadrados marfil que representa una app en cuarentena. Un copo celeste pequeño queda integrado al arco superior derecho. Usá la geometría elegida en la referencia.
- **Ícono de inicio.** Versiones sobre baldosa lavanda clara y ciruela. Usá capas para el ícono adaptativo con la Q, el copo y la cola dentro de la zona segura. Revisá máscaras Android y lectura a escala de launcher.
- **Marca corta.** En Grupos, Q escarchada de **32–36 dp** a la izquierda de **Q’app** en texto legible. La versión corta dibujada con apostrofe lavanda y `app` azul hielo sirve como recurso de marca.
- **Marca completa.** **QuarentenApp**, con la **u** después de la Q, `uarenten` en lavanda y `App` en azul hielo. La Q gráfica hace de primera letra. Mostrala en **Ajustes y Acerca de**, centrada o alineada al contenido según la tarjeta, como referencia de **210–240 dp** de ancho máximo y proporciones intactas.
- **Onda de Grupos.** Partí de la cola de la Q. Dibujá dos curvas suaves superpuestas, recortadas al encabezado de sección. Como guía, empiezan disipadas a partir de la mitad del ancho y suben hacia la esquina derecha. Huella aproximada **140–170 × 28–36 dp**. En claro usá `#C1A1F0` y `#E4DAFA`; en oscuro `#A894D2` y `#C1DFFF`. Opacidad inicial **15–22 %**, con desvanecido hacia el título y el buscador. Hacé que el recurso sea decorativo y se adapte al ancho sin invadir texto.
- **Onda de marca.** Repetí la curva en la esquina inferior derecha de la tarjeta que aloja el isologo en Ajustes y en la tarjeta de marca o créditos de Acerca de. Como guía, hasta un **65 % del ancho** de la tarjeta, opacidad máxima de **24 %**. Filas, chips y panel flotante usan superficies lisas.

## Grupos y estado de acceso

1. Barra superior de dos líneas con Q escarchada, **Q’app** y estado debajo; menú a la derecha. Si el acceso que Q’app está usando funciona, mostrale al usuario un punto verde y **Motor activo · Root** o **Motor activo · Shizuku**. Si ninguno está operativo, punto ámbar y **Motor inactivo**. Durante comprobación inicial mostrale **Comprobando acceso** con indicador neutro si el estado aún es desconocido. Si ambos están disponibles, mostrale el que realmente usa la operación. Cambiar de tema nunca cambia el texto. Actualizalo al obtener o perder permiso y al volver a la app. Alimentá ese indicador con el estado real de la capa de acceso de Q’app.
2. Orden vertical: barra de marca, título **Grupos** con onda, buscador, filtros, lista desplazable, acción **Nuevo grupo**. Mantené los filtros y las acciones existentes disponibles. Grupos en orden alfabético en todos los puntos de entrada según [REGLAS.md](../REGLAS.md).
3. Ícono pastel de grupo: cuadrado redondeado con relieve suave, glifo blanco o marfil y color propio configurado por el usuario. Referencias de tono: celeste `#A9C5F5`, menta `#A5D9BE`, durazno `#F5BCA9`, lavanda `#C6ADF0`. El color del rubro identifica al grupo. Conservá el selector de íconos, las claves existentes y los casos en que se eligió el ícono de una app.
4. Debajo del nombre van los contadores con texto y símbolo. **Copo celeste para congeladas. Llama ámbar para descongeladas.** En mixtos, dos contadores y lectura clara de ambos estados, por ejemplo **2 descongeladas · 1 congelada**. Mostrá solo el contador pertinente si todas están en un mismo estado. Para grupos vacíos, **Sin apps**. Usá singular/plural correcto y permití que los contadores pasen de línea en ancho reducido. La lista y el panel usan el resultado real de la operación, incluidos errores o estados sin confirmar, sin mostrar éxito anticipado.

## Panel flotante

- Aplicá la misma paleta elegida por el usuario dentro de un panel compacto, con margen externo de **16–24 dp**, forma redondeada de **18–20 dp**, cabecera con icono de grupo y cierre con objetivo táctil de **48 dp**. Encabezado con nombre y contadores. Conservá el desplazamiento para grupos largos y las acciones alcanzables.
- En cada fila, ícono original de la app, nombre y etiqueta **Congelada** con copo o **Descongelada** con llama. Debajo, **Congelar todas** como acción destacada en azul hielo y **Descongelar todas** de borde ligero con llama ámbar. Conservá permisos, bloqueo por grupo y los mecanismos existentes de actualización de estados.
- En `PopupActivity`, limitá superficie, opacidad y cualquier tratamiento de vidrio a la forma del panel. El área exterior de la ventana debe quedar transparente, sin capa de oscurecimiento (`dimAmount = 0` o equivalente), filtro de color ni desenfoque global. Abrí el panel sobre fondos de colores distintos y confirmá que color, brillo y nitidez de la pantalla visible por fuera se conservan. Verificá entrada desde la app, widgets, accesos directos y GestuBernS.

## Ajustes, Acerca de y consistencia con las demás pantallas

- **Ajustes:** barra compacta y tarjeta con isologo completo y onda discreta. Mostrá las opciones reales con filas compactas. Aplicá el mismo tema al selector de apariencia, creación y edición de grupo, selección de apps, filtros, estados vacíos, diálogos, confirmaciones y protección por grupo.
- **Acerca de:** título, isologo completo y tarjeta legible con la versión real, **Creada por Bernardo Soage** y **Corrientes, Argentina · 2026** a la izquierda. Ícono grande a la derecha, referencia **56–64 dp**. La onda va dentro del borde inferior derecho, separada de los créditos.
- Preservá las funciones actuales, data previa y formato de backup. El [contrato de integración con GestuBernS](../integracion/gestuberns-qapp.md) sigue vigente. Conservá rutas y exportación de actividades, identificadores, claves de catálogo, orden de grupos y semántica de colores que usan widgets o la otra app. Si se extiende el dibujo de los íconos a superficies compartidas, verificá ambas apps.

## Implementación y aceptación

1. Integrá los roles claro/oscuro, las medidas y los componentes comunes. Verificá cambio de tema y restauración de preferencias.
2. Integrá símbolo, recursos completos de marca y ondas. Probá máscara y escala del ícono Android. Si falta un recurso original, localizá el archivo aprobado o dejá explícito cuál falta antes de declarar completo el cambio.
3. Implementá las composiciones de Grupos, Ajustes, Acerca de y panel flotante, más la adaptación visual de los flujos asociados. Usá el repositorio de [QuarentenApp](https://github.com/bersoage/QarentenApp) para el cambio de código.
4. Validá Root activo, Shizuku activo, pérdida o rechazo de permiso y estado inactivo, en claro y oscuro. Probá grupo vacío, totalmente congelado, totalmente descongelado, mixto, nombre largo y tamaño de fuente ampliado. Probá congelar y descongelar, buscar, filtrar, editar, proteger y abrir desde GestuBernS.
5. Verificá lectura de estados por TalkBack, contraste y objetivos táctiles. Corré compilación y pruebas existentes. Revisá sobre un dispositivo o emulador Android, con Root o Shizuku en un equipo donde estén disponibles para las pruebas reales.
6. Adjuntá capturas de **Grupos claro y oscuro**, **panel flotante sobre un fondo reconocible**, **Ajustes y Acerca de**. Compará jerarquía, densidad, color, ondas, marca y comportamiento con esta guía. La entrega se considera completa cuando se verifican estas pantallas y sus estados, además de los íconos.
