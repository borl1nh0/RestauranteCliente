from django.urls import path
from . import views

urlpatterns = [
    path('restaurantes/', views.restaurante_lista_api, name='restaurante_lista_api'),
]