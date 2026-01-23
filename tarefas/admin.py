from django.contrib import admin


from .models import tarefa
# Register your models here.
#registrar a classe tarefa no admin
#assim podemos gerenciar as tarefas pelo admin

admin.site.register(tarefa)
