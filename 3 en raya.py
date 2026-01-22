def mostrar_tablero(tablero):
    """Muestra el tablero de juego"""
    print("\n")
    for i in range(3):
        print(f" {tablero[i*3]} | {tablero[i*3+1]} | {tablero[i*3+2]} ")
        if i < 2:
            print("-----------")
    print("\n")

def verificar_ganador(tablero, jugador):
    """Verifica si hay un ganador"""
    # Combinaciones ganadoras
    combinaciones = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Filas
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columnas
        [0, 4, 8], [2, 4, 6]              # Diagonales
    ]
    
    for combo in combinaciones:
        if tablero[combo[0]] == tablero[combo[1]] == tablero[combo[2]] == jugador:
            return True
    return False

def tablero_lleno(tablero):
    """Verifica si el tablero está lleno"""
    return " " not in tablero

def jugar():
    """Función principal del juego"""
    tablero = [" "] * 9
    jugador_actual = "X"
    
    print("=== JUEGO DE 3 EN RAYA ===")
    print("\nPosiciones del tablero:")
    print(" 1 | 2 | 3 ")
    print("-----------")
    print(" 4 | 5 | 6 ")
    print("-----------")
    print(" 7 | 8 | 9 ")
    
    while True:
        mostrar_tablero(tablero)
        
        # Solicitar movimiento
        try:
            movimiento = int(input(f"Jugador {jugador_actual}, elige una posición (1-9): "))
            
            if movimiento < 1 or movimiento > 9:
                print("¡Posición inválida! Elige entre 1 y 9.")
                continue
            
            if tablero[movimiento - 1] != " ":
                print("¡Esa posición ya está ocupada! Elige otra.")
                continue
            
            # Realizar movimiento
            tablero[movimiento - 1] = jugador_actual
            
            # Verificar si hay ganador
            if verificar_ganador(tablero, jugador_actual):
                mostrar_tablero(tablero)
                print(f"¡Felicidades! ¡El jugador {jugador_actual} ha ganado!")
                break
            
            # Verificar empate
            if tablero_lleno(tablero):
                mostrar_tablero(tablero)
                print("¡Es un empate!")
                break
            
            # Cambiar de jugador
            jugador_actual = "O" if jugador_actual == "X" else "X"
            
        except ValueError:
            print("¡Entrada inválida! Por favor ingresa un número del 1 al 9.")
    
    # Preguntar si quieren jugar de nuevo
    jugar_de_nuevo = input("\n¿Quieren jugar otra vez? (s/n): ")
    if jugar_de_nuevo.lower() == "s":
        jugar()
    else:
        print("¡Gracias por jugar!")

# Iniciar el juego
if __name__ == "__main__":
    jugar()