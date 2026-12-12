from django.shortcuts import render, redirect, get_object_or_404
from .models import Esporte, Figurinha, Gestor, Jogo, Noticia, Evento, Foto, Produto, Seletiva, Tag
from django.core.paginator import Paginator
from .filters import JogoFilter
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import user_passes_test
from django.views.decorators.http import require_POST
from django.db import transaction
from django.utils import timezone
from django.http import JsonResponse
from .forms import EsporteForm, EventoForm, FigurinhaForm, FotoForm, GestorForm, JogoForm, NoticiaForm, ProdutoForm, SeletivaForm, TagForm


superuser_required = user_passes_test(
    lambda user: user.is_authenticated and user.is_superuser,
    login_url='/admin/',
)


def admin_login(request):
    if request.user.is_authenticated and request.user.is_superuser:
        return redirect('admin_home')

    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        if form.get_user().is_superuser:
            login(request, form.get_user())
            return redirect('admin_home')
        form.add_error(None, 'Acesso permitido apenas para superusuários.')

    return render(request, 'admin_login.html', {'form': form})


@superuser_required
def admin_home(request):
    return render(request, 'admin_home.html')


@require_POST
def admin_logout(request):
    logout(request)
    return redirect('admin_login')


@superuser_required
def admin_gestores(request):
    gestores = Gestor.objects.all().order_by('funcao', 'nome')
    return render(request, 'admin_gestores.html', {'gestores': gestores})


@superuser_required
def admin_gestor_novo(request):
    form = GestorForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_gestores')
    return render(request, 'admin_gestor_form.html', {'form': form, 'titulo': 'Adicionar pessoa'})


@superuser_required
def admin_gestor_editar(request, pk):
    gestor = get_object_or_404(Gestor, pk=pk)
    form = GestorForm(request.POST or None, request.FILES or None, instance=gestor)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_gestores')
    return render(request, 'admin_gestor_form.html', {
        'form': form, 'gestor': gestor, 'titulo': 'Editar pessoa',
    })


@superuser_required
def admin_gestor_excluir(request, pk):
    gestor = get_object_or_404(Gestor, pk=pk)
    if request.method == 'POST':
        gestor.delete()
        return redirect('admin_gestores')
    return render(request, 'admin_gestor_excluir.html', {'gestor': gestor})


@superuser_required
def admin_esportes(request):
    esportes = Esporte.objects.all().order_by('nome')
    return render(request, 'admin_esportes.html', {'esportes': esportes})


@superuser_required
def admin_esporte_novo(request):
    form = EsporteForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_esportes')
    return render(request, 'admin_esporte_form.html', {'form': form, 'titulo': 'Adicionar esporte'})


@superuser_required
def admin_esporte_editar(request, pk):
    esporte = get_object_or_404(Esporte, pk=pk)
    form = EsporteForm(request.POST or None, request.FILES or None, instance=esporte)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_esportes')
    return render(request, 'admin_esporte_form.html', {
        'form': form, 'esporte': esporte, 'titulo': 'Editar esporte',
    })


@superuser_required
def admin_esporte_excluir(request, pk):
    esporte = get_object_or_404(Esporte, pk=pk)
    if request.method == 'POST':
        esporte.delete()
        return redirect('admin_esportes')
    return render(request, 'admin_esporte_excluir.html', {'esporte': esporte})


@superuser_required
def admin_jogos(request):
    jogos = Jogo.objects.all().order_by('-data_hora', '-pk')
    return render(request, 'admin_jogos.html', {'jogos': jogos})


@superuser_required
def admin_jogo_novo(request):
    form = JogoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_jogos')
    return render(request, 'admin_jogo_form.html', {'form': form, 'titulo': 'Adicionar jogo'})


@superuser_required
def admin_jogo_editar(request, pk):
    jogo = get_object_or_404(Jogo, pk=pk)
    form = JogoForm(request.POST or None, instance=jogo)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_jogos')
    return render(request, 'admin_jogo_form.html', {'form': form, 'titulo': 'Editar jogo'})


@superuser_required
def admin_jogo_excluir(request, pk):
    jogo = get_object_or_404(Jogo, pk=pk)
    if request.method == 'POST':
        jogo.delete()
        return redirect('admin_jogos')
    return render(request, 'admin_jogo_excluir.html', {'jogo': jogo})


