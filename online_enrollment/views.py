from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from . forms import StudentForm, AcademicForm, ParentForm, PersontoContactForm, ProgramForm, RegisterForm


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! Please login.")
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    form = AuthenticationForm(request)  # Create a form instance

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
        else:
            # form will automatically contain errors
            return render(request, 'login.html', {'form': form})

    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

def dashboard(request):
    return render(request, "dashboard.html")


def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('academic_background')
    else:
        form = StudentForm()
    return render(request, 'add_student.html', {'form': form})

def academic_background(request):
    if request.method == 'POST':
        form = AcademicForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('parent_guardian')
        
    else:
        form = AcademicForm()
    return render(request, 'add_academic_background.html', {'form': form})

def parent_guardian(request):
    if request.method == 'POST':
        form = ParentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('person_to_contact')
        
    else:
        form = ParentForm()
    return render(request, 'add_parent.html', {'form': form})

def person_to_contact(request):
    if request.method == 'POST':
        form = PersontoContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('program')
        
    else:
        form = PersontoContactForm()
    return render(request, 'add_person.html', {'form': form})

def program(request):
    if request.method == 'POST':
        form = ProgramForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
        
    else:
        form = ProgramForm()
    return render(request, 'add_program.html', {'form': form})

def success(request):
    return render(request, "success.html")


# Create your views here.
