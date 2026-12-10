from django.shortcuts import render
from .models import *
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import  status

@api_view (['GET', 'POST'])
def pessoas (request):
    if request.method == 'GET':
        dados = list(Pessoa.objects.values('id', 'nome','cpf'))
        return Response(dados)


    elif request.method == 'POST':
        nome = request.data.get('nome')
        cpf = request.data.get ('cpf')

        if not nome:
            return Response(
             {
                  'erro' : 'nome é obrigatório'
                  }    
            )

        if not cpf:
            return Response(
            {
                'erro': 'cpf é obrigatório'
            } 
            )
           
        pessoa = Pessoa.objects.create(nome=nome, cpf=cpf)
        return Response(

            {
                'id': pessoa.id,
                'nome': pessoa.nome,
                'cpf': pessoa.cpf
            },
            status=status.HTTP_201_CREATED

        )

