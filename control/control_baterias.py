"""Simulación de control de voltaje en un banco de baterías."""

MAX_LECTURAS = 10


def monitorear_baterias(voltios=18.0, max_lecturas=MAX_LECTURAS):
    """Simula el monitoreo y la protección del banco de baterías."""
    chequeo_baterias = True
    lectura = 0

    while chequeo_baterias and lectura < max_lecturas:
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


if __name__ == "__main__":
    monitorear_baterias()
