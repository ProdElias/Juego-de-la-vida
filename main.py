from juego_de_la_vida import JuegoDeLaVida
import time

def main():
    # Crear un tablero de 10x10
    juego = JuegoDeLaVida(10, 10)

    # Configuración inicial (patrón "glider")
    celulas_iniciales = [(1,2),(2,3),(3,1),(3,2),(3,3)]
    juego.configurar(celulas_iniciales)

    generaciones = 10
    for gen in range(generaciones):
        print(f"Generación {gen+1}:")
        print(juego)
        juego.siguiente_generacion()
        time.sleep(0.5)  # pausa de medio segundo entre generaciones

if __name__ == "__main__":
    main()