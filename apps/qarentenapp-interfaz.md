# QuarentenApp · Rediseño de interfaz

Propuesta aprobada el 4 de diciembre de 2026 para una primera prueba en Android. La [maqueta aprobada](https://chatgpt.com/library?file_id=libfile_2d3964867b4881918e8bcff4a610be61&account_id=personal) muestra Grupos, el panel flotante y Ajustes. Las apps, grupos y cantidades de la maqueta son ejemplos. La interfaz toma la densidad visual del rediseño de GestuBernS como referencia.

## Estilo y escala

- Fondo grafito con un matiz ciruela tenue y tarjetas de vidrio ahumado con bordes finos. Concentrá el color en el isologo, los íconos y las acciones principales.
- Usá íconos de grupo de cristal multicolor con siluetas reconocibles. Aplicá la escarcha según el estado real del grupo. Mantené las claves del catálogo, los colores configurados y los íconos de apps que el usuario eligió como imagen de grupo.
- Reservá el cian para congelar y el ámbar para las apps activas. Usá el degradé violeta a fucsia en **Nuevo grupo**. Acompañá el color de estado con texto.
- En Compose, tomá como punto de partida márgenes de 16 dp, separación de 8 dp, filas de 48–54 dp, etiquetas de 14–16 sp e íconos de grupo de 28–32 dp. Mantené áreas táctiles de al menos 48 dp y permití que las filas crezcan con la fuente del sistema. Probá en un equipo FHD+ de 1080 px de ancho y usá dp y sp para que la escala se adapte.

## Pantallas

1. **Grupos.** Encabezado compacto con el símbolo Q y el nombre corto **Q’App**. Buscador y filtro **Con apps activas** cerca de la lista. Grupos en orden alfabético, con ícono, nombre y estado real. La maqueta muestra seis filas visibles como referencia de densidad. Mantené **Nuevo grupo** al alcance y la lista desplazable.
2. **Panel flotante.** Encabezado compacto con el nombre, el ícono y los contadores del grupo. Filas con el estado de cada app y acciones **Congelar todas** y **Descongelar todas**. Aplicá el color y el efecto de vidrio dentro del contorno del panel. La ventana debe dejar que el escritorio o la app de fondo mantenga su color, brillo y nitidez. En `PopupActivity`, usá un fondo de ventana transparente y desactivá cualquier oscurecimiento, filtro o desenfoque aplicado fuera del panel. Verificá este comportamiento también al abrirlo desde widgets, accesos directos y GestuBernS.
3. **Ajustes y Acerca de.** Usá el isologo completo **QuarentenApp**, con la **u**, la Q multicolor con microbio verde y **App** escarchado. En Acerca de, ubicá el ícono grande a la derecha y la versión real y los créditos a la izquierda. Conservá **Creada por Bernardo Soage** y **Corrientes, Argentina · 2026**.
4. **Ícono de inicio.** Usá la Q multicolor con el microbio verde y un toque de escarcha sobre fondo ciruela oscuro. Prepará las capas del ícono adaptativo para que el sistema pueda aplicar sus distintas máscaras sin cortar la cola de la Q.

## Primera prueba

- Aplicá el tema y la escala a Grupos, al panel flotante y a Ajustes y Acerca de. Reutilizá las pantallas, estados y acciones existentes. La [integración con GestuBernS](../integracion/gestuberns-qapp.md) sigue siendo la referencia para las claves de grupos, los accesos y los iconos compartidos.
- Revisá grupos totalmente congelados, mixtos y activos. Probá búsqueda, filtros, acciones por grupo, protección y accesos desde GestuBernS. Comprobá el panel sobre fondos claros y oscuros y verificá que la pantalla exterior al panel conserve su aspecto al abrirlo y cerrarlo.
- Probá la legibilidad con la fuente del sistema ampliada y revisá cuántas filas quedan visibles en el equipo de referencia. Usá la [maqueta de marca en Ajustes y Acerca de](https://chatgpt.com/library?file_id=libfile_8cbdde4b1cc48191a5c91344f51b45fd&account_id=personal) y el [ícono de inicio](https://chatgpt.com/library?file_id=libfile_37d298c803b88191ba12164cd3b284b2&account_id=personal) como referencias visuales para los recursos finales.
