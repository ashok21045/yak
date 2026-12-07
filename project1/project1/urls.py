from django.contrib import admin
from django.urls import include, path
from core.views import * # Import the home view from the core app
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),  # Set the home view as the root URL
    path('hotel-menu/tables/<int:table_id>/', hotel_menu, name='hotel-menu'),
    path('about-us/', about_us, name='about-us'),
    path('cart/', cart, name='cart'),  
    # path('tables/<int:table_id>/', tables, name='tables'),
    path('orders/', order_view, name='orders'),
    path('orders/status/<str:order_id>/', order_status_view, name='order-status-api'),

    path('accounts/', include('accounts.urls')),  # Include the accounts app URLs

    path('payment/', payment_view, name='payment'),
    path('payment/confirm/', payment_confirm_view, name='payment-confirm'),


]
    
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)        