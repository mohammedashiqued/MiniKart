
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from customers.models import Customer
from products.models import Product
from orders.models import Order, OrderedItem

# retrieves the user's cart or creates a new one
def get_cart(customer):
    cart_item, _ = Order.objects.get_or_create(
        owner=customer,
        order_status=Order.CART_STAGE,
        delete_status=Order.LIVE,
    )
    return cart_item


def _get_customer(user):
    customer, _ = Customer.objects.get_or_create(
        user=user,
        defaults={
            'name': user.get_full_name() or user.username,
            'address': '',
            'phone': '',
        },
    )
    return customer


# shows existing cart , never create new cart for user
#cart_item = get_cart(request.user.customer_profile)
@login_required(login_url='account')
def show_cart(request):
    cart_item = Order.objects.filter(
        owner=_get_customer(request.user),
        order_status=Order.CART_STAGE,
        delete_status=Order.LIVE,
    ).prefetch_related('added_item__product').first()
    items = (
        cart_item.added_item.select_related('product').order_by('id')
        if cart_item else []
    )
    return render(request, 'cart.html', {'cart': cart_item, 'cart_items': items})


# removes product from cart
@login_required(login_url='account')
def remove_products(request,pk):
    item = get_object_or_404(
        OrderedItem,
        pk=pk,
        owner__owner=_get_customer(request.user),
        owner__order_status=Order.CART_STAGE,
    )
    item.delete()
    return redirect('cart')


@login_required(login_url='account')
@require_POST
def update_quantity(request, pk):
    item = get_object_or_404(
        OrderedItem,
        pk=pk,
        owner__owner=_get_customer(request.user),
        owner__order_status=Order.CART_STAGE,
    )
    action = request.POST.get('action')
    if action == 'inc':
        item.quantity += 1
        item.save(update_fields=['quantity'])
    elif action == 'dec' and item.quantity > 1:
        item.quantity -= 1
        item.save(update_fields=['quantity'])
    return redirect('cart')

@login_required(login_url='account')
@require_POST
def checkout_cart(request):
    customer = _get_customer(request.user)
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
    customer = _get_customer(request.user)
    all_orders = (
        Order.objects
        .filter(owner=customer, delete_status=Order.LIVE)
        .exclude(order_status=Order.CART_STAGE)
        .prefetch_related('added_item__product')
        .order_by('-created_at')
    )
    context = {'orders': all_orders}
    return render(request, 'orders.html', context)
  
    

# adds product to cart
@login_required(login_url='account')
@require_POST
def add_to_cart(request):
    customer = _get_customer(request.user)
    product = get_object_or_404(Product, id=request.POST.get('product_id'))
    try:
        quantity = max(1, int(request.POST.get('quantity', 1)))
    except ValueError:
        quantity = 1

    if product.has_sizes:
        size = request.POST.get('size', '')
        if size not in dict(OrderedItem.SIZE_CHOICE):
            messages.error(request, "Please select a valid size.")
            return redirect('product_details', product.id)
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
