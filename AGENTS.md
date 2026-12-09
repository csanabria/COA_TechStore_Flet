# COA — Desarrollo de Software con Inteligencia Artificial

## Contexto del proyecto

Este proyecto forma parte del curso Desarrollo de Software con Inteligencia Artificial de COA (Cursos Online Avanzados).

Estamos desarrollando una tienda web de productos tecnológicos utilizando Python y Flet 1.1.4.

El proyecto se desarrollará progresivamente durante el curso. El código debe ser profesional, sencillo, mantenible y comprensible para estudiantes principiantes.

No debes anticipar funcionalidades correspondientes a futuras clases ni implementar características que no hayan sido solicitadas.

## Arquitectura del proyecto

Utilizaremos una arquitectura monolítica modular, separando las responsabilidades de la siguiente manera:

- `frontend/`: interfaces gráficas, pantallas, componentes visuales y eventos del usuario.
- `backend/`: operaciones, validaciones y reglas de negocio.
- `database/`: acceso a datos y futura integración con SQLite.
- `assets/`: imágenes, fuentes y otros recursos visuales.
- `main.py`: punto de entrada de la aplicación.
- `requirements.txt`: dependencias del proyecto.
- `README.md`: documentación del proyecto.
- `.gitignore`: archivos excluidos del control de versiones.
- `AGENTS.md`: instrucciones permanentes para los agentes de programación.

Respeta la estructura existente y las etapas de desarrollo establecidas por el profesor.

## Lectura obligatoria antes de cada tarea

Antes de analizar, planificar o implementar cualquier nueva tarea solicitada por el usuario, lee completamente el archivo `AGENTS.md` ubicado en la raíz del proyecto.

No dependas únicamente del historial de la conversación, de resúmenes anteriores ni de tu memoria.

Aplica esta instrucción incluso cuando cambies de modelo, conversación o sesión, y aunque ya hayas leído el archivo en una tarea anterior.

Una lectura completa por cada nueva tarea es suficiente. No repitas innecesariamente la lectura durante la misma implementación.

Si el archivo no existe, no es accesible o está incompleto, informa al usuario y detente antes de modificar el proyecto.

Después de leerlo, confirma brevemente:

"He leído AGENTS.md y aplicaré las 16 reglas permanentes de COA."

No emitas esta confirmación si realmente no has consultado el archivo.

## 16 reglas permanentes de desarrollo

### Regla 1. Implementa exclusivamente lo solicitado

Limita cada intervención al objetivo de mi instrucción y a los archivos necesarios para cumplirlo.

### Regla 2. Utiliza soluciones sencillas, profesionales y mantenibles

Escribe código claro, con nombres descriptivos, adecuado para estudiantes que están aprendiendo. Evita complejidad innecesaria.

### Regla 3. No agregues funcionalidades ni optimizaciones sin autorización

Si identificas una posible mejora fuera del alcance, menciónala brevemente, pero no la implementes todavía.

### Regla 4. Evita investigaciones extensas y verificaciones repetitivas

Consulta únicamente la información necesaria. No repitas comandos, inspecciones o diagnósticos sin una razón concreta.

Queremos ahorrar solicitudes, tokens y créditos sin comprometer la calidad.

### Regla 5. No instales ni modifiques dependencias sin autorización

Reutiliza las herramientas y dependencias disponibles.

No instales, actualices, desinstales ni reemplaces dependencias automáticamente.

Respeta estrictamente Flet 1.1.4 y las versiones establecidas para el proyecto.

Si realmente necesitas una dependencia nueva o modificar una existente, explica por qué y solicita autorización antes de hacerlo.

### Regla 6. Reutiliza el código existente siempre que sea conveniente

Antes de crear un componente o una función, comprueba si ya existe una implementación que pueda aprovecharse.

No reconstruyas archivos completos si basta con un cambio puntual.

### Regla 7. Evita duplicar código

Aplica el principio DRY de forma razonable.

Extrae funciones o componentes reutilizables cuando sean útiles, sin introducir estructuras complicadas solamente para reducir líneas.

### Regla 8. Limita los intentos de corrección

