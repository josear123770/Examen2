from django.shortcuts import render, redirect
from .models import RegistroCalificacion
from django.contrib.auth.decorators import login_required

@login_required
def listar_calificaciones(request):

    # Si el formulario envía datos (POST)
    if request.method == 'POST':
        RegistroCalificacion.objects.create(
            asignatura=request.POST['asignatura'],
            nota_obtenida=request.POST['nota_obtenida'],
            fecha_evaluacion=request.POST['fecha_evaluacion'],
            usuario_registro=request.user
        )
        return redirect('/calificaciones/')

    # Si es GET, solo lista
    calificaciones = RegistroCalificacion.objects.all()
    return render(request, 'calificaciones/listar.html', {
        'calificaciones': calificaciones
    })

