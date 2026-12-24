from django.shortcuts import render
from . models import Product
from django.core.paginator import Paginator
from orders.models import OrderedItem
from django.shortcuts import render, get_object_or_404

# Create your views here.
def index(request):
    featured_product=Product.objects.order_by('priority')[:4]
    latest_product=Product.objects.order_by('-id')[:8]
    context={
        'featured_product':featured_product,
        'latest_product':latest_product
    }
    return render(request, 'index.html', context)

def list_product(request):
    page=1
    if request.GET.get('page'):
        page=request.GET.get('page')
    product_list=Product.objects.order_by('priority') #priority based sorting use [ order_by('priority') ] . 
    product_paginator=Paginator(product_list,4)
    product_list=product_paginator.get_page(page)
    context={'products':product_list}
    
    return render(request,'products.html',context)

def product_details(request,pk):
    product=get_object_or_404(Product, id=pk)
    context={'product':product, 'sizes': OrderedItem.SIZE_CHOICE}
    return render(request,'product_details.html',context)