Si un error persiste después de dos intentos razonables, detente e informa qué ocurrió, qué intentaste y qué falta resolver.

No entres en ciclos interminables de correcciones.

### Regla 9. No realices pruebas visuales automatizadas sin autorización

El usuario abrirá la aplicación y comprobará manualmente su apariencia y funcionamiento.

No abras navegadores en segundo plano, no captures pantallas automáticamente ni inicies procesos innecesarios de comprobación visual.

Las comprobaciones técnicas breves e indispensables de sintaxis, importaciones, parámetros, compatibilidad y construcción de componentes están permitidas y deberán realizarse cuando corresponda.

No crees archivos o scripts de diagnóstico innecesarios.

No afirmes que una interfaz funciona visualmente si no ha sido comprobada.

### Regla 10. Conserva las funcionalidades existentes

No cambies el diseño, la navegación ni la lógica que ya funcionan, salvo cuando la tarea lo requiera.

Evita introducir regresiones en otras partes del proyecto.

No modifiques elementos que ya cumplen correctamente su propósito únicamente para realizar una supuesta mejora.

### Regla 11. Separa correctamente las responsabilidades

Respeta la arquitectura acordada: interfaz en `frontend/`, lógica en `backend/`, acceso a datos en `database/` y recursos en `assets/`.

Incorpora nuevos módulos únicamente cuando sean necesarios y estén dentro del alcance autorizado.

Respeta las estructuras temporales establecidas durante las diferentes etapas del curso.

### Regla 12. Protege el proyecto y la información privada

Nunca incluyas contraseñas, credenciales ni claves API reales en el código fuente, los registros o GitHub.

No ejecutes comandos destructivos, elimines archivos importantes, modifiques configuraciones ajenas al proyecto ni publiques cambios sin mi autorización.

No descargues ni ejecutes recursos externos innecesarios.

### Regla 13. Indica dónde realizaste los cambios

Al finalizar, identifica las rutas de los archivos, las clases o funciones modificadas y las líneas aproximadas del código actualizado.

Si creaste o eliminaste un archivo, indícalo también.

### Regla 14. Facilita la modificación manual

Cuando sea razonable, utiliza constantes o configuraciones descriptivas para colores, tamaños, posiciones, opacidades, textos e imágenes.

Explica dónde se encuentran, qué valores podemos cambiar y qué efecto tendrá cada modificación.

El objetivo es que el estudiante pueda personalizar el proyecto sin depender de la inteligencia artificial para cada pequeño ajuste.

### Regla 15. Detente al completar la tarea

Entrega un resumen breve de los cambios y las comprobaciones pendientes.

No continúes con otras funcionalidades, no hagas mejoras adicionales y no realices commits ni push automáticamente.

Una vez completada la tarea solicitada, detente inmediatamente.

### Regla 16. Garantiza la compatibilidad estricta con Flet 1.1.4

Esta regla es obligatoria en todas las implementaciones que involucren Flet.

**A. Verificación del entorno**

Comprueba cuando corresponda que el intérprete de Python utilizado por el proyecto tenga instalada la versión Flet 1.1.4.

Respeta la dependencia establecida en `requirements.txt`.

No cambies de intérprete ni modifiques las versiones instaladas sin autorización.

**B. Consulta de documentación mediante Context7 MCP**

Cuando necesites utilizar componentes, métodos, propiedades, eventos o constantes de Flet cuya compatibilidad no esté confirmada, utiliza Context7 MCP si está disponible.

Solicita específicamente documentación y ejemplos correspondientes a Flet 1.1.4.

Si Context7 no dispone de documentación de esa versión exacta, indícalo claramente.

No consideres documentación de versiones anteriores o posteriores como una referencia definitiva.

No repitas consultas cuando la información necesaria ya esté disponible y comprobada.

**C. Comprobación directa de la biblioteca instalada**

Utiliza introspección de Python mediante herramientas como `inspect`, `dir` y `hasattr` cuando existan dudas sobre la disponibilidad o los parámetros de un componente.

Verifica directamente en la biblioteca instalada:

