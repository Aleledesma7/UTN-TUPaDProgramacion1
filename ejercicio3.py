#ejercicio 3 (Alta) — “Agenda de Turnos conNombres (sin listas)”

# (4 turnos)
lu1, lu2, lu3, lu4 = "", "", "", ""
# (3 turnos)
ma1, ma2, ma3 = "", "", ""

print("Bienvenido al programa para sacar turnos :)")
operador = input("> Nombre del operador: ")
while not operador.isalpha():
    operador = input("Error: el nombre solo debe tener letras. Reintente: ")

while True:
    print(f"\n--- SISTEMA DE TURNOS - Operador: {operador} ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    
    opcion = input("Opción: ").strip()
    
    if not opcion.isdigit() or (int(opcion) < 1 or int(opcion) > 5):
        print("Error: opción inválida.")
        continue
    
    opcion = int(opcion)

    # RESERVAR ---
    if opcion == 1:
        dia = input("Elija día (1= Lunes, 2= Martes): ")
        if dia == "1":
            paciente = input("Nombre del paciente: ")
            if not paciente.isalpha():
                print("Error: nombre inválido.")
            # anti duplicados
            elif paciente == lu1 or paciente == lu2 or paciente == lu3 or paciente == lu4:
                print("Error: el paciente ya tiene un turno este día.")
            # reservar primer espacio libre
            elif lu1 == "": lu1 = paciente; print("Reservado en Turno 1 (Lunes)")
            elif lu2 == "": lu2 = paciente; print("Reservado en Turno 2 (Lunes)")
            elif lu3 == "": lu3 = paciente; print("Reservado en Turno 3 (Lunes)")
            elif lu4 == "": lu4 = paciente; print("Reservado en Turno 4 (Lunes)")
            else: print("Día Lunes completo.")
            
        elif dia == "2":
            paciente = input("Nombre del paciente: ")
            if not paciente.isalpha():
                print("Error: nombre inválido.")
            elif paciente == ma1 or paciente == ma2 or paciente == ma3:
                print("Error: el paciente ya tiene un turno este día.")
            elif ma1 == "": ma1 = paciente; print("Reservado en Turno 1 (Martes)")
            elif ma2 == "": ma2 = paciente; print("Reservado en Turno 2 (Martes)")
            elif ma3 == "": ma3 = paciente; print("Reservado en Turno 3 (Martes)")
            else: print("Día Martes completo.")
        else:
            print("Día no válido.")

    #  4. CANCELAR ---
    elif opcion == 2:
        dia = input("Elija día para cancelar (1=Lunes, 2=Martes): ")
        paciente = input("Nombre del paciente a cancelar: ")
        
        if dia == "1":
            if paciente == lu1: lu1 = ""; print("Turno 1 cancelado.")
            elif paciente == lu2: lu2 = ""; print("Turno 2 cancelado.")
            elif paciente == lu3: lu3 = ""; print("Turno 3 cancelado.")
            elif paciente == lu4: lu4 = ""; print("Turno 4 cancelado.")
            else: print("Paciente no encontrado.")
        elif dia == "2":
            if paciente == ma1: ma1 = ""; print("Turno 1 cancelado.")
            elif paciente == ma2: ma2 = ""; print("Turno 2 cancelado.")
            elif paciente == ma3: ma3 = ""; print("Turno 3 cancelado.")
            else: print("Paciente no encontrado.")

    # 5. VER AGENDA ---
    elif opcion == 3:
        dia = input("Ver agenda de (1=Lunes, 2=Martes): ")
        if dia == "1":
            print(f"Turno 1: {lu1 if lu1 != '' else '(libre)'}")
            print(f"Turno 2: {lu2 if lu2 != '' else '(libre)'}")
            print(f"Turno 3: {lu3 if lu3 != '' else '(libre)'}")
            print(f"Turno 4: {lu4 if lu4 != '' else '(libre)'}")
        elif dia == "2":
            print(f"Turno 1: {ma1 if ma1 != '' else '(libre)'}")
            print(f"Turno 2: {ma2 if ma2 != '' else '(libre)'}")
            print(f"Turno 3: {ma3 if ma3 != '' else '(libre)'}")

    #  6. RESUMEN GENERAL ---
    elif opcion == 4:
        # Contar ocupados Lunes
        ocu_lu = 0
        if lu1 != "": ocu_lu += 1
        if lu2 != "": ocu_lu += 1
        if lu3 != "": ocu_lu += 1
        if lu4 != "": ocu_lu += 1
        
        # Contar ocupados Martes
        ocu_ma = 0
        if ma1 != "": ocu_ma += 1
        if ma2 != "": ocu_ma += 1
        if ma3 != "": ocu_ma += 1
        
        print(f"Lunes: {ocu_lu} ocupados, {4 - ocu_lu} libres.")
        print(f"Martes: {ocu_ma} ocupados, {3 - ocu_ma} libres.")
        
        if ocu_lu > ocu_ma:
            print("Día con más turnos: Lunes")
        elif ocu_ma > ocu_lu:
            print("Día con más turnos: Martes")
        else:
            print("Empate en cantidad de turnos.")

    #  7. SALIR ---
    elif opcion == 5:
        print("Cerrando sistema...")
        break