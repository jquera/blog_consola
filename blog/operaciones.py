# Operaciones del menú: unen los datos ingresados con los métodos del blog

from blog.datos import perfil_autor, estados_post, etiquetas_blog
from blog.menu import pedir_titulo, pedir_tag, pedir_datos_post
from blog.modelos import Post, autor_desde_diccionario


# Busca posts por título
def buscar(blog):
    termino = pedir_titulo()

    if termino == "":
        print("La búsqueda no puede estar vacía.")
    else:
        resultados = blog.buscar_por_titulo(termino)

        if len(resultados) == 0:
            print("No se encontraron posts con ese título.")
        else:
            blog.listar_posts(resultados)


# Filtra posts por tag
def filtrar(blog):
    tag = pedir_tag()

    if tag == "":
        print("El tag no puede estar vacío.")
    else:
        resultados = blog.filtrar_por_tag(tag)

        if len(resultados) == 0:
            print("No se encontraron posts con ese tag.")
        else:
            blog.listar_posts(resultados)


# Crea un post nuevo y lo agrega al blog
def crear(blog):
    titulo, contenido, texto_tags, estado = pedir_datos_post()

    # Separa los tags y descarta los vacíos
    tags = []

    for tag in texto_tags.split(","):
        if tag.strip() != "":
            tags.append(tag.strip())

    if titulo == "" or contenido == "" or len(tags) == 0:
        print("Error: el título, el contenido y los tags no pueden estar vacíos.")
    elif estado not in estados_post:
        print("Error: el estado no es válido.")
    else:
        autor = autor_desde_diccionario(perfil_autor)
        post = Post(blog.siguiente_id(), titulo, contenido, autor, tags, estado)
        blog.agregar_post(post)

        for tag in tags:
            etiquetas_blog.add(tag)

        print("Post creado. Usá la opción 6 para guardarlo.")
