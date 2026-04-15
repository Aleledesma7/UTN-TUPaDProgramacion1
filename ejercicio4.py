# Ejercicio 4 — “Escape Room: La Bóveda”

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidos = 0  # Contador para la regla anti-spam

# 1. Pedir nombre del agente y validar
nombre = input("Nombre del agente: ")
while not nombre.isalpha():
    nombre = input("Error: solo letras. Reintente: ")

# --- BUCLE PRINCIPAL DEL JUEGO ---
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not (alarma and tiempo <= 3):
    
    print(f"\n--- ESTADO DE LA MISIÓN: {nombre} ---")
    print(f"Energía: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3")
    print(f"Código: [{codigo_parcial}] | Alarma: {'ON' if alarma else 'OFF'}")
    
    print("1. Forzar cerradura (-20 energía, -2 tiempo)")
    print("2. Hackear panel (-10 energía, -3 tiempo)")
    print("3. Descansar (+15 energía, -1 tiempo)")
    
    opcion = input("Acción: ")
    while not opcion.isdigit() or (int(opcion) < 1 or int(opcion) > 3):
        opcion = input("Error: opción inválida (1-3): ")
    
    opcion = int(opcion)

    # ---ACCIONES---
    
    if opcion == 1:
        # Costo
        energia -= 20
        tiempo -= 2
        forzar_seguidos += 1 
        
        # Regla Anti-Spam
        if forzar_seguidos == 3:
            alarma = True
            print("¡CRÍTICO! La cerradura se trabó por insistir. Alarma activada.")
        else:
            # Riesgo de alarma por baja energía
            if energia < 40:
                print("Riesgo de alarma detectado...")
                num_riesgo = input("Elegí un número (1-3): ")
                while not num_riesgo.isdigit() or (int(num_riesgo) < 1 or int(num_riesgo) > 3):
                    num_riesgo = input("Número inválido (1-3): ")
                
                if int(num_riesgo) == 3:
                    alarma = True
                    print("Ups. Alarma activada.")
            
            # Si después de todo no hay alarma, abre
            if not alarma:
                cerraduras_abiertas += 1
                print("¡Cerradura abierta con éxito!")

    elif opcion == 2:
        # Reset de racha anti-spam
        forzar_seguidos = 0
        energia -= 10
        tiempo -= 3
        
        print("Hackeando...")
        for i in range(1, 5):
            print(f"Paso {i}/4...")
            codigo_parcial += "A" # Sumamos letra
        
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("¡El código ha desbloqueado una cerradura!")

    elif opcion == 3:
        # Reset de racha anti-spam
        forzar_seguidos = 0
        tiempo -= 1
        recuperacion = 15
        if alarma:
            recuperacion -= 10 # Penalización
            print("El estrés de la alarma dificulta el descanso.")
        
        energia += recuperacion
        if energia > 100:
            energia = 100
        print(f"Has descansado. Energía actual: {energia}")

# --- CONDICIONES DE FIN ---
print("\n--- RESULTADO FINAL ---")
if cerraduras_abiertas == 3:
    print(f"¡VICTORIA! El agente {nombre} abrió la bóveda.")
elif alarma and tiempo <= 3:
    print("DERROTA: El sistema se bloqueó por la alarma.")
elif energia <= 0:
    print("DERROTA: Te quedaste sin energía.")
else:
    print("DERROTA: Se acabó el tiempo.")