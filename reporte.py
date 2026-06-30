import csv
from jinja2 import Environment, FileSystemLoader
from datetime import datetime

def ultimo_log():
    ultima_linea = None
    with open("logs/historial.csv", newline='') as historial:
        last_record = csv.reader(historial)
        for row in last_record:
            ultima_linea = row

    return ultima_linea

def generar_reporte():
    ulimo_registro = ultimo_log()
    if ulimo_registro is None:
        print("No hat datos registrados")
        return
    entorno = Environment(loader=FileSystemLoader('templates'))
    plantilla = entorno.get_template('reporte.html')

    html_generado = plantilla.render(
        fecha_generacion = ulimo_registro[0],
        ultima_cpu = ulimo_registro[1],
        ultima_ram = ulimo_registro[2],
        ultimo_disco = ulimo_registro[3]
    )

    with open("reports/reporte.html", "w") as archivo:
        reporte_html = archivo.write(html_generado)
