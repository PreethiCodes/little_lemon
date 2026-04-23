from django.shortcuts import render
from rest_framework import generics
from .models import Booking
from .serializers import BookingSerializer
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse, JsonResponse
import json
from datetime import datetime

# Create your views here.
def index(request):
    return render(request, 'restaurant/booking.html')

def reservations(request):
    date = request.GET.get('date', datetime.today().date())
    bookings = Booking.objects.filter(reservation_date=date)
    booking_json = BookingSerializer(bookings, many=True).data
    return render(request, 'restaurant/reservations.html', {"bookings": json.dumps(booking_json)})

@csrf_exempt
def bookings(request):
    if request.method == 'POST':
        data = json.load(request)
        exist = Booking.objects.filter(reservation_date=data['reservation_date']).filter(
            reservation_slot=data['reservation_slot']).exists()
        if exist == False:
            booking = Booking(
                first_name=data['first_name'],
                reservation_date=data['reservation_date'],
                reservation_slot=data['reservation_slot'],
            )
            booking.save()
            return HttpResponse(status=200)
        else:
            return HttpResponse('Already booked', status=400)
    
    date = request.GET.get('date', datetime.today().date())
    bookings = Booking.objects.filter(reservation_date=date)
    serializer = BookingSerializer(bookings, many=True)
    return JsonResponse(serializer.data, safe=False)
