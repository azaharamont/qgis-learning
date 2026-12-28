"""Ejemplo PyQGIS: cargar una capa vectorial, reproyectarla y exportar GeoJSON.

Uso (consola Python de QGIS: Complementos -> Consola Python):
    exec(open(r"RUTA/al/script/ejemplo_pyqgis.py", encoding="utf-8").read())

O importa la función y pásale tus rutas:
    reproyectar_y_exportar("datos/puntos-arroyomolinos.geojson",
                           "datos/puntos-utm.geojson",
                           crs_destino="EPSG:25830")

Seguridad: las rutas son parámetros, no hay datos personales ni claves,
y nunca se sobrescribe el archivo de entrada (se comprueba antes).
"""
from pathlib import Path

from qgis.core import (
    QgsCoordinateReferenceSystem,
    QgsCoordinateTransform,
    QgsProject,
    QgsVectorFileWriter,
    QgsVectorLayer,
)


def reproyectar_y_exportar(ruta_entrada, ruta_salida, crs_destino="EPSG:25830"):
    """Carga `ruta_entrada`, la reproyecta a `crs_destino` y exporta GeoJSON.

    Devuelve la capa resultante ya añadida al proyecto.
    Lanza ValueError si la capa no carga o si salida == entrada.
    """
    entrada = Path(ruta_entrada)
    salida = Path(ruta_salida)
    if entrada.resolve() == salida.resolve():
        raise ValueError("La salida no puede ser el mismo archivo que la entrada.")

    # 1) Cargar la capa vectorial (GeoJSON, Shapefile, GeoPackage...).
    capa = QgsVectorLayer(str(entrada), entrada.stem, "ogr")
    if not capa.isValid():
        raise ValueError(f"No se pudo cargar la capa: {entrada}")
    print(f"Capa cargada: {capa.name()} | objetos: {capa.featureCount()} "
          f"| CRS origen: {capa.crs().authid()}")

    # 2) Preparar la transformación al CRS destino (p. ej. UTM en metros).
    crs_salida = QgsCoordinateReferenceSystem(crs_destino)
    if not crs_salida.isValid():
        raise ValueError(f"CRS destino no válido: {crs_destino}")
    transformacion = QgsCoordinateTransform(
        capa.crs(), crs_salida, QgsProject.instance().transformContext())

    # 3) Exportar a GeoJSON aplicando la reproyección.
    opciones = QgsVectorFileWriter.SaveVectorOptions()
    opciones.driverName = "GeoJSON"
    opciones.fileEncoding = "UTF-8"
    opciones.ct = transformacion
    error, mensaje, _nuevo_archivo, _nueva_capa = (
        QgsVectorFileWriter.writeAsVectorFormatV3(
            capa, str(salida), QgsProject.instance().transformContext(), opciones))
    if error != QgsVectorFileWriter.NoError:
        raise ValueError(f"Error al exportar: {mensaje}")

    # 4) Cargar el resultado en el proyecto para verlo en el mapa.
    resultado = QgsVectorLayer(str(salida), salida.stem, "ogr")
    if not resultado.isValid():
        raise ValueError(f"Se exportó pero no se pudo recargar: {salida}")
    QgsProject.instance().addMapLayer(resultado)
    print(f"Exportado: {salida} | CRS destino: {resultado.crs().authid()}")
    return resultado


if __name__ == "__main__":
    # Ajusta estas dos rutas a tu ordenador antes de ejecutar.
    reproyectar_y_exportar(
        ruta_entrada="datos/puntos-arroyomolinos.geojson",
        ruta_salida="datos/puntos-utm.geojson",
        crs_destino="EPSG:25830",
    )
