"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('sobre_nos',views.sobre_nos,name="sobre_nos"),
    path('gestao',views.gestao,name="gestao"),
    path('equipes',views.equipes,name="equipes"),
    path('jogos', views.jogos, name="jogos"),
    path('noticias', views.noticias, name="noticias"),
    path('eventos', views.eventos, name="eventos"),
    path('equipes/<str:nome_esporte>', views.equipe, name="equipe"),
    path('noticias/<int:id_noticia>', views.noticia, name="noticia"),
    path('contato', views.contato, name="contato"),
    path('eventos/<int:evento_id>/fotos/', views.fotos_evento, name="fotos_evento"),
    path('produtos', views.produtos, name="produtos"),
    path('desenvolvimento', views.equipe_desenvolvimento, name="equipe_desenvolvimento"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
