# Operaciones del blog: listar, buscar y filtrar


# Muestra los posts de una lista
def listar_posts(lista):
    for post in lista:
        autor = post.get("autor", {})

        # El autor tiene que ser un diccionario
        if type(autor) == dict:
            nombre = autor.get("nombre", "Sin nombre")
        else:
            nombre = "Autor incorrecto"

        print(f"{post.get('id', '-')} | {post.get('titulo', 'Sin título')} | {nombre} | {post.get('estado', 'Sin estado')}")


# Retorna los posts cuyo título contiene el término
def buscar_por_titulo(lista, termino):
    resultados = []

    for post in lista:
        if termino.lower() in post.get("titulo", "").lower():
            resultados.append(post)

    return resultados


# Retorna los posts que tienen el tag buscado
def filtrar_por_tag(lista, tag):
    resultados = []

    for post in lista:
        for etiqueta in post.get("tags", []):
            if tag.lower() == etiqueta.lower():
                resultados.append(post)
                break

    return resultados
