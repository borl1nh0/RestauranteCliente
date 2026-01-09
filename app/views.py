from django.shortcuts import render

# Create your views here.
import requests
from django.core import serializers

def restaurante_lista_api (request):
    # Obtenemos todos los restaurantes.
    response = requests.get('http://127.0.0.1:8000/api/v1/restaurantes/')
    # Transformamo la respuesta en JSON.
    restaurantes = response.json()
    return render(request, 'lista.html', {'restaurantes': restaurantes})