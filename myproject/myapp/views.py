from django.shortcuts import render,redirect
from myapp.models import *
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required
def homepage(request):
    return render(request,'homepage.html')

def signuppage(request):
    if request.method=='POST':
        username=request.POST.get('username')
        full_name=request.POST.get('full_name')
        city=request.POST.get('city')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')

        user_exist=CustomUser.objects.filter(username=username).exists()
        if user_exist:
            messages.warning(request,'User name already taken')
            return redirect('loginpage')

        if password==confirm_password:
            CustomUser.objects.create_user(
               username=username,
               full_name=full_name,
               city_name=city,
               password=password,
            )
            return redirect('loginpage')
    return render(request,'signuppage.html')

def loginpage(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        user=authenticate(username=username,password=password)
        if user:
            login(request,user)
            messages.success(request,'you loggedin successfully')
            return redirect('homepage')
        else:
            messages.warning(request,'Invalid credentials')
            return redirect('loginpage')

            
    
    return render(request,'loginpage.html')

def logoutpage(request):
    logout(request)
    return redirect('loginpage')
