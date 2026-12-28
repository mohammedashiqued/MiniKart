from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from products.models import Product
from .models import Customer, WishlistItem


def _get_customer_profile(user):
    customer, _ = Customer.objects.get_or_create(
        user=user,
        defaults={
            'name': user.get_full_name() or user.username,
            'address': '',
            'phone': '',
        },
    )
    return customer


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
            Customer.objects.create(
                name=username,
                user=user_accounts,
                phone=phone,
                address=address
            )
            success_message="User registred Successfully,Please Login"
            messages.success(request,success_message)
        except Exception:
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


@login_required(login_url='account')
def profile_view(request):
    customer = _get_customer_profile(request.user)
    if request.method == 'POST':
        name = (request.POST.get('name') or '').strip()
        email = (request.POST.get('email') or '').strip()
        phone = (request.POST.get('phone') or '').strip()
        address = (request.POST.get('address') or '').strip()

        if not name:
            messages.error(request, 'Full name is required.')
        elif len(phone) > 10:
            messages.error(request, 'Phone number must be at most 10 characters.')
        else:
            request.user.email = email
            request.user.save(update_fields=['email'])
            customer.name = name
            customer.phone = phone
            customer.address = address
            customer.save(update_fields=['name', 'phone', 'address', 'updated_at'])
            messages.success(request, 'Your profile has been updated.')
            return redirect('profile')

    return render(request, 'profile.html', {'customer': customer})


@login_required(login_url='account')
def wishlist_view(request):
    customer = _get_customer_profile(request.user)
    wishlist_items = (
        WishlistItem.objects
        .filter(customer=customer, product__delete_status=Product.LIVE)
        .select_related('product')
    )
    return render(request, 'wishlist.html', {'wishlist_items': wishlist_items})


@login_required(login_url='account')
@require_POST
def toggle_wishlist(request, product_id):
    customer = _get_customer_profile(request.user)
    product = get_object_or_404(Product, id=product_id, delete_status=Product.LIVE)
    item = WishlistItem.objects.filter(customer=customer, product=product).first()
    if item:
        item.delete()
        messages.success(request, f'"{product.title}" removed from your wishlist.')
    else:
        WishlistItem.objects.create(customer=customer, product=product)
        messages.success(request, f'"{product.title}" added to your wishlist.')

    next_url = request.POST.get('next', '')
    if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        return redirect(next_url)
    return redirect('product_details', pk=product.id)


@login_required(login_url='account')
@require_POST
def remove_wishlist(request, pk):
    customer = _get_customer_profile(request.user)
    item = get_object_or_404(WishlistItem, pk=pk, customer=customer)
    item.delete()
    messages.success(request, 'Item removed from your wishlist.')
    return redirect('wishlist')
