from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('posts/', views.lista_posts, name='lista_posts'),
    path('crear-categoria/', views.crear_categoria, name='crear_categoria'),
    path('crear-autor/', views.crear_autor, name='crear_autor'),
    path('crear-post/', views.crear_post, name='crear_post'),
]
