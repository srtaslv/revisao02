from django.shortcuts import render, redirect
from datetime import datetime

def inicio(request):
    return render(request, 'inicio.html')


def cadastro(request):
    if request.method == 'POST':

        nome = request.POST.get('nome')
        email = request.POST.get('email')
        data_nascimento = request.POST.get('data_nascimento')

        if len(nome) < 3:
            return render(request, 'cadastro.html', {
                'erro': 'O nome deve possuir pelo menos 3 caracteres.'
            })

        if '@' not in email:
            return render(request, 'cadastro.html', {
                'erro': 'E-mail inválido'
            })

        nascimento = datetime.strptime(data_nascimento, '%Y-%m-%d').date()
        hoje = datetime.today().date()

        idade = hoje.year - nascimento.year

        if (hoje.month, hoje.day) < (nascimento.month, nascimento.day):
            idade -= 1

        if idade < 18:
            return render(request, 'cadastro.html', {
                'erro': 'É necessário ter 18 anos ou mais.'
            })

        request.session['nome'] = nome
        request.session['email'] = email
        request.session['idade'] = idade

        return redirect('/sucesso/')

    return render(request, 'cadastro.html')

def sucesso(request):
    contexto = {
        'nome': request.session.get('nome'),
        'email': request.session.get('email'),
        'idade': request.session.get('idade'),
    }

    return render(request, 'sucesso.html', contexto)
