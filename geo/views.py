from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpResponseBadRequest
from .models import Estado

def selector_view(request):
    estados = Estado.objects.all()
    return render(request, "geo/selector.html", {"estados": estados})

def municipios_por_estado(request, estado_id):
    if request.headers.get('X-Requested-With') != 'XMLHttpRequest':
        return HttpResponseBadRequest("Solicitud no válida")
    
    estado = get_object_or_404(Estado, pk=estado_id)
    municipios = list(estado.municipios.values("id", "nombre"))
    return JsonResponse({"municipios": municipios})
