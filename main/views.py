from django.shortcuts import render,get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.contrib import messages
from.forms import BookingForm
from .models import House,Booking

def bookings(request):
    return render(request, 'bookings.html')

def landing(request):
    return render(request,'main/landing.html')

def book_house(request, pk):
    house = get_object_or_404(House, pk=pk)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.house = house
            booking.user = request.user if request.user.is_authenticated else None
            booking.save()
            messages.success(request, f'Booking confirmed for {house.title}')
            return redirect('house_detail', pk=house.pk)
    else:  
        form = BookingForm()
    
    
    return render(request, 'main/booking.html', {'form': form, 'house': house})
           

def contacts(request):
    return render(request, 'contacts.html')

class HouseListView(ListView):
    model = House
    template_name = 'home.html'
    context_object_name = 'houses'

class HouseDetailView(DetailView):
    model = House
    template_name = 'main/house_detail.html'
    context_object_name = 'house'