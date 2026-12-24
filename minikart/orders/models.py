from django.db import models
from customers.models import Customer
from products.models import Product


# cart models here
class Order(models.Model):
    LIVE=1
    DELETE=0
    DELETE_CHOICES = ((LIVE,'Live'),(DELETE,'Delete'))
    CART_STAGE=0
    ORDER_CONFIRMED=1
    ORDER_PROCESSED=2
    ORDER_DELIVERD=3
    ORDER_REJECTED=4
    STATUS_CHOICE=((ORDER_PROCESSED,'ORDER_PROCESSED'),
                   (ORDER_DELIVERD,'ORDER_DELIVERD'),
                   (ORDER_REJECTED,'ORDER_REJECTED'),
                   (ORDER_CONFIRMED,'ORDER_CONFIRMED'))
    order_status=models.IntegerField(choices=STATUS_CHOICE,default=CART_STAGE)
    owner=models.ForeignKey(Customer,on_delete=models.SET_NULL,null=True ,related_name='orders')
    delete_status = models.IntegerField(choices=DELETE_CHOICES,default=LIVE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    def __str__(self) -> str:
        return "order -{}-{}".format(self.id,self.owner.name)
    
    @property
    def cart_total(self):
        return sum(
            (item.product.price * item.quantity
             for item in self.added_item.select_related('product')
             if item.product),0,)
    
class OrderedItem(models.Model):
    SIZE_CHOICE=(
        ('S', 'Small'),
        ('M', 'Medium'),
        ('L', 'Large'),
        ('XL', 'XL'),   
    )
    
    product=models.ForeignKey(Product,on_delete=models.SET_NULL,null=True ,related_name='add_cart')
    quantity=models.IntegerField(default=1)
    size=models.CharField(max_length=2, choices=SIZE_CHOICE, blank=True, default='')
    owner=models.ForeignKey(Order, on_delete=models.CASCADE, related_name='added_item')
    
