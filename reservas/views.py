from django.shortcuts import render, redirect
from .forms import ReservaForm

def crear_reserva(request):
    
    habitacion_id = request.GET.get('habitacion')
    fecha = request.GET.get('fecha')
    
    if request.method == 'POST':
        
        form = ReservaForm(request.POST)
        
        if form.is_valid():
            reserva = form.save(commit=False)
            noches = (reserva.fecha_salida - reserva.fecha_entrada).days
            precio_habitacion = reserva.habitacion.precio
            reserva.precio_total = noches * precio_habitacion
            reserva.save()
            return redirect('ocupacion_por_fecha')
    else:
            
        initial_data = {}
            
        if habitacion_id:
                initial_data['habitacion'] = int(habitacion_id)
            
        if fecha:
                initial_data['fecha_entrada'] = fecha
            
        form = ReservaForm(initial=initial_data)
    return render(request, 'reservas/crear_reserva.html', {'form': form})
    
    
    
    
    # if request.method == 'POST':
        
    #      form = ReservaForm(request.POST)
        
    #     if form.is_valid():
    #         print("valido")
    #         reserva = form.save()
    #         print(f"Reserva creada: {reserva}")
    #         return redirect('ocupacion_por_fecha')
    #     else:
    #         print("Errores", form.errors)
    # else:
    #     form = ReservaForm()
    # return render(request, 'reservas/crear_reserva.html', {'form': form})


