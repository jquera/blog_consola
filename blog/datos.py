# Diccionario con la información del autor
perfil_autor = {
    "nombre": "Ana López",
    "bio": "Desarrolladora web y creadora de contenido sobre programación.",
    "especialidad": "Python y Django",
    "redes_sociales": ["@ana_dev", "@ana_python"]
}

estados_post = ("borrador", "publicado", "archivado")

etiquetas_blog = {"Python", "Django", "Web", "Backend", "Python"}

posts = [
    {
        "id": 1,
        "titulo": "Primeros pasos con Python",
        "contenido": "En este post veremos cómo empezar a programar con Python.",
        "autor": perfil_autor,
        "tags": ["Python", "Principiantes"],
        "estado": "publicado"
    },
    {
        "id": 2,
        "titulo": "Qué es Django",
        "contenido": "Django es un framework web creado con Python.",
        "autor": perfil_autor,
        "tags": ["Python", "Django", "Web"],
        "estado": "borrador"
    },
    {
        "id": 3,
        "titulo": "Organizando datos con listas",
        "contenido": "Las listas permiten guardar varios elementos en una sola variable.",
        "autor": perfil_autor,
        "tags": ["Python", "Listas"],
        "estado": "archivado"
    },
    # Post incompleto para probar la validación: le falta el contenido
    {
        "id": 4,
        "titulo": "Funciones en Python",
        "autor": perfil_autor,
        "tags": ["Python"],
        "estado": "borrador"
    },
    # Post con error para probar la validación: título vacío
    {
        "id": 5,
        "titulo": "",
        "contenido": "Este post no tiene título.",
        "autor": perfil_autor,
        "tags": ["Web"],
        "estado": "publicado"
    }
]
