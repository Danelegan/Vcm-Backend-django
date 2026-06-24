# Vcm-Backend-django

Avanze de backend con django

## Evidencia del Servidor
Aqui se ve el servidor backend corriendo correctamente:

![Servidor Corriendo](./img/Levantar%20servidor.jpeg)
![Añadir materiales](./img/2ev.jpeg)
![seleccion de zonas](./img/3ev.jpeg)
![Administracion de usuarios](./img/4ev.jpeg)
![Agregar usuarios nuevos](./img/5ev.jpeg)
![Django Rest Framework](./img/evidencias.jpeg)

# VCM Cencosud - Backend API 

Este repositorio contiene la API RESTful y la capa de persistencia de datos para el sistema de Mapa de Calor y monitoreo de tráfico en tienda de la Solemne 2 Fronted. Construido con Django y Django REST Framework, siguiendo una arquitectura de N-capas.

## Tecnologias Utilizadas
* **Python 3.11**
* **Django & Django REST Framework**
* **SQLite** (Base de datos relacional)
* **Conda** (Gestión de entornos virtuales)

## Guía de Instalación y Ejecución

Para levantar este servidor localmente y asegurar compatibilidad de dependencias, sigue estos pasos utilizando la terminal de **Anaconda Prompt (Miniconda3)**:

### 1. Clonar el repositorio e ingresar a la carpeta
git clone <URL_DEL_REPOSITORIO>
cd vcm-backend-django

### 2. Crear y clonar entorno virtual
conda create --name vcm_backend python=3.11
conda activate vcm_backend

### 3. Instalar dependencias 
pip install django djangorestframework django-cors-headers

### 4. Configurar base de datos (migraciones)
python manage.py migrate

### 5. Levantar servidor 
python manage.py runserver

### El banckend estara disponible en "http://127.0.0.1:8000/"

Equipo de Desarrollo

-Daniel Martínez

-Iñaki Azkue

-Jorge Hormazabal

-Lucas Maldonado

-isadora Cortes

