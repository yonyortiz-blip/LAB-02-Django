from django.shortcuts import render, redirect
from .models import obtener_libros, agregar_libro
from .forms import LibroForm


def lista_libros(request):
    libros = obtener_libros()
    return render(request, 'library/lista_libros.html', {'libros': libros})


def crear_libro(request):
    if request.method == 'POST':
        form = LibroForm(request.POST)
        if form.is_valid():
            libro = form.cleaned_data
            agregar_libro(libro)
            return redirect('lista_libros')
    else:
        form = LibroForm()
    return render(request, 'library/crear_libro.html', {'form': form})