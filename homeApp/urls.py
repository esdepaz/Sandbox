from django.urls import path 
#- Importa la función path desde el módulo django.urls.
#-  path se usa para definir rutas URL en tu aplicación. Es como decir: “Cuando el usuario visite esta dirección, ejecuta esta función”.
from . import views 
#-  Importa el archivo views.py que está en el mismo directorio que urls.py.
#-  El punto indica que estás importando desde el mismo paquete o carpeta (por ejemplo, desde homeApp/views.py si estás en homeApp/urls.py).
#Así puedes usar las funciones que definiste en views.py, como homeApp, dentro de tu configuración de URLs.
#Esto indica que cuando el usuario visita la raíz del sitio (/), Django ejecuta la función homeApp

urlpatterns = [ #¿Qué sigue después? Normalmente, justo debajo de esas líneas, defines una lista llamada urlpatterns, que conecta las URLs con las vistas. Ejemplo:

    #path('', views.homeApp, name='homeApp'), #'', - Es la URL raíz (por ejemplo, http://localhost:8000/
    #- Llama a la función homeApp que definiste en views.py
    # name = 'homeApp'Le da un nombre a esta ruta, útil para referenciarla en plantillas o redirecciones.
    path('', views.home, name='home'),
    path('articles/', views.articles, name='articles'),
    path('lista', views.lista_articulos, name='lista-articulos'),
    path('crear/', views.crear_articulo, name='crear-articulo'),
    path('<int:id>/', views.ver_articulo, name='ver-articulo'),
    path('<int:id>/editar/', views.editar_articulo, name='editar-articulo'),
    path('<int:id>/eliminar/', views.eliminar_articulo, name='eliminar-articulo'),

]