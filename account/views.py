from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import LoginForm, SignUpForm

def home(request):
    return render(request, 'account/home.html')

def register(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()  # ✅ This line was missing — needed to create the user
            return redirect('login')  # or redirect('home') if you auto-login
    else:
        form = SignUpForm()
    
    return render(request, 'account/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = form.get_user()  # works if LoginForm is a subclass of AuthenticationForm
            login(request, user)
            return redirect('home')
    else:
        form = LoginForm()
    
    return render(request, 'account/login.html', {'form': form})
