from django.db import models

class Pessoa(models.Model):
    nome = models.CharField(max_length=50,null=False,blank=False)
    cpf = models.CharField(max_length=11,null=False,blank=False)
