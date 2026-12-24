from django.contrib import admin
from .models import Order, OrderedItem

# admin access to ordered items



@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'owner', 'order_status', 'total_amount', 'created_at')
    list_filter = ['order_status', 'created_at']
    readonly_fields = ('total_amount',)
    search_fields = (
        '=id',
        'owner__user__username',
        'owner__user__email',
        'owner__phone',
    )