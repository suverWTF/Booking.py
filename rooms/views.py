from django.shortcuts import render
from .models import Room, Booking


# Функція представлення списку всіх кімнат
def rooms_list(request):
    rooms = Room.objects.all()
    context = {
        "rooms": rooms  
    }
    return render(request=request, template_name="rooms/room_list.html", context=context)

# Функція представлення головної сторінки та пошуку кімнат
def main_page(request):
    rooms = Room.objects.all()
    comtex = {
        "rooms": rooms,
        "start_date": "",
        "end_page": "",
        "min_price": "",
        "max_price": "",
        "copacity": "", 
    }

    if request.method == "POST":
        # Отримання даних з форми пошуку
        start_date = request.POST.get("start_date")
        end_date = request.POST.get("end_date")
        min_price = request.POST.get("min_price")
        max_price = request.POST.get("max_price")
        capacity = request.POST.get("capacity")

        if start_date and end_date:
            # Фільтрація кімнат за доступністю
            rooms = rooms.exclude(Booking__start_date__lt = end_date, Booking__end__time__gt = start_date)
            
            if capacity:
                rooms = rooms.filter(capacity__gte=capacity)
            if min_price: 
                rooms = rooms.filter(price__gte=min_price)
            if max_price:
                rooms = rooms.filter(price__lte=max_price)
        comtex = {
            "rooms": rooms,
            "start_date": start_date,
            "end_page": end_date,
            "min_price": min_price,
            "max_price": max_price,
            "copacity": capacity,
        }
 
    return render(request=request, template_name="rooms/main_page.html", context=comtex)

def book_page(request):
    if request.method == "GET":
        room_id = request.GET.get("room_id")
        start_date = request.GET.get("start_date")
        end_date = request.GET.get("end_date")

        room = Room.objects.get(id = room_id)
        context = {
            "room": room,
            "start_date": start_date,
            "end_date": end_date,
        }

    return render(request=request, template_name="rooms/book_page.html", context=context)

    elif request.method == "POST":
        room_id = request.POST.get("room_id")
        start_date = request.POST.get("start_date") 
        end_date = request.POST.get("end_date")

        room = Room.objects.get(id = room_id)

        if start_date > end_date:
        return render(request=request, template_name="rooms/book_page.html", context=context)

        if Booking.objects.filter(room =room, start_time__lt=end_date, end_time__gt=start_date).exists():
        return render(request=request, template_name="rooms/book_page.html", context=context)

        booking = Booking.objects.create(
        user = request.user,
        room = room,
        start_time = start_date,
        end_time = end_date,
        )

        return render(request=request, template_name="rooms/booking_success.html", context={})