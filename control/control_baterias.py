"""tarea dos"""
# ESCENARIO 5: Gestión de voltaje en banco de baterías
# Variables iniciales y límite de seguridad
voltios = 18.0
chequeo_baterias = True
lectura = 0
MAX_LECTURAS = 10

while chequeo_baterias and lectura < MAX_LECTURAS:

    lectura += 1

    if voltios > 30:
        print("PELIGRO: Sobretensión extrema. Fusible abierto.")
        chequeo_baterias = False

    elif voltios < 21:
        print("Protección: Desconexión de carga por descarga")
        voltios += 1.0

    elif 21 <= voltios <= 27.5:
        print("Protección: Sistema operativo en flotación")
        voltios += 0.2

    else:
        print("Protección: Disipador térmico activado")
        voltios -= 1.5