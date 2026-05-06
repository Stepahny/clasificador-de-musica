# SistemaMusica

Gestión de usuarios y catálogo musical con Python y MySQL. Proyecto pedagógico con fines prácticos.

## Requisitos

- Python 3.10+
- MySQL 8.0+
- pip install -r requirements.txt

## Instalación

1. Clona el repositorio
2. Copia `.env.example` → `.env` y llena tus credenciales
3. Importa la base de datos: `mysql -u root -p < musica.sql`
4. Ejecuta: `python main.py`

## Estructura del proyecto

- `database.py` — conexión a MySQL (lee credenciales del .env)
- `modelo.py`   — clases de datos (Usuario, Cancion, etc.)
- `repositorio.py` — operaciones CRUD
- `servicios.py`   — lógica de negocio
- `main.py`        — punto de entrada

## Variables de entorno

Ver `.env.example` para la lista completa de variables requeridas.

## Autor

Stepahny Martínez 2026