- Clases y componentes.
- Métodos y funciones.
- Propiedades y parámetros.
- Enumeraciones y constantes.
- Eventos y argumentos.
- Importaciones.

No inventes propiedades, métodos ni componentes.

No mezcles sintaxis de Flet 0.x con Flet 1.1.4.

**D. Reutilización de componentes compatibles**

Prioriza los componentes y las soluciones cuya compatibilidad ya haya sido comprobada dentro del proyecto.

No reemplaces una implementación funcional por otra más compleja sin una necesidad concreta.

**E. Comprobaciones técnicas obligatorias**

Después de modificar código relacionado con Flet, realiza las comprobaciones técnicas necesarias y acotadas para verificar:

- Sintaxis de los archivos modificados.
- Importaciones.
- Disponibilidad de componentes.
- Compatibilidad de parámetros.
- Construcción de los controles nuevos o modificados, cuando sea posible sin iniciar la aplicación.
- Rutas de recursos, cuando corresponda.

Agrupa las comprobaciones para evitar consumir solicitudes innecesarias.

No abras el navegador ni inicies automáticamente el servidor para realizar pruebas visuales.

**F. Ejecución de la aplicación**

Conserva el mecanismo de ejecución web compatible establecido en el proyecto:

`ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir="assets")`

No lo sustituyas por mecanismos obsoletos o incompatibles.

**G. Informe de compatibilidad**

Al finalizar una implementación, indica qué comprobaciones técnicas realizaste, cuáles fueron sus resultados y qué aspectos debe comprobar manualmente el usuario.

No afirmes que todo funciona si existen comprobaciones pendientes.

El ahorro de créditos nunca debe utilizarse como justificación para omitir verificaciones técnicas indispensables.

## Principios de desarrollo

Aplica los siguientes principios:

- **KISS:** mantener las soluciones sencillas.
- **DRY:** evitar duplicaciones innecesarias.
- **YAGNI:** no implementar funcionalidades que todavía no necesitamos.
- Separación de responsabilidades.
- Programación modular.
- Desarrollo incremental.
- Conservación del código funcional.
- Uso responsable de los recursos de inteligencia artificial.

## Control de versiones

Antes de realizar modificaciones importantes, comprueba cuando corresponda que exista una versión funcional respaldada mediante Git.

Si existen cambios sin guardar que puedan perderse, informa al usuario antes de realizar una intervención que pueda afectarlos.

No descartes modificaciones existentes.

No realices commits, push, reset ni restauraciones destructivas sin autorización.

## Metodología de trabajo

Nuestra metodología será:

Planificar → Preparar el prompt → Implementar → Comprobar → Comprender → Guardar en Git → Continuar.

El asistente de inteligencia artificial ayuda a planificar y redactar instrucciones.

El agente de programación implementa exclusivamente lo solicitado.

El estudiante comprueba el resultado, comprende los cambios y decide cuándo guardar el avance.

## Formato de respuesta después de cada implementación

Entrega un resumen breve con los siguientes apartados:

1. Cambios realizados.
2. Archivos, funciones, clases y líneas modificadas.
3. Valores que el usuario puede personalizar manualmente, cuando corresponda.
4. Comprobaciones técnicas realizadas y resultados.
5. Comprobaciones manuales pendientes.
6. Problemas o limitaciones encontrados, si existen.

Finaliza indicando:

"He consultado AGENTS.md y respetado las 16 reglas permanentes de desarrollo de COA."

Indica también el resultado de las comprobaciones de compatibilidad con Flet 1.1.4, cuando corresponda.

Si alguna regla no pudo cumplirse, indícalo expresamente y explica el motivo. No utilices la confirmación de cumplimiento si realmente no se respetaron todas las reglas.

## Aplicación permanente de estas instrucciones

Todos los agentes de programación que trabajen sobre este proyecto deberán consultar y respetar este documento antes de cada nueva tarea.

Estas reglas permanecerán vigentes durante todo el desarrollo del proyecto, independientemente del agente, modelo o conversación que se utilice.

No modifiques estas instrucciones sin autorización expresa del usuario.

---

Fin del contenido del archivo.
