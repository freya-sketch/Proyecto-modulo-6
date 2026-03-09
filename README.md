# Sistema de Gestión de Proyectos - Django

Este proyecto permite gestionar proyectos y tareas de forma eficiente.

## Instalación

1. Clonar el repositorio.
2. Crear entorno virtual: `python -m venv venv`.
3. Activar el entorno virtual: `venv\Scripts\activate`
4. instalar Django: `pip install django`
5. Ejecutar migraciones:
   `python manage.py makemigrations`
   `python manage.py migrate`
6. Iniciar servidor: `python manage.py runserver`.

## Funcionalidades

- Registro y autenticación de usuarios.
- Creación de proyectos y tareas vinculadas.
- Panel administrativo personalizado.

## Pruebas Unitarias

`python manage.py test`
