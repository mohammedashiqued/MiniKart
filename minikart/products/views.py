from django.shortcuts import render, get_object_or_404
from django.core.files.storage import FileSystemStorage, default_storage
from django.core.paginator import Paginator
from customers.models import WishlistItem
from orders.models import OrderedItem
from themes.models import SiteSettings
from products.models import Product


def _get_wishlist_ids(user):
    if not user.is_authenticated:
        return set()
    customer = getattr(user, 'customer_profile', None)
    if customer is None:
        return set()
    return set(
        WishlistItem.objects
        .filter(customer=customer)
        .values_list('product_id', flat=True)
    )


# Create your views here.
def index(request):
    featured_product=Product.objects.order_by('priority')[:4]
    latest_product=Product.objects.order_by('-id')[:8]
    banners_qs = SiteSettings.objects.exclude(banner='').order_by('-id')
    if isinstance(default_storage, FileSystemStorage):
        banners = [
            item for item in banners_qs
            if item.banner and item.banner.storage.exists(item.banner.name)
        ]
    else:
        banners = list(banners_qs)
    context={
        'featured_product':featured_product,
        'latest_product':latest_product,
        'banners': banners,
        'wishlist_ids': _get_wishlist_ids(request.user),
    }
    return render(request, 'index.html', context)

def list_product(request):
    page=1
    if request.GET.get('page'):
        page=request.GET.get('page')
    product_list=Product.objects.order_by('priority') #priority based sorting use [ order_by('priority') ] . 
    product_paginator=Paginator(product_list,4)
    product_list=product_paginator.get_page(page)
    context={
        'products':product_list,
        'wishlist_ids': _get_wishlist_ids(request.user),
    }
    
    return render(request,'products.html',context)

def product_details(request,pk):
    product=get_object_or_404(Product, id=pk)
    in_wishlist = False
    if request.user.is_authenticated:
        customer = getattr(request.user, 'customer_profile', None)
        if customer is not None:
            in_wishlist = WishlistItem.objects.filter(customer=customer, product=product).exists()
    context={'product':product, 'sizes': OrderedItem.SIZE_CHOICE, 'in_wishlist': in_wishlist}
    return render(request,'product_details.html',context)
