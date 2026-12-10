from django.contrib import admin
from django.urls import include, path
from core.views import * # Import the home view from the core app
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from django.contrib.auth import views as auth_views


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
     path(
        'password-reset/',
        auth_views.PasswordResetView.as_view(
            template_name='accounts/password_reset_form.html',
            email_template_name='accounts/password_reset_email.html',
            subject_template_name='accounts/password_reset_subject.txt',
            success_url='done'
        ),
        name='password_reset'
    ),

    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='accounts/password_reset_done.html'
        ),
        name='password_reset_done'
    ),

    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='accounts/password_reset_confirm.html'
        ),
        name='password_reset_confirm'
    ),

    path(
        'reset/done/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='accounts/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),


]
    
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)        