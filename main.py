# Archivo principal del sistema de blog

from blog.datos import cargar_posts, guardar_posts
from blog.menu import mostrar_menu
from blog.modelos import Blog
from blog.operaciones import buscar, filtrar, crear


# Programa principal
if __name__ == "__main__":
    # Crea el blog y carga los posts guardados
    blog = Blog()
    blog.cargar_desde_diccionarios(cargar_posts())

    while True:
        opcion = mostrar_menu()

        if opcion == 1:
            print("Listando posts...")
            blog.listar_posts(blog.obtener_posts())

        elif opcion == 2:
            buscar(blog)

        elif opcion == 3:
            filtrar(blog)

        elif opcion == 4:
            crear(blog)

        elif opcion == 5:
            blog.validar_posts()

        elif opcion == 6:
            guardar_posts(blog.posts_a_diccionarios())

        elif opcion == 7:
            print("Saliendo... ¡Hasta luego!")
            break

        else:
            print("Opción inválida, intenta de nuevo.")
