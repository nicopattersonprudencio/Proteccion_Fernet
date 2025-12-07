from cryptography.fernet import Fernet
import os

ARCHIVO_CLAVE = "key.key"
ARCHIVO_DATOS = "datos.enc"


def generar_clave():
    """Genera una clave y la guarda en un archivo."""
    clave = Fernet.generate_key()
    with open(ARCHIVO_CLAVE, "wb") as archivo:
        archivo.write(clave)
    return clave


def cargar_clave():
    """Carga la clave desde el archivo o la crea si no existe."""
    if not os.path.exists(ARCHIVO_CLAVE):
        return generar_clave()
    with open(ARCHIVO_CLAVE, "rb") as archivo:
        return archivo.read()


def cifrar_dato(texto, fernet):
    return fernet.encrypt(texto.encode())


def descifrar_dato(token, fernet):
    return fernet.decrypt(token).decode()


def guardar_password(password):
    """Cifra la contraseña y la guarda."""
    clave = cargar_clave()
    f = Fernet(clave)
    dato_cifrado = cifrar_dato(password, f)

    with open(ARCHIVO_DATOS, "wb") as archivo:
        archivo.write(dato_cifrado)


def cargar_password():
    """Devuelve la contraseña descifrada o None si no existe."""
    if not os.path.exists(ARCHIVO_DATOS):
        return None

    clave = cargar_clave()
    f = Fernet(clave)

    with open(ARCHIVO_DATOS, "rb") as archivo:
        dato_cifrado = archivo.read()

    return descifrar_dato(dato_cifrado, f)


# -------------------------------------
#   PROGRAMA PRINCIPAL
# -------------------------------------

password_guardada = cargar_password()

password_input = input("Dime tu contraseña: ")

# Si no existe contraseña guardada
if password_guardada is None:
    print("No existe contraseña, creando nueva...")
    guardar_password(password_input)
    print("Acceso permitido")
    while True:
        respuesta = input("Quieres cambiar la contraseña? ")
        if respuesta == "si":
            password_input = input("Dime tu contraseña: ")
            guardar_password(password_input)
        else:
            print("Saliendo del programa...")
            break
else:
    if password_input == password_guardada:
        print("Acceso permitido")
        while True:
            respuesta = input("Quieres cambiar la contraseña? ")
            if respuesta == "si":
                password_input = input("Dime tu contraseña: ")
                guardar_password(password_input)
            else:
                print("Saliendo del programa...")
                break
    else:
        while True:
            print("Acceso denegado")
            respuesta = input("Quieres intentarlo otra vez? ")
            if respuesta == "si":
                password_input = input("Dime tu contraseña: ")
                if password_input == password_guardada:
                    print("Acceso permitido")
                    while True:
                        respuesta = input("Quieres cambiar la contraseña? ")
                        if respuesta == "si":
                            password_input = input("Dime tu contraseña: ")
                            guardar_password(password_input)
                        else:
                            print("Saliendo del programa...")
                            break
                    break
            else:
                print("Saliendo del programa...")
                break