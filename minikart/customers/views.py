from django.shortcuts import render,redirect
from . models import Customer
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from django.contrib import messages 

#logout function
def sign_out(request):
    logout(request)
    return redirect('index')

# register form views data
def user_accounts(request):
    if request.POST and 'register' in request.POST:
        
        try:
            username=request.POST.get('username')
            password=request.POST.get('password')
            email=request.POST.get('email')
            phone=request.POST.get('phone')
            address=request.POST.get('address')  
            
            #user account creation
            user_accounts=User.objects.create_user(  
                username=username,
                password=password,
                email=email
            )
            #customer profile creation
            customer_accounts=Customer.objects.create(
                name=username,
                user=user_accounts,
                phone=phone,
                address=address
            )
            success_message="User registred Successfully,Please Login"
            messages.success(request,success_message)
        except Exception as e:
            error_message="Duplicate username or invalid inputs"
            messages.error(request,error_message)
            
    if request.POST and 'login' in request.POST:
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(username=username,password=password)
        if user:
            login(request,user)
            return redirect('index')
        else:
            messages.error(request,'invalid user credentials,check username and password')
        
    return render(request,'account.html')
