# mapa-da-dengue
 Mapa da Dengue desenvolvido utilizando Python, Django, SQLite e Leaflet.js
 
## Passo a passo do Desenvolvimento:
### Configuração do Ambiente

(1) Instalar venv
sudo apt install python3.12-venv

(2) Abrir o terminal na pasta do projeto

(3) Cria a pasta do ambiente virtual
python3 -m venv venv

(4) Ativa o venv:
source venv/bin/activate

(5) Dentro do venv, instalar o Django e dar o start no projeto:
pip install django
django-admin startproject mapadadengue

(6) Entrar na pasta criada (mapadadengue) e dar start ao App:
cd mapadadengue/
python manage.py startapp core

(7) No arquivo mapadadengue/settings.py, adicione 'core', dentro da lista INSTALLED_APPS.


### Criação do Banco de Dados e adição de alguns registros

(1) Em core/models.py adicionar o arquivo modelo para a criação do Banco de Dados:

from django.db import models

class dengueSpots(models.Model):
    TYPES = [
        ('1', 'Foco de Mosquito'),
        ('2', 'Caso Suspeito'),
        ('3', 'Caso Confirmado'),
    ]
    title = models.CharField(max_length=100)
    type_location = models.CharField(max_length=3, choices=TYPES, default='FOCUS')
    latitude = models.FloatField()
    longitude = models.FloatField()
    description = models.TextField(blank=True)
    registration_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.type_location} - {self.title}"
        
(2) Após salvar o arquivo, executar os seguintes comandos para criação do Banco:
python manage.py makemigrations
python manage.py migrate

(3) Configurar o papel do admin no Django Admin (core/admin.py):
from django.contrib import admin
from .models import dengueSpots

admin.site.register(dengueSpots)

(4) Criar o superusuário no terminal e informe os dados solicitados:
python manage.py createsuperuser

(5) Inicie o servidor para cadastrar os pontos pelo Localhost:
python manage.py runserver

(6) Abra no navegador a página do administrador e faça o login:
http://127.0.0.1:8080/admin

(7) Após o Login realize o registro de alguns pontos.


### Criação do site com Mapa (etapa backend)

(1) Crie a View que entrega ao JS os dados para preenchimento do mapa em core/views.py
from django.shortcuts import render
from django.http import JsonResponse
from .models import dengueSpots

def map_page(request):
    spots = dengueSpots.objects.all().order_by('-registration_date')[:10]
    return render(request, 'mapa.html', {'spots_sidebar': spots})

def api_spots(request):
    spots = dengueSpots.objects.all()
    spots_data = []
    for spot in spots:
        spots_data.append({
            'title': spot.title,
            'type': spot.type_location,
            'lat': spot.latitude,
            'lng': spot.longitude,
            'description': spot.description
        })
    return JsonResponse(spots_data, safe=False)


(2) Configure as rotas no arquivo mapadadengue/urls.py
from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.register),
    path('', views.map_page, name='map'),
    path('api/pontos/', views.api_spots, name='api_spots'),
]


### Criação do site com Mapa (etapa frontend)

(1) Crie a pasta templates dentro de core.
(2) Crie o arquivo mapa.html dentro de templates.
(3) Utilize a biblioteca Leaflet.js para criar o mapa, conforme o exemplo.
(4) Organize o projeto acrescentando a pasta static dentro do core.
(5) Crie as subpastas necessárias dentro de static para a devida organização do projeto (css, js, img).
(6) Para verificar o documento HTML e o restante dos arquivos utilizados, acesse as pastas template e static dentro do core.

## Obrigada pela atenção!


