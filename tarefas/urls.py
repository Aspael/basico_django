
#esqueci de criar  essa url para o app tarefas
#então aqui está a correção
from django.contrib import admin
from . import views
from django.urls import include, path
from tarefas.views import tarefa_list

#primeiro e a rota,se for sem string sera a pagina inicial, segundo e a view que vai ser chamada,nome da rota
urlpatterns = [
    path('', tarefa_list, name='tarefa_list'),
]