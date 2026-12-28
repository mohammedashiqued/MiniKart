
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('account', views.user_accounts, name='account'),
    path('logout', views.sign_out, name='logout'),
    path('profile', views.profile_view, name='profile'),
    path('wishlist', views.wishlist_view, name='wishlist'),
    path('wishlist/toggle/<int:product_id>', views.toggle_wishlist, name='toggle_wishlist'),
    path('wishlist/remove/<int:pk>', views.remove_wishlist, name='remove_wishlist'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)