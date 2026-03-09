from django.contrib import admin
from .models import Proyecto, Tarea

@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):
    # Qué columnas se ven en la lista principal
    list_display = ('nombre', 'estado', 'todas_tareas_listas')
    # Filtros laterales
    list_filter = ('estado',)
    # Buscador por nombre
    search_fields = ('nombre',)

@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    # Columnas informativas
    list_display = ('titulo', 'proyecto', 'usuario', 'fecha_entrega', 'completada')
    # Filtros por proyecto, usuario y estado de la tarea
    list_filter = ('completada', 'proyecto', 'usuario')
    # Buscador por título o descripción
    search_fields = ('titulo', 'descripcion')
    # Organizar por fecha de entrega
    ordering = ('fecha_entrega',)