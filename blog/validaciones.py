# Reglas de validación de los posts

from blog.datos import estados_post


# Revisa un post y retorna True o False junto con un mensaje
def validar_post(post):
    if type(post) != dict:
        return False, "el post no es un diccionario"

    claves = ["id", "titulo", "contenido", "autor", "tags", "estado"]

    for clave in claves:
        if clave not in post:
            return False, f"falta la clave {clave}"

    if post["titulo"] == "":
        return False, "el título está vacío"

    if post["contenido"] == "":
        return False, "el contenido está vacío"

    if type(post["autor"]) != dict:
        return False, "el autor no es un diccionario"

    if "nombre" not in post["autor"]:
        return False, "el autor no tiene nombre"

    if type(post["tags"]) != list:
        return False, "los tags no son una lista"

    if post["estado"] not in estados_post:
        return False, "el estado no es válido"

    return True, "válido"


# Valida todos los posts de la lista
def validar_posts(lista):
    for post in lista:
        es_valido, mensaje = validar_post(post)

        if es_valido:
            print(f"Post {post['id']}: válido")
        else:
            print(f"Post {post.get('id', '-')}: error - {mensaje}")
