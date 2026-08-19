from django.shortcuts import render
from django.http import JsonResponse
from .models import dengueSpots

def map_page(request):
    spots = dengueSpots.objects.all().order_by('-registration_date')[:10]
    return render(request, 'mapa.html', {'spots_sidebar': spots})

def api_spots(request):
    spots = dengueSpots.objects.all()
    spots_data = []
    for spot in spots:
        spots_data.append({
            'title': spot.title,
            'type': spot.type_location,
            'lat': spot.latitude,
            'lng': spot.longitude,
            'description': spot.description
        })
    return JsonResponse(spots_data, safe=False)