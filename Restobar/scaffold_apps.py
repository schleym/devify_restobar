import os

apps = ['barra', 'cocina', 'cajas', 'inventariado', 'compras', 'carta', 'personal', 'reportes', 'administracion']
base_dir = r"c:\Users\esteb\OneDrive\Desktop\poyectos\auroraRestobar\Restobar"

for app in apps:
    app_dir = os.path.join(base_dir, app)
    if not os.path.exists(app_dir):
        continue
    
    # 1. Create urls.py
    with open(os.path.join(app_dir, 'urls.py'), 'w', encoding='utf-8') as f:
        f.write(f"""from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='{app}_index'),
]
""")

    # 2. Create views.py
    with open(os.path.join(app_dir, 'views.py'), 'w', encoding='utf-8') as f:
        f.write(f"""from django.shortcuts import render

def index(request):
    return render(request, '{app}/index.html')
""")

    # 3. Create templates/<app>/index.html
    template_dir = os.path.join(app_dir, 'templates', app)
    os.makedirs(template_dir, exist_ok=True)
    with open(os.path.join(template_dir, 'index.html'), 'w', encoding='utf-8') as f:
        f.write("{% extends 'base.html' %}\n")
        f.write("{% block title %}" + app.capitalize() + "{% endblock %}\n\n")
        f.write("{% block content %}\n")
        f.write("<div class=\"header\">\n")
        f.write(f"    <h1 class=\"header-title\">Módulo de {app.capitalize()}</h1>\n")
        f.write("</div>\n")
        f.write("<div class=\"glass-card\">\n")
        f.write(f"    <p>Bienvenido al sector de {app}. Aquí podrás gestionar las operaciones correspondientes.</p>\n")
        f.write("</div>\n")
        f.write("{% endblock content %}\n")

print("Scaffolding complete.")
