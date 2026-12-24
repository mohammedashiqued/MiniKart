from django import template

register = template.Library()

@register.simple_tag(name='gettotal')
def gettotal(cart):
    total=0
    for item in cart.added_item.select_related('product'):
        if item.product:
            total += item.product.price * item.quantity
    return total

            