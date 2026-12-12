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
    path('django-admin/', admin.site.urls),
    path('admin/', views.admin_login, name='admin_login'),
    path('admin/home/', views.admin_home, name='admin_home'),
    path('admin/sair/', views.admin_logout, name='admin_logout'),
    path('admin/gestao/', views.admin_gestores, name='admin_gestores'),
    path('admin/gestao/novo/', views.admin_gestor_novo, name='admin_gestor_novo'),
    path('admin/gestao/<int:pk>/editar/', views.admin_gestor_editar, name='admin_gestor_editar'),
    path('admin/gestao/<int:pk>/excluir/', views.admin_gestor_excluir, name='admin_gestor_excluir'),
    path('admin/esportes/', views.admin_esportes, name='admin_esportes'),
    path('admin/esportes/novo/', views.admin_esporte_novo, name='admin_esporte_novo'),
    path('admin/esportes/<int:pk>/editar/', views.admin_esporte_editar, name='admin_esporte_editar'),
    path('admin/esportes/<int:pk>/excluir/', views.admin_esporte_excluir, name='admin_esporte_excluir'),
    path('admin/jogos/', views.admin_jogos, name='admin_jogos'),
    path('admin/jogos/novo/', views.admin_jogo_novo, name='admin_jogo_novo'),
    path('admin/jogos/<int:pk>/editar/', views.admin_jogo_editar, name='admin_jogo_editar'),
    path('admin/jogos/<int:pk>/excluir/', views.admin_jogo_excluir, name='admin_jogo_excluir'),
    path('admin/figurinhas/', views.admin_figurinhas, name='admin_figurinhas'),
    path('admin/figurinhas/nova/', views.admin_figurinha_nova, name='admin_figurinha_nova'),
    path('admin/figurinhas/<int:pk>/editar/', views.admin_figurinha_editar, name='admin_figurinha_editar'),
    path('admin/figurinhas/<int:pk>/excluir/', views.admin_figurinha_excluir, name='admin_figurinha_excluir'),
    path('admin/noticias/', views.admin_noticias, name='admin_noticias'),
    path('admin/noticias/nova/', views.admin_noticia_nova, name='admin_noticia_nova'),
    path('admin/noticias/<int:pk>/editar/', views.admin_noticia_editar, name='admin_noticia_editar'),
    path('admin/noticias/<int:pk>/excluir/', views.admin_noticia_excluir, name='admin_noticia_excluir'),
    path('admin/eventos/', views.admin_eventos, name='admin_eventos'),
    path('admin/eventos/novo/', views.admin_evento_novo, name='admin_evento_novo'),
    path('admin/eventos/<int:pk>/editar/', views.admin_evento_editar, name='admin_evento_editar'),
    path('admin/eventos/<int:pk>/excluir/', views.admin_evento_excluir, name='admin_evento_excluir'),
    path('admin/produtos/', views.admin_produtos, name='admin_produtos'),
    path('admin/produtos/novo/', views.admin_produto_novo, name='admin_produto_novo'),
    path('admin/produtos/<int:pk>/editar/', views.admin_produto_editar, name='admin_produto_editar'),
    path('admin/produtos/<int:pk>/excluir/', views.admin_produto_excluir, name='admin_produto_excluir'),
    path('admin/fotos/', views.admin_fotos, name='admin_fotos'),
    path('admin/fotos/nova/', views.admin_foto_nova, name='admin_foto_nova'),
    path('admin/fotos/<int:pk>/editar/', views.admin_foto_editar, name='admin_foto_editar'),
    path('admin/fotos/<int:pk>/excluir/', views.admin_foto_excluir, name='admin_foto_excluir'),
    path('admin/seletivas/', views.admin_seletivas, name='admin_seletivas'),
    path('admin/seletivas/nova/', views.admin_seletiva_nova, name='admin_seletiva_nova'),
    path('admin/seletivas/<int:pk>/editar/', views.admin_seletiva_editar, name='admin_seletiva_editar'),
    path('admin/seletivas/<int:pk>/excluir/', views.admin_seletiva_excluir, name='admin_seletiva_excluir'),
    path('admin/tags/', views.admin_tags, name='admin_tags'),
    path('admin/tags/nova/', views.admin_tag_nova, name='admin_tag_nova'),
    path('admin/tags/criar-inline/', views.admin_tag_criar_inline, name='admin_tag_criar_inline'),
    path('admin/tags/<int:pk>/editar/', views.admin_tag_editar, name='admin_tag_editar'),
    path('admin/tags/<int:pk>/excluir/', views.admin_tag_excluir, name='admin_tag_excluir'),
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
