
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from products.models import Product
from .models import Order, OrderedItem

# retrieves the user's cart or creates a new one
def get_cart(customer):
    cart_item, _ = Order.objects.get_or_create(
        owner=customer,
        order_status=Order.CART_STAGE,
        delete_status=Order.LIVE,
    )
    return cart_item


# shows existing cart , never create new cart for user
#cart_item = get_cart(request.user.customer_profile)
@login_required(login_url='account')
def show_cart(request):
    cart_item = Order.objects.filter(
        owner=request.user.customer_profile,
        order_status=Order.CART_STAGE,
        delete_status=Order.LIVE,
    ).first()
    
    return render(request, 'cart.html', {'cart': cart_item  })


# removes product from cart
@login_required(login_url='account')
def remove_products(request,pk):
    item=OrderedItem.objects.get(pk=pk)
    if item:
        item.delete()
    return redirect('cart')

@login_required(login_url='account')
@require_POST
def checkout_cart(request):
    customer = request.user.customer_profile
    cart = Order.objects.filter(
        owner=customer,
        order_status=Order.CART_STAGE,
        delete_status=Order.LIVE,
    ).first()

    if cart is None or not cart.added_item.exists():
        messages.error(request, "Your cart is empty. Add items before confirming.")
        return redirect('cart')
    cart.order_status = Order.ORDER_CONFIRMED
    cart.total_amount = cart.cart_total
    cart.save()
    messages.success(
        request,
        "Your order is confirmed. Your items will be delivered within 2 days.",
    )
    return redirect('cart')
        
@login_required(login_url='account')
def show_orders(request):
    customer = request.user.customer_profile
    all_orders = (
        Order.objects
        .filter(owner=customer, delete_status=Order.LIVE)
        .exclude(order_status=Order.CART_STAGE)
        .order_by('-created_at')
    )
    context = {'orders': all_orders}
    return render(request, 'orders.html', context)
  
    

# adds product to cart
@login_required(login_url='account')
@require_POST
def add_to_cart(request):
    customer = request.user.customer_profile
    product = get_object_or_404(Product, id=request.POST.get('product_id'))
    try:
        quantity = max(1, int(request.POST.get('quantity', 1)))
    except ValueError:
        quantity = 1

    if product.has_sizes:
        size = request.POST.get('size', '')
        if size not in dict(OrderedItem.SIZE_CHOICE):
            messages.error(request, "Please select a valid size.")
            return redirect('product_detail', product.id)
    else:
        size = ''   # no-size product: ignore any size sent by browser

    cart = get_cart(customer)
    item, created = OrderedItem.objects.get_or_create(
        owner=cart,
        product=product,
        size=size,
        defaults={'quantity': quantity},
    )
    if not created:
        item.quantity += quantity
        item.save()

    return redirect('cart')