@superuser_required
def admin_figurinhas(request):
    figurinhas = Figurinha.objects.select_related('esporte').order_by('esporte__nome', '-pk')
    return render(request, 'admin_figurinhas.html', {'figurinhas': figurinhas})


@superuser_required
def admin_figurinha_nova(request):
    form = FigurinhaForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_figurinhas')
    return render(request, 'admin_figurinha_form.html', {
        'form': form, 'titulo': 'Adicionar figurinha',
    })


@superuser_required
def admin_figurinha_editar(request, pk):
    figurinha = get_object_or_404(Figurinha, pk=pk)
    form = FigurinhaForm(request.POST or None, request.FILES or None, instance=figurinha)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_figurinhas')
    return render(request, 'admin_figurinha_form.html', {
        'form': form, 'figurinha': figurinha, 'titulo': 'Editar figurinha',
    })


@superuser_required
def admin_figurinha_excluir(request, pk):
    figurinha = get_object_or_404(Figurinha, pk=pk)
    if request.method == 'POST':
        figurinha.delete()
        return redirect('admin_figurinhas')
    return render(request, 'admin_figurinha_excluir.html', {'figurinha': figurinha})


@superuser_required
def admin_noticias(request):
    noticias = Noticia.objects.prefetch_related('tags').order_by('-data', '-pk')
    return render(request, 'admin_noticias.html', {'noticias': noticias})


@superuser_required
def admin_noticia_nova(request):
    form = NoticiaForm(request.POST or None, request.FILES or None,
                       initial={'data': timezone.now()} if request.method == 'GET' else None)
    if request.method == 'POST' and form.is_valid():
        with transaction.atomic():
            form.save()
        return redirect('admin_noticias')
    return render(request, 'admin_noticia_form.html', {
        'form': form, 'titulo': 'Adicionar notícia', 'tem_tags': Tag.objects.exists(),
    })


@superuser_required
def admin_noticia_editar(request, pk):
    noticia = get_object_or_404(Noticia, pk=pk)
    form = NoticiaForm(request.POST or None, request.FILES or None, instance=noticia)
    if request.method == 'POST' and form.is_valid():
        with transaction.atomic():
            form.save()
        return redirect('admin_noticias')
    return render(request, 'admin_noticia_form.html', {
        'form': form, 'titulo': 'Editar notícia', 'noticia': noticia,
        'tem_tags': Tag.objects.exists(),
    })


@superuser_required
def admin_noticia_excluir(request, pk):
    noticia = get_object_or_404(Noticia, pk=pk)
    if request.method == 'POST':
        noticia.delete()
        return redirect('admin_noticias')
    return render(request, 'admin_noticia_excluir.html', {'noticia': noticia})


@superuser_required
def admin_eventos(request):
    eventos = Evento.objects.select_related('tag').order_by('-data_hora', '-pk')
    return render(request, 'admin_eventos.html', {'eventos': eventos})


@superuser_required
def admin_evento_novo(request):
    form = EventoForm(
        request.POST or None, request.FILES or None,
        initial={'data_hora': timezone.now()} if request.method == 'GET' else None,
    )
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_eventos')
    return render(request, 'admin_evento_form.html', {
        'form': form, 'titulo': 'Adicionar evento',
    })


