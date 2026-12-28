# QGIS — GIS learning notebook

A small personal repository to learn QGIS and PyQGIS step by step.
This is not a fork of QGIS: it is a practice notebook. QGIS is free
software (GPL); this repository only holds practice projects, scripts
and exercises.

> Nota: los ejercicios también están en español en `ejercicios/`.

## Short learning path

### 1. Install QGIS
- Download the stable (LTR) version from https://qgis.org/download/
- Windows: official installer. Mac: official package. No accounts, no payment.
- Check that it opens and you can see the Layers panel and the map canvas.

### 2. Layers
- A layer is a set of geographic data: points, lines or polygons
  (vector), or an image with coordinates (raster, e.g. an orthophoto).
- Practice: `Layer → Add Layer → Add Vector Layer` and load
  `datos/puntos-arroyomolinos.geojson`.
- Open the attribute table (right-click the layer) and inspect the fields.

### 3. CRS (coordinate reference system)
- CRS = how data is placed on Earth. The most useful ones here:
  - **EPSG:4326** (WGS84, lat/lon): GPS and GeoJSON.
  - **EPSG:25830** (ETRS89 / UTM 30N): official mapping in mainland Spain,
    in metres; ideal for measuring distances and areas.
- If two layers do not line up on the map, it is almost always a wrong CRS.
  Reprojecting converts coordinates for real; assigning only changes the label.
- Practice: reproject the points layer to EPSG:25830 (see the example script).

### 4. Symbology
- Right-click the layer → `Properties → Symbology`.
- Try: single symbol, categorized by the `tipo` field, labels with `nombre`.
- Save the style as `.qml` next to the layer to reuse it.

### 5. PyQGIS (Python inside QGIS)
- Open the console: `Plugins → Python Console`.
- Run `scripts/ejemplo_pyqgis.py` adjusting the paths.
- Key ideas: `QgsVectorLayer` loads data, `QgsCoordinateTransform`
  reprojects, `QgsVectorFileWriter` exports (e.g. to GeoJSON).

## Practical exercise
`ejercicios/ejercicio-01-puntos.md`: load the Arroyomolinos/Madrid points,
symbolize by type, reproject to UTM and export to GeoJSON.

## Data
`datos/puntos-arroyomolinos.geojson`: generated example points with
approximate public coordinates of public places (town hall, shopping
centre, etc.). No personal data. Practice use only.

## Safety and good practice
- Never upload personal data, keys or private paths to a public repository.
- Work on copies: never overwrite the original GeoJSON; export to a new name.
- Note in every exercise which CRS goes in and which CRS comes out.

## License
Practice material in this repository: MIT. QGIS itself is GPL-licensed
free software from the QGIS project (https://qgis.org/).
