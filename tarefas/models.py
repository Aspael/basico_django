from django.db import models

#status choices são lista predefinida de opções na models
# Create your models here.

# class tarefa e definição da tabela tarefa
#models é importado do django.db


#error que estava comentendo era nome da classe com letra minuscula
#nome da classe sempre com letra maiuscula

class tarefa(models.Model):
    status_choices = [
    ('P', 'Pendente'),
    ('C', 'Concluída'),
    ('A', 'Em Andamento'),
]
    
    #definição dos campos da tabela
    #title é nome da tarefa. models significa que é um campo de modelo e charfield é campo de caractere
    #max_length define o tamanho máximo do campo
    title = models.CharField(max_length=200)
    descricao=models.TextField(max_length=500)

#status importa a classe status_choices,tem maximo valor 1 e valor padrão Pendente,pois toda criação inicia como pendente 
    status=models.CharField(max_length=1, choices=status_choices,default='P')


    # data de criação e atualização automática, ele pegar a data e hora atual
    #importa models e o tipo data e hora e implementar o auto now add e auto now
    criado_em=models.DateTimeField(auto_now_add=True)
    atualizado_em=models.DateTimeField(auto_now=True)



#def str retorna o valor titulo quando for invocado

    def __str__(self):
        return self.title