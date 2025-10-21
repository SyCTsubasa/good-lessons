from django.shortcuts import render
from .models import Clase

def lista_clases(request):
    clases = Clase.objects.filter(activa=True)
    return render(request, 'clases/lista_clases.html', {'clases': clases})