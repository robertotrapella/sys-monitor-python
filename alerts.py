import smtplib
import os
from datetime import datetime, timedelta
from email.message import EmailMessage
from reporte import ultimo_log

def verificar_metricas(metricas, config):
    formato = "%Y-%m-%d %H:%M:%S"
    if not os.path.exists("logs/ultimo correo.txt"):
            fecha_correo = datetime(2000, 1, 1)
    else:
        with open("logs/ultimo_correo.txt", "r") as archivo:
            fecha_txt = archivo.read()
            
            fecha_correo = datetime.strptime(fecha_txt, formato)

    ultimo_registo = ultimo_log()
    fecha_registro = datetime.strptime(ultimo_registo[0], formato)
    limite = timedelta(hours=1)
    diferencia = fecha_registro - fecha_correo
    print(diferencia)
    print(diferencia.days)

    alertas_encontradas = ""
    if metricas["cpu"] > config["limite_cpu"]:
        alertas_encontradas += f"¡ALERTA! CPU demasiado alta: {metricas['cpu']}%"

    if metricas["ram"] > config["limite_ram"]:
        alertas_encontradas += f"¡ALERTA! RAM demasiado alta: {metricas['ram']}%"

    if metricas["disco"] > config["limite_disco"]:
        alertas_encontradas += f"¡ALERTA! disco demasiado alto: {metricas['disco']}%"

    if alertas_encontradas != "":
        if diferencia > limite:
            print("Problemas detectados: \n" + alertas_encontradas)
            ultimo_correo()
            enviar_email(alertas_encontradas, config)
        else:
            print("Correo enviado hace menos de una hora")





def ultimo_correo():
    ultimo_registro = ultimo_log()
    with open("logs/ultimo_correo.txt", "w") as archivos:
        last_email = archivos.write(ultimo_registro[0])



def enviar_email(mensaje, config):
    msg = EmailMessage()
    msg.set_content(mensaje)
    msg['From'] = config['email_origen']
    msg['To'] = config['email_destino']
    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as servidor:
            servidor.login(config['email_origen'], config['password_origen'])
            servidor.send_message(msg)
            print("Correo enviado exitosamente")
    except Exception as e:
        print(f"Error al enviar el correo: {e}")