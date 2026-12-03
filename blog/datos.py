# Datos base y manejo del archivo posts.json

import json

archivo_posts = "posts.json"

# Diccionario con la información del autor
perfil_autor = {
    "nombre": "Ana López",
    "bio": "Desarrolladora web y creadora de contenido sobre programación.",
    "especialidad": "Python y Django",
    "redes_sociales": ["@ana_dev", "@ana_python"]
}

estados_post = ("borrador", "publicado", "archivado")

etiquetas_blog = {"Python", "Django", "Web", "Backend", "Python"}


# Lee el archivo JSON y retorna una lista de diccionarios
def cargar_posts():
    try:
        with open(archivo_posts, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except FileNotFoundError:
        print("No existe el archivo posts.json. El blog inicia sin posts.")
        return []
    except json.JSONDecodeError:
        print("El archivo posts.json está vacío o tiene contenido inválido. El blog inicia sin posts.")
        return []

    if type(datos) != list:
        print("El archivo posts.json no contiene una lista. El blog inicia sin posts.")
        return []

    return datos


# Guarda una lista de diccionarios en el archivo JSON
def guardar_posts(lista):
    try:
        with open(archivo_posts, "w", encoding="utf-8") as archivo:
            json.dump(lista, archivo, indent=4, ensure_ascii=False)
        print("Posts guardados en posts.json.")
    except TypeError:
        print("Error: hay datos que no se pueden guardar en JSON.")
    except OSError:
        print("Error: no se pudo escribir el archivo posts.json.")
