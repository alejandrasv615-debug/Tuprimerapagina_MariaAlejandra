from django.shortcuts import render, redirect
from .models import Post
from .forms import CategoriaForm, AutorForm, PostForm

def index(request):
    return render(request, 'index.html')

def lista_posts(request):
    posts = Post.objects.all()
    return render(request, 'lista_posts.html', {'posts': posts})

def crear_categoria(request):
    form = CategoriaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('/')
    return render(request, 'crear_categoria.html', {'form': form})

def crear_autor(request):
    form = AutorForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('/')
    return render(request, 'crear_autor.html', {'form': form})

def crear_post(request):
    form = PostForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('/posts/')
    return render(request, 'crear_post.html', {'form': form})
