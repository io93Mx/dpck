import os
import platform
import difflib
from datetime import datetime, timedelta
import time
from playsound import playsound
import threading

# Detectar sistema operativo
sistema = platform.system()

# Diccionario de comandos
comandos = {}
if sistema == "Windows":
    comandos = {
        "enséñame los archivos": "dir",
        "muévete a la carpeta documentos": "cd %USERPROFILE%\\Documents",
        "limpia la pantalla": "cls",
        "dónde estoy": "cd",
        "crea una carpeta en el escritorio": "mkdir %USERPROFILE%\\Desktop\\NuevaCarpeta",
        "borra la carpeta del escritorio": "rmdir %USERPROFILE%\\Desktop\\NuevaCarpeta",
        "abre el bloc de notas": "notepad",
        "inicializa git": "git init",
        "agrega todos los cambios": "git add .",
        "haz un commit": "git commit -m \"commit automático\"",
        "muestra estado git": "git status",
        "hora actual": None,
        "fecha actual": None,
    }
elif sistema == "Linux":
    comandos = {
        "enséñame los archivos": "ls",
        "muévete a la carpeta documentos": "cd ~/Documentos",
        "limpia la pantalla": "clear",
        "dónde estoy": "pwd",
        "crea una carpeta en el escritorio": "mkdir ~/Escritorio/NuevaCarpeta",
        "borra la carpeta del escritorio": "rm -r ~/Escritorio/NuevaCarpeta",
        "abre gedit": "gedit",
        "inicializa git": "git init",
        "agrega todos los cambios": "git add .",
        "haz un commit": "git commit -m \"commit automático\"",
        "muestra estado git": "git status",
        "hora actual": None,
        "fecha actual": None,
    }

# Historial de comandos
historial_file = "historial.txt"

# Función alarma
def alarma(segundos):
    time.sleep(segundos)
    print("\n⏰ ¡Alarma!")
    try:
        playsound("alarma.mp3")  # Pon un archivo de sonido llamado alarma.mp3 en la carpeta
    except:
        print("No se pudo reproducir el sonido.")

# Función principal
print(f"=== Asistente de Terminal para {sistema} ===")
print("Escribe 'salir' para terminar.\n")

while True:
    entrada = input("Comando en español: ").lower()

    if entrada == "salir":
        break

    # Buscar coincidencia más cercana
    opciones = list(comandos.keys())
    coincidencia = difflib.get_close_matches(entrada, opciones, n=1, cutoff=0.5)

    if coincidencia:
        cmd = coincidencia[0]

        # Registrar en historial
        with open(historial_file, "a") as f:
            f.write(f"{datetime.now()}: {entrada} -> {cmd}\n")

        # Comandos especiales
        if cmd == "hora actual":
            print(f"La hora es: {datetime.now().strftime('%H:%M:%S')}")
        elif cmd == "fecha actual":
            print(f"La fecha es: {datetime.now().strftime('%d/%m/%Y')}")
        elif "alarma" in entrada:
            # Ejemplo: "pon una alarma en 10 segundos"
            import re
            segs = re.findall(r'\d+', entrada)
            if segs:
                segundos = int(segs[0])
                print(f"Alarma programada en {segundos} segundos")
                threading.Thread(target=alarma, args=(segundos,), daemon=True).start()
            else:
                print("No entendí en cuántos segundos poner la alarma.")
        else:
            comando_real = comandos[cmd]
            if comando_real:
                print(f"Ejecutando: {comando_real}")
                os.system(comando_real)
    else:
        print("No entiendo ese comando todavía.")
