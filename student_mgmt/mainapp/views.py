from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from .forms import UserRegisterForm, StudentForm, ProfileForm
from .models import Student, Course
def home(request):
    visits = request.session.get('visits', 0)
    request.session['visits'] = visits + 1
    last = request.COOKIES.get('last_visit', 'Never')
    courses = Course.objects.all()
    resp = render(request, 'mainapp/home.html', {'visits': visits, 'last': last, 'courses': courses})
    resp.set_cookie('last_visit', str(visits))
    return resp
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            send_mail('Verify your account','Thank you for registering.','admin@studentmgmt.local',[user.email],fail_silently=True)
            messages.success(request, 'Account created. Check console email for verification (demo).')
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'mainapp/register.html', {'form': form})
from django.contrib.auth.forms import AuthenticationForm
def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            request.session['username'] = user.username
            messages.success(request, f'Welcome {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid credentials')
    else:
        form = AuthenticationForm()
    return render(request, 'mainapp/login.html', {'form': form})
@login_required
def profile(request):
    student = get_object_or_404(Student, user=request.user)
    if request.method == 'POST':
        pform = ProfileForm(request.POST, request.FILES, instance=request.user.profile)
        sform = StudentForm(request.POST, instance=student)
        if pform.is_valid() and sform.is_valid():
            pform.save(); sform.save()
            messages.success(request, 'Profile updated')
            return redirect('profile')
    else:
        pform = ProfileForm(instance=request.user.profile)
        sform = StudentForm(instance=student)
    return render(request, 'mainapp/profile.html', {'pform': pform, 'sform': sform, 'student': student})
def about(request):
    return render(request, 'mainapp/about.html')
