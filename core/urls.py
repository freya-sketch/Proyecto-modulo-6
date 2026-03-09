"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.contrib import admin
from django.urls import path
from django.urls import path, include
from tareas.views import home, ProyectoCreateView, TareaCreateView, registro, ProyectoDeleteView, TareaDeleteView, ProyectoUpdateView, TareaUpdateView
from django.contrib.auth import views as auth_views
from tareas import views

urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    # Las clases se llaman con .as_view()
    path('nuevo-proyecto/', ProyectoCreateView.as_view(), name='crear_proyecto'),
    path('nueva-tarea/', TareaCreateView.as_view(), name='crear_tarea'),
    path('accounts/registro/', registro, name='registro'),
    
    # Rutas de autenticación por defecto
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),

    path('eliminar-proyecto/<int:pk>/', ProyectoDeleteView.as_view(), name='eliminar_proyecto'),
    path('eliminar-tarea/<int:pk>/', TareaDeleteView.as_view(), name='eliminar_tarea'),
    path('editar-proyecto/<int:pk>/', ProyectoUpdateView.as_view(), name='editar_proyecto'),
    path('editar-tarea/<int:pk>/', TareaUpdateView.as_view(), name='editar_tarea'),
    path('completar-tarea/<int:pk>/', views.completar_tarea, name='completar_tarea'),
    path('finalizar-proyecto/<int:pk>/', views.finalizar_proyecto, name='finalizar_proyecto'),
]