@superuser_required
def admin_evento_editar(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    form = EventoForm(request.POST or None, request.FILES or None, instance=evento)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_eventos')
    return render(request, 'admin_evento_form.html', {
        'form': form, 'evento': evento, 'titulo': 'Editar evento',
    })


@superuser_required
def admin_evento_excluir(request, pk):
    evento = get_object_or_404(Evento.objects.prefetch_related('fotos'), pk=pk)
    if request.method == 'POST':
        evento.delete()
        return redirect('admin_eventos')
    return render(request, 'admin_evento_excluir.html', {'evento': evento})


@superuser_required
def admin_produtos(request):
    produtos = Produto.objects.order_by('nome', 'pk')
    return render(request, 'admin_produtos.html', {'produtos': produtos})


@superuser_required
def admin_produto_novo(request):
    form = ProdutoForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_produtos')
    return render(request, 'admin_produto_form.html', {
        'form': form, 'titulo': 'Adicionar produto',
    })


@superuser_required
def admin_produto_editar(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    form = ProdutoForm(request.POST or None, request.FILES or None, instance=produto)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_produtos')
    return render(request, 'admin_produto_form.html', {
        'form': form, 'produto': produto, 'titulo': 'Editar produto',
    })


@superuser_required
def admin_produto_excluir(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    if request.method == 'POST':
        produto.delete()
        return redirect('admin_produtos')
    return render(request, 'admin_produto_excluir.html', {'produto': produto})


@superuser_required
def admin_fotos(request):
    fotos = Foto.objects.select_related('evento', 'esporte').order_by('-pk')
    return render(request, 'admin_fotos.html', {'fotos': fotos})


@superuser_required
def admin_foto_nova(request):
    form = FotoForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_fotos')
    return render(request, 'admin_foto_form.html', {
        'form': form, 'titulo': 'Adicionar foto',
    })


@superuser_required
def admin_foto_editar(request, pk):
    foto = get_object_or_404(Foto, pk=pk)
    form = FotoForm(request.POST or None, request.FILES or None, instance=foto)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_fotos')
    return render(request, 'admin_foto_form.html', {
        'form': form, 'foto': foto, 'titulo': 'Editar foto',
    })


@superuser_required
def admin_foto_excluir(request, pk):
    foto = get_object_or_404(Foto.objects.select_related('evento', 'esporte'), pk=pk)
    if request.method == 'POST':
        foto.delete()
        return redirect('admin_fotos')
    return render(request, 'admin_foto_excluir.html', {'foto': foto})


@superuser_required
def admin_seletivas(request):
    seletivas = Seletiva.objects.select_related('esporte').order_by('-data', 'esporte__nome')
    return render(request, 'admin_seletivas.html', {'seletivas': seletivas})


@superuser_required
def admin_seletiva_nova(request):
    form = SeletivaForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_seletivas')
    return render(request, 'admin_seletiva_form.html', {
        'form': form, 'titulo': 'Adicionar seletiva',
    })


@superuser_required
def admin_seletiva_editar(request, pk):
    seletiva = get_object_or_404(Seletiva, pk=pk)
    form = SeletivaForm(request.POST or None, instance=seletiva)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_seletivas')
    return render(request, 'admin_seletiva_form.html', {
        'form': form, 'titulo': 'Editar seletiva', 'seletiva': seletiva,
    })


@superuser_required
def admin_seletiva_excluir(request, pk):
    seletiva = get_object_or_404(Seletiva.objects.select_related('esporte'), pk=pk)
    if request.method == 'POST':
        seletiva.delete()
        return redirect('admin_seletivas')
    return render(request, 'admin_seletiva_excluir.html', {'seletiva': seletiva})


@superuser_required
def admin_tags(request):
    tags = Tag.objects.all().order_by('nome')
    return render(request, 'admin_tags.html', {'tags': tags})


@superuser_required
def admin_tag_nova(request):
    form = TagForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_tags')
    return render(request, 'admin_tag_form.html', {'form': form, 'titulo': 'Adicionar tag'})


@superuser_required
@require_POST
def admin_tag_criar_inline(request):
    form = TagForm(request.POST)
    if form.is_valid():
        tag = form.save()
        return JsonResponse({'id': tag.pk, 'nome': tag.nome}, status=201)
    return JsonResponse({'errors': form.errors.get('nome', [])}, status=400)


@superuser_required
def admin_tag_editar(request, pk):
    tag = get_object_or_404(Tag, pk=pk)
    form = TagForm(request.POST or None, instance=tag)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admin_tags')
    return render(request, 'admin_tag_form.html', {'form': form, 'titulo': 'Editar tag'})


@superuser_required
def admin_tag_excluir(request, pk):
    tag = get_object_or_404(Tag, pk=pk)
    evento_vinculado = Evento.objects.filter(tag=tag).first()
    if request.method == 'POST' and not evento_vinculado:
        tag.delete()
        return redirect('admin_tags')
    return render(request, 'admin_tag_excluir.html', {
        'tag': tag, 'evento_vinculado': evento_vinculado,
    }, status=400 if request.method == 'POST' else 200)

def jogos(request):
    # ==========================================
    # 1. LÓGICA DOS JOGOS
    # ==========================================
    queryset = Jogo.objects.all().order_by('-data_hora')

    filterset = JogoFilter(request.GET, queryset=queryset)
    jogos_filtrados = filterset.qs

    paginator = Paginator(jogos_filtrados, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    filtros_ativos = {
        k: v for k, v in request.GET.items()
        if k in ('competicao', 'edicao', 'fase_competicao', 'modalidade', 'esporte') and v
    }

    # ==========================================
    # 2. LÓGICA DAS FOTOS (CORRIGIDA)
    # ==========================================
    fotos = Foto.objects.order_by('-id') if filtros_ativos else Foto.objects.none()

    # Capturando os parâmetros que vêm da URL (?competicao=intercampi&edicao=...)
    competicao = request.GET.get('competicao')
    edicao = request.GET.get('edicao')
    fase_competicao = request.GET.get('fase_competicao')
    modalidade = request.GET.get('modalidade') or request.GET.get('esporte')

    # Aplica os filtros na Foto apenas se o parâmetro não estiver vazio
    if competicao:
        fotos = fotos.filter(competicao=competicao)  # Corrigido: sem _id

    if edicao:
        fotos = fotos.filter(edicao=edicao)

    if fase_competicao:
        fotos = fotos.filter(fase_competicao=fase_competicao)

    if modalidade:

        fotos = fotos.filter(esporte__nome=modalidade)

    # Limita em no máximo 12 fotos para o carrossel
    fotos = fotos[:12]

    # ==========================================
    # 3. CONTEXTO
    # ==========================================
    context = {
        'filter': filterset,
        'jogos': page_obj,          
        'page_obj': page_obj,       
        'is_paginated': page_obj.has_other_pages(),
        'filtros_ativos': filtros_ativos,
        'fotos': fotos,             
    }
    
    return render(request, 'jogos.html', context)

def home(request):
    noticias = Noticia.objects.all().order_by('-data')

    proximos_jogos = Jogo.objects.filter(status='marcado').order_by('data_hora')[:4]
    ultimos_jogos = Jogo.objects.filter(status='finalizado').order_by('-data_hora')[:4]

    context = {
        'noticias': noticias,
        'ultimos_jogos': ultimos_jogos,
        'proximos_jogos': proximos_jogos,
    }

    return render(request, 'home.html', context)

def sobre_nos(request):
    return render(request,'sobre_nos.html')

def gestao(request):
    gestores = Gestor.objects.all().order_by('funcao', 'nome')
    return render(request, 'gestao.html', {'gestores': gestores})

def equipes(request):
    esportes = Esporte.objects.all().order_by('nome')
    return render(request, 'equipes.html', {'esportes': esportes})

def equipe(request, nome_esporte):
    esporte = get_object_or_404(Esporte, slug=nome_esporte)
    imagens_esporte = [
        imagem for imagem in (esporte.imagem1, esporte.imagem2, esporte.imagem3)
        if imagem
    ]
    return render(request, 'equipe.html', {
        'esporte': esporte,
        'imagens_esporte': imagens_esporte,
    })

def noticias(request):
    noticias = Noticia.objects.all().order_by('-data')
    context = {
            'noticias': noticias,
        }
    return render(request, 'noticias.html', context)

def noticia(request, id_noticia):
    noticia = Noticia.objects.filter(id=id_noticia).first()
    context = {
            'noticia': noticia,
        }
    return render(request, 'noticia.html', context)

def eventos(request):
    eventos = Evento.objects.all().order_by('-data_hora')
    return render(request, 'eventos.html', {'eventos': eventos,})

def produtos(request):
    produtos = Produto.objects.all()
    return render(request, 'produtos.html', {'produtos': produtos})
def contato(request):
    return render(request, 'contato.html')

def equipe_desenvolvimento(request):
    return render(request, 'desenvolvimento.html')

def fotos_evento(request, evento_id):

    evento = get_object_or_404(Evento, id=evento_id)

    fotos = evento.fotos.all()

    return render(
        request,
        'fotos_evento.html',
        {
            'evento': evento,
            'fotos': fotos,
        }
    )
