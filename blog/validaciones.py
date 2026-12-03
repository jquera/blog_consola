# Reglas de validación de los posts

from blog.datos import estados_post


# Revisa un objeto Post y retorna True o False junto con un mensaje
def validar_post(post):
    if post.id == 0:
        return False, "falta el id"

    if post.titulo == "":
        return False, "el título está vacío"

    if post.contenido == "":
        return False, "el contenido está vacío"

    if post.autor == None:
        return False, "el autor no es válido"

    if post.autor.nombre == "":
        return False, "el autor no tiene nombre"

    if type(post.tags) != list:
        return False, "los tags no son una lista"

    if post.estado not in estados_post:
        return False, "el estado no es válido"

    return True, "válido"
