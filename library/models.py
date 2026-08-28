LIBROS = [
    {
        'id': 1,
        'titulo': 'Cien años de soledad',
        'autor': 'Gabriel García Márquez',
        'isbn': '978-84-376-0494-7',
        'anio_publicacion': 1967,
        'genero': 'Realismo mágico',
        'disponible': True,
    },
    {
        'id': 2,
        'titulo': 'El principito',
        'autor': 'Antoine de Saint-Exupéry',
        'isbn': '978-84-7888-989-7',
        'anio_publicacion': 1943,
        'genero': 'Fábula',
        'disponible': True,
    },
    {
        'id': 3,
        'titulo': '1984',
        'autor': 'George Orwell',
        'isbn': '978-84-9989-094-4',
        'anio_publicacion': 1949,
        'genero': 'Distopía',
        'disponible': False,
    },
    {
        'id': 4,
        'titulo': 'Don Quijote de la Mancha',
        'autor': 'Miguel de Cervantes',
        'isbn': '978-84-9105-032-3',
        'anio_publicacion': 1605,
        'genero': 'Novela clásica',
        'disponible': True,
    },
    {
        'id': 5,
        'titulo': 'Rayuela',
        'autor': 'Julio Cortázar',
        'isbn': '978-84-376-0494-7',
        'anio_publicacion': 1963,
        'genero': 'Novela experimental',
        'disponible': True,
    },
]


def obtener_libros():
    return LIBROS


def agregar_libro(libro):
    nuevo_id = max(l['id'] for l in LIBROS) + 1
    libro['id'] = nuevo_id
    LIBROS.append(libro)
    return libro