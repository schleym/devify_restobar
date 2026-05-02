from django.shortcuts import render

def index(request):
    return render(request, 'barra/index.html')
