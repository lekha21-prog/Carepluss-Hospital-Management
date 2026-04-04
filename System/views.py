from django.shortcuts import render, redirect, get_object_or_404
from .models import Departments, Doctors, Status, Booking
from .forms import BookingForm, RegisterForms
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User


# Home Page
def index(request):
    return render(request, 'index.html')


# Booking Logic
def booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save()
            Status.objects.create(booking=booking)
            return render(request, 'confirmation.html')
    else:
        form = BookingForm()
    return render(request, 'booking.html', {'form': form})


# Login View (With Admin Connection Logic)
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            # --- CONNECTIVITY LOGIC START ---
            if user.is_superuser:
                return redirect('admin_dashboard')
            # --- CONNECTIVITY LOGIC END ---
            return redirect('booking')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


def register_view(request):
    if request.method == 'POST':
        form = RegisterForms(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully. You can now log in.')
            return redirect('login')
    else:
        form = RegisterForms()
    return render(request, 'register.html', {'form': form})


# Doctor Related Views
def doctor_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            if Doctors.objects.filter(user=user).exists():
                login(request, user)
                return redirect('doctor_dashboard')
            else:
                messages.error(request, "This account is not registered as a doctor.")
                return redirect('doctor_login')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'doctorlogin.html')


def doctor_dashboard(request):
    if not request.user.is_authenticated:
        return redirect('doctor_login')
    appointments = Booking.objects.all()
    return render(request, 'doctor_dashboard.html', {'appointments': appointments})


# Admin Dashboard & Management
def admin_dashboard(request):
    if not request.user.is_superuser:
        return redirect('login')

    patients = User.objects.filter(is_superuser=False, is_staff=False)
    doctors_list = Doctors.objects.all()
    appointments_list = Status.objects.all()

    context = {
        'p_count': patients.count(),
        'd_count': doctors_list.count(),
        'a_count': appointments_list.count(),
        'patients': patients,
        'doctors': doctors_list,
        'appointments': appointments_list,
    }
    return render(request, 'admin_dashboard.html', context)


def delete_patient(request, pk):
    if not request.user.is_superuser:
        return redirect('login')
    patient = get_object_or_404(User, pk=pk)
    patient.delete()
    return redirect('admin_dashboard')


# Other standard views
def doctors(request):
    return render(request, 'doctors.html', {'doctors': Doctors.objects.all()})


def department(request):
    return render(request, 'department.html', {'dept': Departments.objects.all()})


def contact(request):
    return render(request, 'contact.html')

def status_view(request):
    return render(request, 'status.html')

def cancel_booking(request, id):
    return redirect('doctor_dashboard')


def approve_booking(request, id):
    return redirect('doctor_dashboard')