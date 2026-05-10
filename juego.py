import chess
import chess.engine

def jugar_ajedrez():
    # 1. Inicializar el tablero y el motor (ajusta la ruta a tu ejecutable de Stockfish)
    tablero = chess.Board()
    
    # Asegúrate de poner la ruta correcta donde descargaste Stockfish
    try:
        engine = chess.engine.SimpleEngine.popen_uci(r"stockfish/stockfish-windows-x86-64-avx2.exe")
    except FileNotFoundError:
        print("Error: No se encontró el motor Stockfish. Revisa la ruta.")
        return

    print("--- Partida de Ajedrez: Humano (Blancas) vs IA (Negras) ---")
    print("Ingresa los movimientos en formato SAN (ej: e4, Nf3) o LAN (e2e4).")

    while not tablero.is_game_over():
        # Mostrar el tablero en la consola (formato texto)
        print("\nEstado actual del tablero:")
        print(tablero)
        
        # 2. Turno del Jugador (Blancas)
        movimiento_valido = False
        while not movimiento_valido:
            try:
                jugada_str = input("\nTu movimiento: ")
                # Intentamos convertir el texto en un movimiento legal
                jugada = tablero.parse_san(jugada_str)
                
                if jugada in tablero.legal_moves:
                    tablero.push(jugada)
                    movimiento_valido = True
                else:
                    print("Movimiento ilegal. Intenta de nuevo.")
            except ValueError:
                print("Formato no reconocido. Usa e4, Nf3, o e2e4.")

        # Verificar si el juego terminó tras tu jugada
        if tablero.is_game_over():
            break

       # 3. Turno de la IA (Negras)
        print("\nLa IA está pensando...")
        resultado = engine.play(tablero, chess.engine.Limit(time=1.0))
        
        # GUARDAMOS el movimiento en formato humano ANTES de aplicarlo
        movimiento_san = tablero.san(resultado.move)
        
        # Ahora sí lo aplicamos al tablero
        tablero.push(resultado.move)
        
        print(f"La IA movió: {movimiento_san}")

    # Resultado final
    print("\n--- FIN DEL JUEGO ---")
    print(f"Resultado: {tablero.result()}")
    engine.quit()

if __name__ == "__main__":
    jugar_ajedrez()