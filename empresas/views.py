from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from .models import Empresa
from .forms import EmpresaForm
from django.core.paginator import Paginator
from clientes.models import Cliente

def lista_empresas(request):
    empresas = Empresa.objects.all()
    return render(request, 'empresas/lista_empresas.html', {
        'empresas': empresas
    })

def detalle_empresa(request, empresa_id):
    empresa = get_object_or_404(Empresa, id=empresa_id)
    
    trabajadores = Cliente.objects.filter(empresa=empresa)
    
    paginator = Paginator(trabajadores, 5)
    
    page_number = request.GET.get('page')
    trabajadores_page = paginator.get_page(page_number)
     
    return render(request, 'empresas/detalle_empresa.html', {
        'empresa': empresa,
        'trabajadores': trabajadores_page
    })

def crear_empresa(request):
    if request.method == 'POST':
        form = EmpresaForm(request.POST, request.FILES)
        
        if form.is_valid():
            form.save()
            return redirect('lista_empresas')
    else:
        form = EmpresaForm()
    return render(request, 'empresas/crear_empresa.html', {
        'form': form
    })