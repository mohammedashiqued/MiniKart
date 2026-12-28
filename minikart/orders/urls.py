
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views
urlpatterns = [
    path('cart', views.show_cart,name='cart'),
    path('oders', views.show_orders,name='oders'),
    
    path('add_to_cart', views.add_to_cart,name='add_to_cart'),
    path('update_quantity/<int:pk>', views.update_quantity,name='update_quantity'),
    path('remove_item/<pk>', views.remove_products,name='remove_item'),
    path('checkout', views.checkout_cart,name='checkout'),  
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)