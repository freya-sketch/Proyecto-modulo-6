from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.urls import reverse_lazy


from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView

from .models import Proyecto, Tarea
from .forms import ProyectoForm, TareaForm

from django.views.generic import DeleteView
from django.views.generic import CreateView, DeleteView, UpdateView
from django.shortcuts import get_object_or_404

# 1. Vista Home (Sigue siendo función porque es más sencilla así)
@login_required
def home(request):
    proyectos = Proyecto.objects.all()
    return render(request, 'home.html', {'proyectos': proyectos})

# 2. Vista Crear Proyecto
class ProyectoCreateView(LoginRequiredMixin, CreateView):
    model = Proyecto
    form_class = ProyectoForm
    template_name = 'crear_proyecto.html'
    success_url = reverse_lazy('home')

# 3. Vista Crear Tarea
class TareaCreateView(LoginRequiredMixin, CreateView):
    model = Tarea
    form_class = TareaForm
    template_name = 'crear_tarea.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        # Este método equivale a tu "commit=False"
        # Asignamos el usuario logueado automáticamente a la tarea
        form.instance.usuario = self.request.user
        return super().form_valid(form)

# 4. Vista de Registro (Se mantiene como función)
def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/registro.html', {'form': form})
# 5. Vistas de Eliminación (Nuevas vistas para eliminar proyectos y tareas)
class ProyectoDeleteView(LoginRequiredMixin, DeleteView):
    model = Proyecto
    template_name = 'confirmar_eliminacion.html'
    success_url = reverse_lazy('home')

class TareaDeleteView(LoginRequiredMixin, DeleteView):
    model = Tarea
    template_name = 'confirmar_eliminacion.html'
    success_url = reverse_lazy('home')

# 6. Vistas de Actualización (Nuevas vistas para actualizar proyectos y tareas)

class ProyectoUpdateView(LoginRequiredMixin, UpdateView):
    model = Proyecto
    form_class = ProyectoForm
    template_name = 'crear_proyecto.html'
    success_url = reverse_lazy('home')

class TareaUpdateView(LoginRequiredMixin, UpdateView):
    model = Tarea
    form_class = TareaForm
    template_name = 'crear_tarea.html'
    success_url = reverse_lazy('home')

@login_required
def completar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    tarea.completada = not tarea.completada
    tarea.save()
    return redirect('home')

@login_required
def finalizar_proyecto(request, pk):
    proyecto = get_object_or_404(Proyecto, pk=pk)
    proyecto.estado = 'finalizado'
    proyecto.save()
    return redirect('home')