### Steps
1. Crear el entorno virtual
```bash
python -m venv env
```
2. Activar el entorno virtual
```bash
# En Windows
.\env\Scripts\activate
# En macOS/Linux
source env/bin/activate
```
3. Instalar las dependencias
```bash
pip install django djangorestframework django-filter psycopg2-binary
```
4. Crear el proyecto Django
```bash
django-admin startproject myproject
```
5. Correr la aplicación Django
```bash
cd myproject
python manage.py runserver
```
6. Crear una aplicación dentro del proyecto
```bash
python manage.py startapp myapp
```