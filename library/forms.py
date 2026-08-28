from django import forms


class LibroForm(forms.Form):
    titulo = forms.CharField(
        max_length=200,
        label='Título',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título del libro'}),
    )
    autor = forms.CharField(
        max_length=150,
        label='Autor',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del autor'}),
    )
    isbn = forms.CharField(
        max_length=20,
        label='ISBN',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ISBN (ej: 978-84-376-0494-7)'}),
    )
    anio_publicacion = forms.IntegerField(
        label='Año de publicación',
        min_value=1000,
        max_value=2100,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Año de publicación'}),
    )
    genero = forms.CharField(
        max_length=100,
        label='Género',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Género literario'}),
    )
    disponible = forms.BooleanField(
        label='Disponible para préstamo',
        required=False,
        initial=True,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
    )