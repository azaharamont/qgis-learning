# QGIS — aprendizaje GIS

Repositorio pequeño y personal para aprender QGIS y PyQGIS paso a paso, en español.
No es un fork de QGIS: es tu cuaderno de prácticas. QGIS es software libre (GPL);
aquí solo guardas tus proyectos, scripts y ejercicios.

## Ruta de aprendizaje breve

### 1. Instalar QGIS
- Descarga la versión estable (LTR) desde https://qgis.org/download/
- En Windows, instalador oficial; en Mac, el paquete oficial. Sin cuentas ni pagos.
- Comprueba que abre y que ves el panel de capas (izquierda) y el lienzo del mapa.

### 2. Capas
- Una capa es un conjunto de datos geográficos: puntos, líneas o polígonos
  (vectorial) o una imagen con coordenadas (ráster, p. ej. ortofoto).
- Práctica: `Capa → Añadir capa → Añadir capa vectorial` y carga
  `datos/puntos-arroyomolinos.geojson`.
- Abre la tabla de atributos (clic derecho en la capa) y mira los campos.

### 3. CRS (sistema de coordenadas)
- CRS = cómo se sitúan los datos sobre la Tierra. Los más usados aquí:
  - **EPSG:4326** (WGS84, lat/lon): GPS y GeoJSON.
  - **EPSG:25830** (ETRS89 / UTM 30N): cartografía oficial en la Península,
    en metros; ideal para medir distancias y superficies.
- Si dos capas no coinciden en el mapa, casi siempre es un CRS mal asignado.
  Reproyectar = convertir de verdad las coordenadas; asignar = solo cambiar la etiqueta.
- Práctica: reproyecta la capa de puntos a EPSG:25830 (ver script de ejemplo).

### 4. Simbología
- Clic derecho en la capa → `Propiedades → Simbología`.
- Prueba: símbolo único, categorizado por el campo `tipo`, y etiquetas con `nombre`.
- Guarda el estilo como `.qml` junto a la capa para reutilizarlo.

### 5. PyQGIS (Python dentro de QGIS)
- Abre la consola: `Complementos → Consola Python`.
- Ejecuta `scripts/ejemplo_pyqgis.py` ajustando las rutas.
- Ideas clave: `QgsVectorLayer` carga datos, `QgsCoordinateTransform` reproyecta,
  `QgsVectorFileWriter` exporta (p. ej. a GeoJSON).

## Ejercicio práctico
`ejercicios/ejercicio-01-puntos.md`: cargar los puntos de Arroyomolinos/Madrid,
simbolizar por tipo, reproyectar a UTM y exportar a GeoJSON.

## Datos
`datos/puntos-arroyomolinos.geojson`: puntos de ejemplo generados, con coordenadas
públicas aproximadas de lugares públicos (ayuntamiento, centro comercial, etc.).
Sin datos personales. Úsalos solo para practicar.

## Seguridad y buenas prácticas
- Nunca subas datos personales, claves ni rutas privadas a un repositorio público.
- Trabaja con copias: el GeoJSON original no se sobrescribe; exporta a otro nombre.
- Anota en cada ejercicio qué CRS entra y qué CRS sale.
