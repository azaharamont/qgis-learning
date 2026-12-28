# Ejercicio 01 — Puntos de Arroyomolinos/Madrid

Objetivo: cargar una capa, simbolizarla, reproyectarla y exportarla.

1. Abre QGIS y crea un proyecto nuevo. Guarda el proyecto en esta carpeta.
2. Añade la capa vectorial `datos/puntos-arroyomolinos.geojson`.
   - Comprueba en Propiedades → Información que el CRS es EPSG:4326 (lat/lon).
   - Abre la tabla de atributos: campos `nombre` y `tipo`.
3. Simbología categorizada por `tipo` y etiquetas con `nombre`.
   - ¿Qué color le das a cada tipo? Anótalo aquí.
4. Reproyecta a EPSG:25830 (ETRS89 / UTM 30N, metros):
   - Manual: clic derecho en la capa → Exportar → Guardar objetos como…
     Formato GeoJSON, CRS EPSG:25830, nombre `puntos-utm.geojson`.
   - O con código: ejecuta `scripts/ejemplo_pyqgis.py` en la consola Python.
5. Carga el resultado y mide la distancia Ayuntamiento → Xanadú con la regla.
   - En UTM la medida sale en metros; en lat/lon saldría engañosa. ¿Cuánto da?
6. Extra: filtra solo `tipo = 'publico'` (clic derecho → Filtrar) y exporta ese subconjunto.

Preguntas para ti:
- ¿Por qué el GeoJSON va en EPSG:4326 y no en UTM?
- ¿Qué pasaría si asignaras (sin reproyectar) EPSG:25830 a la capa original?
