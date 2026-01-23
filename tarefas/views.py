from django.shortcuts import render
from .models import tarefa

# eu importo modelos em views para poder acessar os dados do banco de dados
# Create your views here.


 #funcao para listar as tarefas

def tarefa_list(request):
    tarefas = tarefa.objects.all()
    return render (request, 'tarefa_list.html', {'tarefas': tarefas})   
