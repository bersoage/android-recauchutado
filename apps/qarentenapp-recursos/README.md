# Recursos visuales de QuarentenApp

Usá estos archivos junto con la [especificación vigente](../qarentenapp-interfaz.md). El repositorio incluye las imágenes para consultarlas directamente.

## PNG para integrar en Android

| Archivo | Uso |
| --- | --- |
| [q-escarchada.png](q-escarchada.png) | Q sola con alfa para el encabezado. |
| [qapp.png](qapp.png) | Isologo corto con alfa. |
| [quarentenapp.png](quarentenapp.png) | Isologo completo con alfa para Ajustes y Acerca de. |
| [launcher-foreground.png](launcher-foreground.png) | Capa frontal a color con alfa. |
| [launcher-background.png](launcher-background.png) | Capa de fondo ciruela opaca, a sangre. |
| [launcher-monochrome.png](launcher-monochrome.png) | Máscara blanca con alfa para el ícono temático. |

Los tres isologos se comprobaron sobre fondo claro y oscuro. Las tres capas del launcher tienen un lienzo de 432 × 432 px, equivalente a 108 × 108 dp en xxxhdpi. El arte frontal queda centrado dentro de la zona segura circular de 66 dp. Conservá el lienzo completo al importar las capas y dejá que Android aplique la máscara de forma. La máscara monocroma usa el canal alfa para que el sistema aplique su propio color.

Guardá las capas con nombres Android en `drawable-xxxhdpi` y referencialas desde el recurso `adaptive-icon` existente. Usá `background` y `foreground` en la variante adaptativa y agregá `monochrome` en la variante para API 33 o posterior. Revisá también el fallback previo a API 26 si el proyecto lo conserva. La integración y prueba en un launcher Android se hacen en el repo de la app.

## Maquetas y referencias visuales

| Archivo | Uso |
| --- | --- |
| [grupos-claro-oscuro.webp](grupos-claro-oscuro.webp) | Grupos en pastel claro y oscuro, encabezado y estado del motor. |
| [ondas-y-acerca-de.webp](ondas-y-acerca-de.webp) | Colocación e intensidad de las ondas. La versión impresa es ilustrativa. |
| [estados-copo-llama.webp](estados-copo-llama.webp) | Copo celeste y llama ámbar. Mostrar los grupos en orden alfabético real. |
| [panel-flotante-referencia.webp](panel-flotante-referencia.webp) | Referencia de tamaño y alcance del panel. Aplicar la paleta y los estados vigentes; el exterior conserva color, brillo y nitidez. |
| [marca-completa.webp](marca-completa.webp) | Isologo QuarentenApp para Ajustes y Acerca de. |
| [marca-corta.webp](marca-corta.webp) | Isologo Q’app para encabezados y superficies compactas. |
| [icono-inicio-claro.webp](icono-inicio-claro.webp) | Ícono de inicio sobre lavanda clara. |
| [icono-inicio-oscuro.webp](icono-inicio-oscuro.webp) | Ícono de inicio sobre ciruela oscura. |
| [iconos-pastel-referencia.webp](iconos-pastel-referencia.webp) | Muestras del lenguaje pastel elegido en ambos temas. |
| [grupo-bancos.webp](grupo-bancos.webp) | Muestra individual de Bancos. |
| [grupo-compras.webp](grupo-compras.webp) | Muestra individual de Compras. |
| [grupo-sociales.webp](grupo-sociales.webp) | Muestra individual de Sociales. |
| [grupo-trabajo.webp](grupo-trabajo.webp) | Muestra individual de Trabajo. |

Los cuatro íconos de grupo son recortes de la maqueta para reproducir el estilo en el catálogo existente. Las vistas WebP de las marcas y el ícono de inicio son referencias compuestas. Usá los PNG de arriba para la implementación.
