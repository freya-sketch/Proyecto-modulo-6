from django.test import TestCase
from .models import Proyecto, Tarea
from django.contrib.auth.models import User

class ProyectoModelTest(TestCase):
    def setUp(self):
        # Creamos un usuario y un proyecto de prueba
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.proyecto = Proyecto.objects.create(nombre="Proyecto Test", descripcion="Descripción de prueba")

    def test_creacion_proyecto(self):
        # Validamos que el nombre sea el correcto
        self.assertEqual(self.proyecto.nombre, "Proyecto Test")

    def test_creacion_tarea(self):
        # Creamos una tarea asociada
        tarea = Tarea.objects.create(
            titulo="Tarea Test",
            descripcion="Prueba",
            fecha_entrega="2026-12-31",
            usuario=self.user,
            proyecto=self.proyecto
        )
        self.assertEqual(tarea.titulo, "Tarea Test")
        self.assertEqual(tarea.proyecto.nombre, "Proyecto Test")