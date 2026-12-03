# Archivo principal del sistema de blog

from blog.datos import posts
from blog.menu import mostrar_menu, pedir_titulo, pedir_tag
from blog.operaciones import listar_posts, buscar_por_titulo, filtrar_por_tag
from blog.validaciones import validar_posts


# Programa principal
if __name__ == "__main__":
    while True:
        opcion = mostrar_menu()

        # Opción 1: mostrar todos los posts
        if opcion == 1:
            print("Listando posts...")
            listar_posts(posts)

        # Opción 2: buscar por título
        elif opcion == 2:
            termino = pedir_titulo()

            if termino == "":
                print("La búsqueda no puede estar vacía.")
            else:
                resultados = buscar_por_titulo(posts, termino)

                if len(resultados) == 0:
                    print("No se encontraron posts con ese título.")
                else:
                    listar_posts(resultados)

        # Opción 3: filtrar por tag
        elif opcion == 3:
            tag = pedir_tag()

            if tag == "":
                print("El tag no puede estar vacío.")
            else:
                resultados = filtrar_por_tag(posts, tag)

                if len(resultados) == 0:
                    print("No se encontraron posts con ese tag.")
                else:
                    listar_posts(resultados)

        # Opción 4: validar posts
        elif opcion == 4:
            validar_posts(posts)

        # Opción 5: salir del programa
        elif opcion == 5:
            print("Saliendo... ¡Hasta luego!")
            break

        else:
            print("Opción inválida, intenta de nuevo.")
