"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin # Importa el módulo de administración de Django. - Permite acceder al panel de administración en la URL /admin/
from django.urls import path, include # path: Se usa para definir rutas URL.
#include: - Permite incluir las rutas definidas en otras apps (como homeApp.urls), manteniendo el proyecto modular y organizado.
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls), #lista de rutas: - Redirige cualquier solicitud que empiece con /admin/ al panel de administración de Django.
#- Ejemplo: http://localhost:8000/admin/
    path('', include('homeApp.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

#- Redirige la raíz del sitio (/) a las rutas definidas en homeApp/urls.py.
#- Esto significa que cualquier URL que no sea /admin/ será manejada por tu aplicación homeApp.
''' 
¿Por qué es importante este archivo?
- Es el centro de control de todas las rutas del proyecto.
- Te permite delegar el manejo de URLs a cada app, manteniendo el código limpio y escalable.
- Si agregas más apps (como blog, shop, etc.), solo necesitas añadir líneas como:
'''
