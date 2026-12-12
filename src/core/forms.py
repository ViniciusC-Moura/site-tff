from django import forms
from django.db.models import Q

from django.utils.text import slugify

from .models import Esporte, Evento, Figurinha, Foto, Gestor, Jogo, Noticia, Produto, Seletiva, Tag


class GestorForm(forms.ModelForm):
    class Meta:
        model = Gestor
        fields = ['nome', 'funcao', 'foto']
        labels = {'nome': 'Nome', 'funcao': 'Função', 'foto': 'Foto'}
        widgets = {'foto': forms.FileInput(attrs={'accept': 'image/*'})}


class EsporteForm(forms.ModelForm):
    class Meta:
        model = Esporte
        fields = [
            'nome', 'tecnico', 'email_tecnico',
            'imagem1', 'imagem2', 'imagem3', 'icone_svg',
        ]
        labels = {
            'nome': 'Nome do esporte',
            'tecnico': 'Técnico(a)',
            'email_tecnico': 'E-mail do(a) técnico(a)',
            'imagem1': 'Foto 1',
            'imagem2': 'Foto 2',
            'imagem3': 'Foto 3',
            'icone_svg': 'Ícone SVG',
        }
        help_texts = {
            'icone_svg': 'Cole o código SVG exibido no card da página de equipes.',
        }
        widgets = {
            'imagem1': forms.FileInput(attrs={'accept': 'image/*'}),
            'imagem2': forms.FileInput(attrs={'accept': 'image/*'}),
            'imagem3': forms.FileInput(attrs={'accept': 'image/*'}),
            'icone_svg': forms.Textarea(attrs={'rows': 7}),
        }

    def clean_nome(self):
        nome = self.cleaned_data['nome']
        slug = slugify(nome).replace('-', '_')
        if not slug:
            raise forms.ValidationError('Informe um nome válido para o esporte.')
        if len(slug) > Esporte._meta.get_field('slug').max_length:
            raise forms.ValidationError('O nome é longo demais para gerar o endereço da página.')
        if Esporte.objects.filter(slug=slug).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('Já existe um esporte com esse endereço de página.')
        self.generated_slug = slug
        return nome

    def save(self, commit=True):
        self.instance.slug = self.generated_slug
        return super().save(commit=commit)


