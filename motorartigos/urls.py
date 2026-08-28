from django.urls import path

from motorartigos.views import artigo, detalhe_comercio, index, mostrar_dashboard

urlpatterns = [
    path('', index, name='index'),
    path('artigo/', artigo, name='artigo'),
    path('artigo/<int:id>/', detalhe_comercio, name='detalhe_comercio'),
    path('dashboard/', mostrar_dashboard, name='mostrar_dashboard'),
]