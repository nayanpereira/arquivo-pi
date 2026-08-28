from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from motorartigos.models import Comercio, EixoTecnologia, Responsavel


def index(request):
    comercios_base = Comercio.objects.filter(publicada=True)
    eixos = EixoTecnologia.objects.all()

    termo_busca = request.GET.get('busca')
    eixo_id = request.GET.get('eixo')

    comercios_todos = comercios_base

    # Se clicou em um eixo específico, filtra por ele
    if eixo_id:
        comercios_todos = comercios_todos.filter(id_fk_eixo__id=eixo_id)

    # Se digitou algo na barra de pesquisa
    if termo_busca:
        comercios_todos = comercios_todos.filter(
            Q(titulo__icontains=termo_busca) |
            Q(texto__icontains=termo_busca) |
            Q(id_fk_responsavel__nome__icontains=termo_busca) |
            Q(id_fk_eixo__nome__icontains=termo_busca)
        ).distinct()

    comercios_recentes = comercios_base.order_by('-data_publicacao')[:4]

    contexto = {
        'artigos': comercios_todos,
        'artigos_recentes': comercios_recentes,
        'eixos': eixos,
        'eixo_selecionado': eixo_id,
        'termo_busca': termo_busca,
    }
    return render(request, 'motorartigos/index.html', contexto)


def artigo(request):
    return render(request, 'motorartigos/artigo.html')


def detalhe_comercio(request, id):
    comercio = get_object_or_404(
        Comercio.objects.select_related('id_fk_eixo', 'id_fk_responsavel'),
        id=id,
        publicada=True,
    )
    return render(request, 'motorartigos/banca.html', {'artigo': comercio})


def mostrar_dashboard(request):
    return render(request, 'motorartigos/dashboard.html')  # Ajuste o caminho do template se estiver na raiz de templates