<<<<<<< HEAD
# Biblioteca - Laboratorio Django

## Problemática (Ejercicio 1)
Sistema de gestión para una biblioteca de barrio que permite administrar el catálogo de libros, registrar nuevos ejemplares y consultar su disponibilidad para préstamo. Usuarios: bibliotecarios y personal administrativo que necesitan un control sencillo sin complejidad de base de datos.

## Requisitos Funcionales (Ejercicio 2)
1. El sistema debe permitir listar todos los libros del catálogo con sus datos completos.
2. El sistema debe mostrar el estado de disponibilidad de cada libro (disponible/prestado).
3. El usuario debe poder registrar un nuevo libro ingresando título, autor, ISBN, año, género y disponibilidad.
4. El sistema debe validar que los campos obligatorios estén completos y que el año sea válido.
5. Al crear un libro, el sistema debe agregarlo al catálogo y redirigir al listado actualizado.
6. El sistema debe mantener los datos en memoria durante la ejecución del servidor.

## Modelo de Datos (Ejercicio 3)
**Entidad principal: Libro**

| Campo | Tipo | Obligatorio | Justificación |
|-------|------|-------------|---------------|
| id | Integer | Sí | Identificador único autoincremental |
| titulo | String(200) | Sí | Nombre del libro, requerido para identificación |
| autor | String(150) | Sí | Autor del libro, requerido para catálogo |
| isbn | String(20) | Sí | Código estándar internacional, único por edición |
| anio_publicacion | Integer | Sí | Año de publicación, para ordenamiento histórico |
| genero | String(100) | Sí | Clasificación temática del libro |
| disponible | Boolean | No (default=True) | Estado de préstamo, por defecto disponible |

## Instalación y Ejecución

```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar migraciones (aunque no se use BD, Django lo requiere)
python manage.py migrate

# Crear superusuario (opcional)
python manage.py createsuperuser

# Ejecutar servidor
python manage.py runserver
```

## Estructura del Proyecto
```
config/           # Configuración del proyecto Django
core/             # App principal (página de inicio)
library/          # App de gestión de biblioteca
    models.py     # Datos estáticos en memoria (LIBROS + funciones)
    forms.py      # Formulario LibroForm (forms.Form)
    views.py      # Vistas: lista_libros, crear_libro
    urls.py       # URLs de la app library
templates/
    base.html     # Template base con Bootstrap 5
    core/home.html
    library/lista_libros.html
    library/crear_libro.html
```

## Flujo MVT (Ejercicio 9)

### Request → URL → View → Model → Template → Response

1. **Request**: Usuario accede a `/library/`
2. **URL**: `config/urls.py` → `include('library.urls')` → `path('', views.lista_libros)`
3. **View**: `library/views.py:lista_libros()` llama a `obtener_libros()` del modelo
4. **Model**: `library/models.py:obtener_libros()` retorna la lista `LIBROS` en memoria
5. **Template**: `library/lista_libros.html` hereda de `base.html` y renderiza la tabla
6. **Response**: HTML servido al navegador

### Creación de libro:
1. **Request**: POST a `/library/crear/` con datos del formulario
2. **URL**: `library/urls.py` → `path('crear/', views.crear_libro)`
3. **View**: `crear_libro()` valida `LibroForm`, si válido llama `agregar_libro()`
4. **Model**: `agregar_libro()` asigna ID autoincremental y hace `append` a `LIBROS`
5. **Redirect**: `redirect('lista_libros')` → nuevo GET a `/library/`
6. **Response**: Listado actualizado con el nuevo libro

### Convivencia con core
- Ambas apps (`core` y `library`) están en `INSTALLED_APPS`
- `config/urls.py` incluye ambas: `path('', include('core.urls'))` y `path('library/', include('library.urls'))`
- Comparten `base.html` y configuración global (settings, BD, static files)
- Cada app tiene sus propios `models.py`, `views.py`, `urls.py`, `forms.py`, templates
- No hay acoplamiento entre apps; se comunican solo via URLs nombradas

## Notas Importantes
- **Sin base de datos**: Los libros se almacenan en una lista Python en `models.py`. Al reiniciar el servidor, los libros agregados se pierden (comportamiento esperado).
- **Sin migraciones**: No se ejecutan `makemigrations`/`migrate` para la app library.
- **Sin admin**: No se registra el modelo en `admin.py` porque no hay modelo de BD.

## Capturas de Pantalla (Ejercicio 9)
*Las capturas deben agregarse manualmente documentando:*
1. Listado inicial con 5 libros de ejemplo
2. Formulario de creación completado
3. Listado actualizado con el nuevo libro (ID 6)

## Autor
Equipo de laboratorio - Django MVT
=======
# LAB-02-Django
>>>>>>> c3efee1f304dc00e03c14502f32fceb0198aa29c