class JogoForm(forms.ModelForm):
    placar_cnat = forms.IntegerField(
        label='Placar do CNAT', required=False, min_value=0,
        help_text='Deixe em branco enquanto o jogo estiver marcado.',
    )
    placar_adversario = forms.IntegerField(
        label='Placar do adversário', required=False, min_value=0,
        help_text='Deixe em branco enquanto o jogo estiver marcado.',
    )

    class Meta:
        model = Jogo
        fields = [
            'nome_adversario', 'modalidade', 'competicao', 'edicao',
            'fase_competicao', 'fase_jogo', 'data_hora', 'local',
            'status', 'placar_cnat', 'placar_adversario',
        ]
        labels = {
            'nome_adversario': 'Adversário',
            'modalidade': 'Modalidade',
            'competicao': 'Competição',
            'edicao': 'Edição (ano)',
            'fase_competicao': 'Fase da competição',
            'fase_jogo': 'Fase do jogo',
            'data_hora': 'Data e hora',
            'local': 'Local',
            'status': 'Status',
        }
        widgets = {
            'data_hora': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M', attrs={'type': 'datetime-local'}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['data_hora'].input_formats = ['%Y-%m-%dT%H:%M']

    def clean(self):
        cleaned_data = super().clean()
        for field_name in ('placar_cnat', 'placar_adversario'):
            if cleaned_data.get(field_name) is None:
                if cleaned_data.get('status') == 'finalizado':
                    self.add_error(field_name, 'Informe o placar do jogo finalizado.')
                else:
                    cleaned_data[field_name] = 0
        return cleaned_data


class FigurinhaForm(forms.ModelForm):
    class Meta:
        model = Figurinha
        fields = ['esporte', 'imagem']
        labels = {'esporte': 'Esporte', 'imagem': 'Imagem da figurinha'}
        widgets = {'imagem': forms.FileInput(attrs={'accept': 'image/*'})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['esporte'].queryset = Esporte.objects.order_by('nome')


class NoticiaForm(forms.ModelForm):
    class Meta:
        model = Noticia
        fields = ['titulo', 'data', 'descricao', 'conteudo', 'imagem', 'tags']
        labels = {
            'titulo': 'Título',
            'data': 'Data e hora',
            'descricao': 'Descrição',
            'conteudo': 'Conteúdo',
            'imagem': 'Imagem',
            'tags': 'Tags',
        }
        widgets = {
            'data': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M', attrs={'type': 'datetime-local'}
            ),
            'descricao': forms.Textarea(attrs={'rows': 4}),
            'conteudo': forms.Textarea(attrs={'rows': 12}),
            'imagem': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
            'tags': forms.CheckboxSelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['data'].input_formats = ['%Y-%m-%dT%H:%M']
        self.fields['tags'].queryset = Tag.objects.order_by('nome')


class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = ['titulo', 'descricao', 'imagem', 'local', 'data_hora', 'tag']
        labels = {
            'titulo': 'Título',
            'descricao': 'Descrição',
            'imagem': 'Imagem',
            'local': 'Local',
            'data_hora': 'Data e hora',
            'tag': 'Tag do evento',
        }
        help_texts = {'tag': 'Cada tag pode ser vinculada a apenas um evento.'}
        widgets = {
            'descricao': forms.Textarea(attrs={'rows': 4}),
            'imagem': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
            'data_hora': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M', attrs={'type': 'datetime-local'}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['data_hora'].input_formats = ['%Y-%m-%dT%H:%M']
        self.fields['tag'].queryset = Tag.objects.filter(
            Q(evento__isnull=True) | Q(pk=self.instance.tag_id)
        ).order_by('nome')


class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['nome', 'preco', 'parcelas', 'link', 'imagem']
        labels = {
            'nome': 'Nome',
            'preco': 'Preço (R$)',
            'parcelas': 'Número de parcelas',
            'link': 'Link de compra',
            'imagem': 'Imagem',
        }
        widgets = {
            'imagem': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
        }

    def clean_parcelas(self):
        parcelas = self.cleaned_data['parcelas']
        if parcelas < 1:
            raise forms.ValidationError('Informe pelo menos uma parcela.')
        return parcelas


class FotoForm(forms.ModelForm):
    class Meta:
        model = Foto
        fields = ['imagem', 'evento', 'esporte', 'competicao', 'edicao', 'fase_competicao']
        labels = {
            'imagem': 'Imagem',
            'evento': 'Evento',
            'esporte': 'Esporte',
            'competicao': 'Competição',
            'edicao': 'Edição (ano)',
            'fase_competicao': 'Fase da competição',
        }
        help_texts = {
            'evento': 'Selecione um evento para exibir a foto na galeria dele.',
            'esporte': 'Opcional. Usado para filtrar as fotos na página de jogos.',
        }
        widgets = {'imagem': forms.ClearableFileInput(attrs={'accept': 'image/*'})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['evento'].queryset = Evento.objects.order_by('-data_hora', 'titulo')
        self.fields['esporte'].queryset = Esporte.objects.order_by('nome')


class SeletivaForm(forms.ModelForm):
    class Meta:
        model = Seletiva
        fields = ['esporte', 'data', 'hora', 'local']
        labels = {
            'esporte': 'Esporte',
            'data': 'Data',
            'hora': 'Horário',
            'local': 'Local',
        }
        help_texts = {'hora': 'Exemplo: 14h ou 14h às 17h.'}
        widgets = {
            'data': forms.DateTimeInput(format='%Y-%m-%d', attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['data'].input_formats = ['%Y-%m-%d']
        self.fields['esporte'].queryset = Esporte.objects.filter(
            Q(seletiva__isnull=True) | Q(pk=self.instance.esporte_id)
        ).order_by('nome')


class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ['nome']
        labels = {'nome': 'Nome da tag'}

    def clean_nome(self):
        nome = self.cleaned_data['nome'].strip()
        if Tag.objects.filter(nome__iexact=nome).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('Já existe uma tag com esse nome.')
        return nome
