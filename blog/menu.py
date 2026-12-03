# Menú e interacción con el usuario


# Muestra el menú y retorna la opción elegida
def mostrar_menu():
    while True:
        print("\n----------------------")
        print("MENÚ DEL BLOG")
        print("----------------------")
        print("1 - Listar posts")
        print("2 - Buscar por titulo")
        print("3 - Filtrar por tag")
        print("4 - Validar posts")
        print("5 - Salir")

        try:
            opcion = int(input("Elegí una opción: "))
            return opcion
        except ValueError:
            print("Error: tenés que ingresar un número.")


# Pide el título a buscar
def pedir_titulo():
    return input("Ingrese el título a buscar: ").strip()


# Pide el tag a filtrar
def pedir_tag():
    return input("Ingrese el tag a filtrar: ").strip()
