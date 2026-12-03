# Blog por consola

Programa en Python que permite listar los posts de un blog, buscarlos por título, filtrarlos por tag y validar su información.

## Cómo ejecutarlo

1. Tener instalado Python 3.
2. Abrir una terminal en la carpeta `blog_consola` (donde está `main.py`).
3. Ejecutar:

```
python main.py
```

## Organización del proyecto

```
blog_consola/
├── main.py
├── README.md
└── blog/
    ├── __init__.py
    ├── datos.py
    ├── menu.py
    ├── operaciones.py
    └── validaciones.py
```

## Responsabilidad de cada archivo

- `main.py`: archivo que se ejecuta. Importa las funciones y coordina el menú.
- `blog/__init__.py`: indica que la carpeta `blog` es un paquete.
- `blog/datos.py`: datos del autor, estados, etiquetas y posts.
- `blog/menu.py`: muestra el menú y pide los datos al usuario.
- `blog/operaciones.py`: lista, busca y filtra los posts.
- `blog/validaciones.py`: revisa que cada post esté correcto.

## Opciones del menú

1. Listar posts
2. Buscar por título
3. Filtrar por tag
4. Validar posts
5. Salir

Los posts 4 y 5 tienen errores a propósito para probar la validación.
