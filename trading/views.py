from django.shortcuts import render,redirect
from django.contrib.auth import login,authenticate
from django.contrib.auth.models import User
from .forms import PartnerForm,RegisterForm,LoginForm 
from django.contrib import messages

from .models import (
    Stock,Mutualfund,Personalfin,Future,
    AboutChoose,AboutContent1,AboutContent2,
    BlogContent1,Homecontent4,Homecontent1,
    Homecontent7,Homecontent2,Homecontent3,
    Homecontent5,Homecontent6,Partnercontent1,Partnercontent2,
    Profile,Logincontent,Registercontent,
    )


# Create your views here.

def navbar(request):
    return render(request, 'home.html')


def blog(request, content_type='stock'):
    """
    Handles displaying different blog content on a single page.
    """
    blogs = BlogContent1.objects.all() 
    
    content = []
    
    if content_type == 'stock':
        content = Stock.objects.all()
    elif content_type == 'personalfin':
        content = Personalfin.objects.all()
    elif content_type == 'mutualfund':
        content = Mutualfund.objects.all()
    elif content_type == 'future':
        content = Future.objects.all()
    return render(request, 'blog.html', {
        'blogs': blogs,
        'content': content,
        'active_tab': content_type,
        })
    





# aboutpage
def about(request):
    stocks = AboutChoose.objects.all()
    stocks1 = AboutContent1.objects.first()
    stocks2 = AboutContent2.objects.first()
    
    return render(request, 'about.html', {
        'stocks': stocks,
        'stocks1': stocks1,
        'stocks2': stocks2,
    })


# homepage
def home(request):
    images1 = Homecontent1.objects.all()
    images2 = Homecontent2.objects.all()
    images3 = Homecontent3.objects.all()
    images = Homecontent4.objects.all()
    images4 = Homecontent5.objects.all()
    images5 = Homecontent6.objects.all()
    images6 = Homecontent7.objects.all()

    return render(request, 'home.html', {
        'images': images,
        'images1': images1,
        'images2': images2,
        'images3': images3,
        'images4': images4,
        'images5': images5,
        'images6': images6,
    })


def partner(request):
    images1 = Partnercontent1.objects.all()
    images2 = Partnercontent2.objects.all()

    if request.method == 'POST':
        form = PartnerForm(request.POST)
        if form.is_valid():
            return redirect('home')
    else:
        form = PartnerForm()

    return render(request, 'partner.html', {
        'form': form,
        'images1': images1,
        'images2': images2,
        })


def register_view(request):
    regis=Registercontent.objects.all()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful! You are now logged in.')
            return redirect('home')
        else:
            messages.error(request, 'Registration failed. Please correct the errors below.')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {
        'form': form,
        'regis':regis,
        })

def login_view(request):
    logins=Logincontent.objects.all()
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            
            user = authenticate(request, username=email, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, 'Login successful!')
                return redirect('home')
            else:
                messages.error(request, 'Invalid email or password.')
    else:
        form = LoginForm()
    return render(request, 'login.html', {
        'form': form,
        'logins':logins,
        })