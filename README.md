## Misión Órbita - Sistema integrado (Avance 3)
Simulador de exploración espacial: preparación, autorización, ida, exploración, regreso, supervivencia, reporte e historial.
- Estudiante: Kennya Mendez Castro
- Curso: SOFT-01 Principios de Programación 1
- Entrega individual: 30/11/2026
## Ejecutar
Desde la raíz del repositorio, en la terminal de Visual Studio Code:
python avance3/mision_orbita.py
Se requiere Python 3. No requiere instalar bibliotecas. El historial se conserva únicamente durante la ejecución.
Convenciones del avance 3
Variables locales descriptivas en inglés y snake_case, constantes propias en inglés y MAYÚSCULAS_CON_GUION_BAJO; se conservan los nombres obligatorios de funciones, parámetros y constantes de la consigna, indentación de cuatro espacios, comentarios y mensajes en español. Funciones con parámetros y un único retorno final cuando corresponde. Listas y tuplas, matrices, contadores y acumuladores; sin módulos, diccionarios, conjuntos, break ni continue.
## Archivos
- avance1.py/ y avance2.py/: códigos originales conservados.
- avance3/mision_orbita.py: sistema integrado.
- documentacion/avance3_mision_orbita.pdf: documentación final con evidencias (agregar después de completar las capturas).
Historial de documentación del avance 2
Proyecto
Misión Órbita - Control de Operaciones (Avance 2)
Este proyecto contiene las soluciones de software y algoritmos desarrollados para la gestión de actividades de exploración científica, administración de recursos, evaluación del viaje de regreso a la Tierra y cálculo de supervivencia de la tripulación en misiones espaciales.

## Información de la Estudiante
- Nombre de la estudiante: Kennya Mendez
- Curso: SOFT-01 Principios de Programación 1
- Sección: SCP0
- Fecha de Entrega: 08 de Noviembre de 2026
## Estructura del Repositorio
Siguiendo el estándar de orden solicitado para la entrega, el proyecto se organiza bajo la siguiente estructura de archivos y carpetas:
- mision-orbita/ (Carpeta raíz del proyecto)
- README.md (Guía de navegación y presentación - Este archivo)
- avance1/ (Carpeta con los códigos fuente correspondientes al primer avance)
- avance2/ (Carpeta con los códigos fuente desarrollados en Python para el segundo avance)
  - ejercicio7_exploracion.py (Simulación de actividades de exploración científica, consumo de recursos y acumulación de puntos científicos)
  - ejercicio8_regreso.py (Evaluación de recursos para el regreso a la Tierra y cálculo de supervivencia de la tripulación)
- documentacion/ (Carpeta destinada a los informes del proyecto)
  - avance1.pdf (Reporte correspondiente al primer avance)
  - avance2.pdf (Reporte del segundo avance con diagramas de flujo, casos de prueba, tablas de variables y evidencias de ejecución)
## Estándares Técnicos Aplicados
- Nomenclatura limpia: Uso del formato camelCase para variables simples, acumuladores, contadores y variables intermedias de proceso.
- Control de constantes: Eliminación de números mágicos mediante la declaración de constantes al inicio de los archivos en formato MAYÚSCULAS_CON_GUION_BAJO.
- Uso exclusivo de la consola: Entrada de datos mediante int(input()) y presentación de resultados utilizando mensajes descriptivos y f-strings.
- Estructuras condicionales: Aplicación de if, elif y else para validar recursos, seleccionar actividades y determinar los resultados de la misión.
- Estructuras repetitivas: Implementación de ciclos while para permitir la selección continua de actividades y simular los días del viaje de regreso.
- Control de recursos: Verificación de la disponibilidad de energía, combustible, oxígeno y provisiones antes de realizar operaciones.
- Acumuladores y contadores: Registro de actividades completadas, muestras recolectadas, puntos científicos y días transcurridos.
- Operaciones aritméticas: Uso de cálculos matemáticos y división entera para determinar consumos y días de supervivencia.
- Restricciones de programación: Desarrollo mediante variables simples, condicionales y ciclos, sin utilizar listas, diccionarios, funciones propias, importaciones ni instrucciones break o continue.
Misión Órbita - Control de Operaciones (Avance 1)
Este proyecto contiene las soluciones de software y algoritmos desarrollados para la gestión, cálculo de soporte vital, administración de combustible y autorización de lanzamientos para misiones espaciales.
Información de la Estudiante
- Nombre de la estudiante: Kennya Mendez
- Curso: SOFT-01 Principios de Programación 1
- Sección: SCP0
- Fecha de Entrega: 13 de Octubre de 2026
## Estructura del Repositorio
Siguiendo el estándar de orden solicitado para la entrega, el proyecto se organiza bajo la siguiente estructura de archivos y carpetas:
- mision-orbita/ (Carpeta raíz del proyecto)
- README.md (Guía de navegación y presentación - Este archivo)
- avance1/ (Carpeta con los códigos fuentes desarrollados en Python)
- ejercicio1_recursos.py (Cálculo de suministros de soporte vital y combustible)
- ejercicio2_combustible.py (Verificación de combustible con alertas de margen bajo)
- ejercicio3_soporte_tripulacion.py (Evaluación de oxígeno y provisiones)
- ejercicio4_autorizacion.py (Filtro de seguridad compuesto para el lanzamiento)
- documentacion/ (Carpeta destinada al informe ejecutivo del proyecto)
- avance1.pdf (Reporte oficial con casos de prueba y tablas de variables)
Estándares Técnicos Aplicados
- Nomenclatura limpia: Uso estricto del formato camelCase para variables simples e intermedias de proceso.
- Control de constantes: Eliminación de números mágicos mediante la declaración de constantes al inicio del archivo en formato MAYÚSCULAS_CON_GUION_BAJO.
- Uso exclusivo de la consola: Entrada de datos procesada con valores enteros positivos mediante int(input()) y salidas formateadas con f-strings dinámicas.
