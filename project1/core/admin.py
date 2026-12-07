from django.contrib import admin
from .models import MenuItem, Table, Order, OrderItem

admin.site.register(MenuItem)
admin.site.register(Table)
admin.site.register(OrderItem)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'table', 'status', 'total' , 'created_at']
    list_editable = ['status']
    search_fields = ['table__name']
    list_filter = ['status']