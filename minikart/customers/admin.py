from django.contrib import admin
from .models import Customer, WishlistItem


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'user', 'phone', 'delete_status', 'created_at')
    search_fields = ('name', 'user__username', 'user__email', 'phone')


@admin.register(WishlistItem)
class WishlistItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'product', 'created_at')
    search_fields = ('customer__user__username', 'product__title')
