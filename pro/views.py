from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import Product


def home(request):
    error = ''
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description', '')
        price = request.POST.get('price')
        image = request.FILES.get('image')

        if not name:
            error = 'Product name is required.'
        else:
            try:
                price_value = float(price) if price else 0
            except (TypeError, ValueError):
                error = 'Enter a valid price.'
            else:
                Product.objects.create(
                    name=name,
                    description=description,
                    price=price_value,
                    image=image,
                )
                return redirect('home')

    products = Product.objects.order_by('-created_at')
    return render(request, 'home.html', {
        'products': products,
        'error': error,
    })

def register(request):

    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})

        User.objects.create_user(username=username, email=email, password=password)
        return redirect('login')

    return render(request, 'register.html')


def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        else:
            return render(request, 'login.html', {
                'error': 'Invalid Username or Password'
            })

    return render(request, 'login.html')

@login_required(login_url='login')
def dashboard(request):

    return render(request, 'dashboard.html')

def user_logout(request):
    logout(request)
    return redirect('login')


def favicon(request):
    return HttpResponse('', content_type='image/x-icon')


