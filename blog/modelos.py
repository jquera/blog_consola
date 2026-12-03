# Clases principales del blog

from blog.validaciones import validar_post


# Representa a la persona autora de un post
class Autor:
    def __init__(self, nombre, bio, especialidad, redes_sociales):
        self.nombre = nombre
        self.bio = bio
        self.especialidad = especialidad
        self.redes_sociales = redes_sociales

    # Convierte el autor a diccionario
    def a_diccionario(self):
        return {
            "nombre": self.nombre,
            "bio": self.bio,
            "especialidad": self.especialidad,
            "redes_sociales": self.redes_sociales
        }


# Representa una publicación del blog
class Post:
    def __init__(self, id, titulo, contenido, autor, tags, estado):
        self.id = id
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor
        self.tags = tags
        self.estado = estado

    # Convierte el post a diccionario
    def a_diccionario(self):
        if self.autor == None:
            datos_autor = None
        else:
            datos_autor = self.autor.a_diccionario()

        return {
            "id": self.id,
            "titulo": self.titulo,
            "contenido": self.contenido,
            "autor": datos_autor,
            "tags": self.tags,
            "estado": self.estado
        }

    # Muestra los datos principales del post
    def mostrar(self):
        if self.autor == None:
            nombre = "Sin autor"
        else:
            nombre = self.autor.nombre

        print(f"{self.id} | {self.titulo} | {nombre} | {self.estado}")


# Crea un objeto Autor a partir de un diccionario
def autor_desde_diccionario(datos):
    if type(datos) != dict:
        return None

    return Autor(
        datos.get("nombre", ""),
        datos.get("bio", ""),
        datos.get("especialidad", ""),
        datos.get("redes_sociales", [])
    )


# Crea un objeto Post a partir de un diccionario
# Si falta un dato queda vacío y la validación lo informa
def post_desde_diccionario(datos):
    autor = autor_desde_diccionario(datos.get("autor"))

    return Post(
        datos.get("id", 0),
        datos.get("titulo", ""),
        datos.get("contenido", ""),
        autor,
        datos.get("tags", []),
        datos.get("estado", "")
    )


# Maneja la colección de posts
class Blog:
    def __init__(self):
        self.posts = []

    # Agrega un post a la lista
    def agregar_post(self, post):
        self.posts.append(post)

    # Convierte los diccionarios cargados en objetos Post
    def cargar_desde_diccionarios(self, lista):
        for datos in lista:
            if type(datos) == dict:
                self.agregar_post(post_desde_diccionario(datos))
            else:
                print("Se omitió un dato de posts.json que no es un diccionario.")

    # Retorna los posts como lista de diccionarios
    def posts_a_diccionarios(self):
        lista = []

        for post in self.posts:
            lista.append(post.a_diccionario())

        return lista

    # Retorna todos los posts
    def obtener_posts(self):
        return self.posts

    # Muestra una lista de posts
    def listar_posts(self, lista):
        if len(lista) == 0:
            print("No hay posts para mostrar.")

        for post in lista:
            post.mostrar()

    # Retorna los posts cuyo título contiene el término
    def buscar_por_titulo(self, termino):
        resultados = []

        for post in self.posts:
            if type(post.titulo) == str and termino.lower() in post.titulo.lower():
                resultados.append(post)

        return resultados

    # Retorna los posts que tienen el tag buscado
    def filtrar_por_tag(self, tag):
        resultados = []

        for post in self.posts:
            if type(post.tags) == list:
                for etiqueta in post.tags:
                    if type(etiqueta) == str and tag.lower() == etiqueta.lower():
                        resultados.append(post)
                        break

        return resultados

    # Retorna el id para un post nuevo
    def siguiente_id(self):
        mayor = 0

        for post in self.posts:
            if type(post.id) == int and post.id > mayor:
                mayor = post.id

        return mayor + 1

    # Valida todos los posts
    def validar_posts(self):
        if len(self.posts) == 0:
            print("No hay posts para validar.")

        for post in self.posts:
            es_valido, mensaje = validar_post(post)

            if es_valido:
                print(f"Post {post.id}: válido")
            else:
                print(f"Post {post.id}: error - {mensaje}")
