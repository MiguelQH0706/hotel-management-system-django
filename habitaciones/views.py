from django.shortcuts import render, redirect
from .models import Habitacion
from .forms import HabitacionForm
from reservas.models import Reserva
from datetime import date


def lista_habitaciones(request):
    habitaciones = Habitacion.objects.all()
    return render(request, 'habitaciones/lista.html', {'habitaciones': habitaciones})

def crear_habitacion(request):
    if request.method == 'POST':
        form = HabitacionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_habitaciones')
    else:
        form = HabitacionForm()
    return render(request, 'habitaciones/crear.html', {'form': form})

def eliminar_habitacion(request, id):
    habitacion = Habitacion.objects.get(id=id)
    
    if request.method == 'POST':
        habitacion.delete()
        return redirect('lista_habitaciones')
    return render(request, 'habitaciones/eliminar.html', {'habitacion': habitacion})

def editar_habitacion(request, id):
    habitacion = Habitacion.objects.get(id=id)
    if request.method == 'POST':
        form = HabitacionForm(request.POST, instance=habitacion)
        
        if form.is_valid():
            form.save()
            return redirect('lista_habitaciones')
    else:
        form = HabitacionForm(instance=habitacion)
    return render(request, 'habitaciones/editar.html', {'form': form}) 


def ocupacion_por_fecha(request):
    fecha = request.GET.get('fecha')
    habitaciones = Habitacion.objects.all()
    ocupaciones = []
    if fecha:
        
        for habitacion in habitaciones:
            
            reserva = Reserva.objects.filter(
                
                habitacion=habitacion,
                fecha_entrada__lte=fecha,
                fecha_salida__gte=fecha
            ).first()
        
            ocupaciones.append({
                "habitacion": habitacion,
                "reserva": reserva,
        })
        
    return render(request, "habitaciones/ocupacion.html", {
        "ocupaciones": ocupaciones,
        "fecha": fecha,
    })
    

