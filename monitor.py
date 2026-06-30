import psutil
import yaml
from datetime import datetime
from alerts import verificar_metricas
from reporte import generar_reporte

def leer_configuracion():
    with open('config.yaml') as archivo:
        return yaml.safe_load(archivo)

def obtener_metricas():
    config = leer_configuracion()
    uso_cpu = psutil.cpu_percent(interval=1)
    uso_ram = psutil.virtual_memory()
    uso_disco = psutil.disk_usage(config['ruta_disco'])
    metricas = {
        "cpu": uso_cpu,
        "ram": uso_ram.percent,
        "disco": uso_disco.percent
    }


    return metricas


def guardar_log(metricas):
    hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open('logs/historial.csv', 'a') as archivo:
        linea = f"{hora},{metricas['cpu']},{metricas['ram']},{metricas['disco']}\n"
        archivo.write(linea)

if __name__ == "__main__":
    datos_actuales = obtener_metricas()
    configuracion = leer_configuracion()
    guardar_log(datos_actuales)
    verificacion = verificar_metricas(datos_actuales, configuracion)
    print(datos_actuales)
    generar_reporte()
    if verificacion != None:
        print(verificacion)