from django.shortcuts import render,redirect
from . models import Travel_car
from . models import Travel_bus
from . models import Travel_Minibus
from . models import Employee
from . models import Car_Booking
from . models import Bus_Booking
from . models import MiniBus_Booking
from . forms import Car_Booking_form
from . forms import Bus_Booking_form
from . forms import MiniBus_Booking_form



def home(request):
    return render(request,"home.html")
def bus(request):
    data=Travel_bus.objects.filter(is_activate=True)
    return render(request,"bus.html",context={"data":data})

def car(request):
    data=Travel_car.objects.filter(is_activate=True)
    return render(request,"car.html",context={"data":data})
def minibus(request):
    data=Travel_Minibus.objects.filter(is_activate=True)
    return render(request,"minibus.html",context={"data":data})

def save_booking_session(request, booking, vehicle_type):

    request.session['form'] = {
        'booking_id': str(booking.booking_id),
        'Full_Name': booking.Full_Name,
        'Mobile_Number': booking.Mobile_Number,
        'Gmail_Address': booking.Gmail_Address,
        'Pickup_Date': str(booking.Pickup_Date),
        'Landmark': booking.Landmark,
        'Village_City': booking.Village_City,
        'PIN_Code': booking.PIN_Code,
        'State': booking.State,
        'vehicle_type': vehicle_type,
    }


def Car_Booking(request):
    form=Car_Booking_form()
    if request.method=='POST':
        form=Car_Booking_form(request.POST)
        if form.is_valid():
            booking = form.save(commit=True)
            print("Booking saved:", booking)
            save_booking_session(request, booking, 'Car')
            return redirect('bookingconfirmation')
    return render(request,"car.html",context={"form":form})

def Bus_Booking(request):
    form=Bus_Booking_form()
    if request.method=='POST':
        form=Bus_Booking_form(request.POST)
        if form.is_valid():
            booking = form.save(commit=True)
            save_booking_session(request, booking, 'Bus')
            return redirect('bookingconfirmation')
        return render(request,"bus.html",context={"form":form})

def MiniBus_Booking(request):
    form=MiniBus_Booking_form()
    if request.method=='POST':
        form=MiniBus_Booking_form(request.POST)
        if form.is_valid():
            booking = form.save(commit=True)
            save_booking_session(request, booking, 'MiniBus')
            return redirect('bookingconfirmation')
        return render(request,"minibus.html",context={"form":form})

def bookingconfirmation(request):
    form = request.session.get('form')
    del request.session['form']  # Clear the form data from session
    return render(request,"bookingconfirmation.html", context={"booking_data": form})  
