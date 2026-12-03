# Blog por consola

Programa en Python para listar, buscar, filtrar, crear y validar los posts de un blog. Los posts se guardan en un archivo JSON.

## Cómo ejecutarlo

1. Tener instalado Python 3.
2. Abrir una terminal en la carpeta del proyecto (donde está `main.py`).
3. Ejecutar:

```
python main.py
```

## Organización del proyecto

```
blog_consola/
├── main.py
├── README.md
├── posts.json
└── blog/
    ├── __init__.py
    ├── datos.py
    ├── menu.py
    ├── modelos.py
    ├── operaciones.py
    └── validaciones.py
```

- `main.py`: crea el blog, carga los posts y coordina el menú.
- `blog/datos.py`: datos base, carga y guardado de `posts.json`.
- `blog/menu.py`: muestra el menú y pide los datos al usuario.
- `blog/modelos.py`: clases del sistema.
- `blog/operaciones.py`: buscar, filtrar y crear posts desde el menú.
- `blog/validaciones.py`: reglas para validar los posts.

## Clases

- `Autor`: guarda el nombre, la bio, la especialidad y las redes sociales.
- `Post`: representa una publicación. Su autor es un objeto `Autor`.
- `Blog`: tiene la lista de objetos `Post` y los métodos para listar, buscar, filtrar, agregar y validar.

## Cómo se guarda y carga la información

- Al iniciar, `cargar_posts()` lee `posts.json` y el blog convierte cada diccionario en un objeto `Post` con su `Autor`.
- Al elegir "Guardar posts en JSON", cada objeto se convierte en diccionario con `a_diccionario()` y se escribe en el archivo.
- Los posts nuevos se guardan solo al usar esa opción.
- Si el archivo no existe, está vacío o es inválido, el programa avisa y empieza sin posts. En ese caso, guardar reemplaza el contenido anterior.

## Opciones del menú

1. Listar posts
2. Buscar por título
3. Filtrar por tag
4. Crear nuevo post
5. Validar posts
6. Guardar posts en JSON
7. Salir

Los posts 4 y 5 tienen errores a propósito para probar la validación.

## Cambios respecto a la entrega anterior

- Se agregó `blog/modelos.py` con las clases `Autor`, `Post` y `Blog`.
- Los posts pasaron de `datos.py` a `posts.json`.
- Se agregaron las opciones para crear y guardar posts.
