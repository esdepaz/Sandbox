from django.shortcuts import render, get_object_or_404, redirect #-  Importa la función render, que se usa para devolver respuestas HTML usando plantillas.
from django.http import HttpResponse #- Importa la clase HttpResponse, que permite enviar una respuesta directa al navegador.
from .models import Article
from .forms import ArticleForm
#def homeApp(request): #- Define la vista (funcion) llamada homeApp que maneja las solicitudes HTTP entrantes.
    #Request: Es un objeto que representa la solicitud HTTP que el navegador hace al servidor. Django lo pasa automáticamente cuando se llama a la vista.
    #return HttpResponse("Welcome to my Progress Django and Python to be a web developer") # Devuelve una respuesta HTTP con el texto 
def home(request):
    return render(request, 'home.html')
def articles(request):
    return render(request, 'articles.html')
# Para que esta función se muestre en el navegador, necesitas conectarla en tu archivo urls.py

def lista_articulos(request):
    articulos = Article.objects.all().order_by('-fecha')
    return render(request, 'lista.html', {'articulos': articulos})

def ver_articulo(request, id):
    articulo = get_object_or_404(Article, id=id)
    return render(request, 'detalle.html', {'articulo': articulo})

def crear_articulo(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lista-articulos')
    else:
        form = ArticleForm()
    return render(request, 'formulario.html', {'form': form})

def editar_articulo(request, id):
    articulo = get_object_or_404(Article, id=id)
    form = ArticleForm(request.POST or None, instance=articulo)
    if form.is_valid():
        form.save()
        return redirect('lista-articulos')
    return render(request, 'formulario.html', {'form': form})

def eliminar_articulo(request, id):
    articulo = get_object_or_404(Article, id=id)
    if request.method == 'POST':
        articulo.delete()
        return redirect('lista-articulos')
    return render(request, 'confirmar-eliminar.html', {'articulo': articulo})


