#ejercicio 2 "acceso al campo y menu segurp"
usuario = "alumno"
clave = "python123"
intentos = 3

for i in range(intentos):
    acceso_exitoso = False
    
    print(f"Intento {i+1}/{intentos}")
    usuario_input = input("Usuario: ")
    clave_input = input("Clave: ")
    
    if usuario == usuario_input and clave == clave_input:
        print("Acceso concedido.")
        acceso_exitoso = True
        opcion = 0
        
        while opcion != 4:
            print("\n1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
            opcion = input("Opción: ").strip()

            while not opcion.isdigit() or (int(opcion) < 1 or int(opcion) > 4):
                if not opcion.isdigit():
                    opcion = input("Error: ingrese un número válido. Opción: ")
                else:
                    opcion = input("Error: opción fuera de rango. Opción: ")

            opcion = int(opcion)

            if opcion == 1:
                print("Inscripto")
                
            elif opcion == 2:
                nueva = input("Nueva clave: ")
                if len(nueva) < 6:
                    print("Error: mínimo 6 caracteres.")
                else:
                    confirmacion = input("Confirme nueva clave: ")
                    if nueva == confirmacion:
                        clave = nueva
                        print("Clave cambiada con éxito.")
                    else:
                        print("Error: las claves no coinciden.")
            
            elif opcion == 3:
                print("Frase motivacional jajaj, vamoosss!")
                
            elif opcion == 4:
                print("Sesión cerrada.")
                break
        
        if acceso_exitoso:
            break
            
    else:
        if i + 1 == intentos:
            print("Cuenta bloqueada")
        else:
            print("Error: credenciales inválidas.")