usuario_correcto = "admin"
clave_correcta = "1234"

sesion = False
usuario_logueado = None

while not sesion:
    usuario = input("Usuario: ")
    clave = input("Contraseña: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido")
        sesion = True
        usuario_logueado = usuario
    else:
        print("Datos incorrectos")

if sesion:
    print("\nBienvenido al sistema", usuario_logueado)

    opcion = 1

    while opcion != 0:
        print("\n1 Ver perfil")
        print("2 Cerrar sesión")
        print("0 salir")

        opcion = int(input("Opción "))

        if opcion == 1:
            print("Usuario actual: ", usuario_logueado)

        elif opcion == 2:
            print("Sesión cerrada")
            sesion = False
            usuario_logueado = None
            break

        elif opcion != 0:
            print("Opción inválida")