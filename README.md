# Sistema de Monitoreo de Recursos

Herramienta de monitoreo de sistema en Python que registra uso de CPU, Memoria RAM y Disco, detecta anomalias, genera reportes en HTML y notifica por correo electronico.

## Arquitectura

- `monitor.py`: Script principal que orquesta la recoleccion de datos, alertas y reportes.
- `alerts.py`: Modulo encargado de la logica de deteccion de anomalias y envio de correos. Incluye un sistema de cooldown para evitar fatiga de alertas.
- `reporte.py`: Genera un reporte HTML usando Jinja2 con la informacion mas reciente.
- `config.yaml`: Archivo de configuracion (ignorado por Git por seguridad) donde se definen los umbrales de alerta y credenciales de correo.

## Requisitos

- Python 3
- psutil
- pyyaml
- jinja2

## Instalacion y Uso

1. Crear y activar entorno virtual:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Instalar dependencias:
   ```bash
   pip install psutil pyyaml jinja2
   ```

3. Crear un archivo `config.yaml` en la raiz del proyecto con esta estructura:
   ```yaml
   ruta_disco: "/"
   limite_cpu: 95.0
   limite_ram: 90.0
   limite_disco: 85.0
   
   email_origen: "tu_correo@gmail.com"
   password_origen: "tu_password_de_aplicacion"
   email_destino: "tu_correo@gmail.com"
   ```

4. Ejecutar manualmente:
   ```bash
   python monitor.py
   ```

5. Automatizacion (Linux Cron):
   Agregar al crontab (`crontab -e`) para ejecutar cada minuto:
   ```bash
   * * * * * cd /ruta/absoluta/al/proyecto && /ruta/absoluta/al/proyecto/venv/bin/python monitor.py
   ```
