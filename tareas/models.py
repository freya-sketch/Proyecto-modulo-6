from django.db import models
from django.contrib.auth.models import User

class Proyecto(models.Model):
    # Opciones para el campo estado
    tareas: models.Manager
    ESTADOS = [
        ('activo', 'Activo'),
        ('finalizado', 'Finalizado'),
    ]
    
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    # Campo para controlar si el proyecto sigue en curso o cerró
    estado = models.CharField(max_length=15, choices=ESTADOS, default='activo')

    def __str__(self):
        return self.nombre

    @property
    def todas_tareas_listas(self):
        """
        Lógica de negocio: Verifica si todas las tareas relacionadas 
        están marcadas como completadas.
        """
        total_tareas = self.tareas.count()
        
        # Si no hay tareas, no permitimos finalizarlo (debe tener al menos una)
        if total_tareas == 0:
            return False
            
        # Contamos cuántas tareas tienen el check de 'completada'
        tareas_completadas = self.tareas.filter(completada=True).count()
        
        # Retorna True solo si el número de completadas es igual al total
        return total_tareas == tareas_completadas

class Tarea(models.Model):
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField()
    fecha_entrega = models.DateField()
    # Campo booleano para el "Check" de la interfaz
    completada = models.BooleanField(default=False)
    
    # Relación: Un proyecto tiene muchas tareas (ForeignKey)
    proyecto = models.ForeignKey(
        Proyecto, 
        on_delete=models.CASCADE, 
        related_name='tareas'
    )
    
    # Relación: Una tarea pertenece a un usuario
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.titulo