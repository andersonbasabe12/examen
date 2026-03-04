import random

usuarios_registrados = []

def registrar_usuario():
    print("\n=== REGISTRO ===")
    correo = input("Ingrese correo: ")
    password = input("Ingrese contraseña: ")

    usuario = {
        "correo": correo,
        "password": password
    }

    usuarios_registrados.append(usuario)

    print("Usuario registrado correctamente.\n")


def iniciar_sesion():
    print("\n=== LOGIN ===")
    intentos = 3

    while intentos > 0:
        correo = input("Correo: ")
        password = input("Contraseña: ")

        for usuario in usuarios_registrados:
            if usuario["correo"] == correo and usuario["password"] == password:
                print("Login exitoso\n")
                return True

        intentos -= 1
        if intentos > 0:
            print(f"Credenciales incorrectas. Intentos restantes: {intentos}")
        else:
            print("Cuenta bloqueada temporalmente")

    return False

usuarios_servicio = []

def generar_usuarios():
    for i in range(1, 11):  
        consumos = [random.randint(100, 500) for _ in range(50)] 

        usuario = {
            "id": i,
            "nombre": f"Usuario{i}",
            "documento": 1000000 + i,
            "estrato": random.randint(1, 6),
            "consumoEnergetico": consumos,
            "estado": "ACTIVO"
        }

        usuarios_servicio.append(usuario)


def calcular_consumo_total(usuario):
    return sum(usuario["consumoEnergetico"])


def ordenar_por_consumo():
    usuarios_servicio.sort(key=calcular_consumo_total)

    print("\nUsuarios ordenados por consumo (menor a mayor):\n")
    for usuario in usuarios_servicio:
        print(f"ID: {usuario['id']} - Nombre: {usuario['nombre']} - Total: {calcular_consumo_total(usuario)} KWH")


def insertar_usuario_manual():
    print("\n=== INSERTAR USUARIO EN POSICIÓN ESPECÍFICA ===")
    posicion = int(input("Ingrese posición donde insertar (0 en adelante): "))
    nombre = input("Nombre: ")

    nuevo_usuario = {
        "id": len(usuarios_servicio) + 1,
        "nombre": nombre,
        "documento": 9999999,
        "estrato": 3,
        "consumoEnergetico": [200]*50,
        "estado": "ACTIVO"
    }
    usuarios_servicio.insert(posicion, nuevo_usuario)

    print("Usuario insertado correctamente.")


def eliminar_usuario_por_nombre():
    print("\n=== ELIMINAR USUARIO POR NOMBRE ===")
    nombre = input("Ingrese nombre a eliminar: ")

    for usuario in usuarios_servicio:
        if usuario["nombre"] == nombre:
            usuarios_servicio.remove(usuario)
            print("Usuario eliminado.")
            return

    print("Usuario no encontrado.")


def eliminar_ultimo_usuario():
    print("\n=== ELIMINAR ÚLTIMO USUARIO ===")

    if len(usuarios_servicio) > 0:
        eliminado = usuarios_servicio.pop()  
        print("Usuario eliminado:", eliminado["nombre"])
    else:
        print("No hay usuarios para eliminar.")


def mostrar_usuarios():
    print("\n=== LISTA DE USUARIOS ===\n")
    for usuario in usuarios_servicio:
        print(usuario)

def menu():
    generar_usuarios()

    while True:
        print("\n=== MENÚ GESTIÓN USUARIOS ===")
        print("1. Ordenar usuarios por consumo")
        print("2. Insertar usuario en posición")
        print("3. Eliminar usuario por nombre")
        print("4. Eliminar último usuario")
        print("5. Mostrar usuarios")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ordenar_por_consumo()
        elif opcion == "2":
            insertar_usuario_manual()
        elif opcion == "3":
            eliminar_usuario_por_nombre()
        elif opcion == "4":
            eliminar_ultimo_usuario()
        elif opcion == "5":
            mostrar_usuarios()
        elif opcion == "6":
            break
        else:
            print("Opción inválida")

def main():
    while True:
        print("\n=== SISTEMA EMPRESA SERVICIOS PÚBLICOS ===")
        print("1. Registrarse")
        print("2. Iniciar sesión")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_usuario()
        elif opcion == "2":
            acceso = iniciar_sesion()
            if acceso:
                menu()
            else:
                break
        elif opcion == "3":
            print("Programa finalizado.")
            break
        else:
            print("Opción inválida")


main()