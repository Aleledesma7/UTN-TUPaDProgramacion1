# Ejercicio 5 — “Escape Room:"La Arena del Gladiador"
nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha() or nombre == "":
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

# --- PASO 2: ESTADÍSTICAS INICIALES ---
vida_jugador = 100        # Int
vida_enemigo = 100        # Int
pociones = 3              # Int
ataque_pesado_base = 15   # Int
danio_enemigo = 12        # Int
juego_activo = True       # Boolean

print("\n=== INICIO DEL COMBATE ===")

# --- PASO 3: EL CICLO DE COMBATE ---
while vida_jugador > 0 and vida_enemigo > 0:
    print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")
    
    # Validacion Menu
    opcion = input("Opción: ")
    while not opcion.isdigit() or (int(opcion) < 1 or int(opcion) > 3):
        print("Error: Ingrese un número válido (1, 2 o 3).")
        opcion = input("Opción: ")
    
    opcion = int(opcion)

    # ---Jugador ---
    if opcion == 1:
        # Ataque Pesado + Golpe Crítico
        danio_final = float(ataque_pesado_base)
        if vida_enemigo < 20:
            danio_final = ataque_pesado_base * 1.5
            print("¡GOLPE CRÍTICO!")
        
        vida_enemigo -= int(danio_final)
        print(f"¡Atacaste al enemigo por {danio_final} puntos de daño!")

    elif opcion == 2:
        # Ráfaga Veloz (Uso de FOR)
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            vida_enemigo -= 5
            print(" > Golpe conectado por 5 de daño")

    elif opcion == 3:
        # Curar
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            if vida_jugador > 100:
                vida_jugador = 100
            print(f"¡Te has curado! Vida actual: {vida_jugador}")
        else:
            print("¡No quedan pociones! Pierdes el turno intentando buscar una.")

    # ---Enemigo ---
    if vida_enemigo > 0:
        vida_jugador -= danio_enemigo
        print(f">> ¡El enemigo te atacó por {danio_enemigo} puntos de daño!")

# ---end---
print("\n--- RESULTADO FINAL ---")
if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")