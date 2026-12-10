from django.db import transaction
from django.shortcuts import render, redirect
from django.urls import reverse
import json
import requests
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.shortcuts import render
from django.http import HttpResponse

from django.conf import settings
from .models import MenuItem, Payment, Table, Order, OrderItem
from .templates import core
from django.contrib import messages

# Create your views here.
def home(request):
    return render(request, 'core/home.html')

def hotel_menu(request, table_id):
    menu_items = MenuItem.objects.all()
    request.session['table_id'] = table_id
    return render(request, 'core/hotel-menu.html', {'menu_items': menu_items, 'table_id': table_id})

def about_us(request):
    return render(request, 'core/about-us.html')

def cart(request):
    table_id = request.session.get('table_id')
    print(f"Rendering cart for table_id: {table_id}")
    return render(request, 'core/cart.html', {'table_id': table_id})


def order_view(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        table_id = data.get("table_id") or request.session.get("table_id")
        selected_dishes = data.get("selectedDishes", [])
        print(f"Received order for table {table_id}: {selected_dishes}")

        with transaction.atomic():
            order = Order.objects.create(table_id=table_id, total=0)
            order_total = 0

            for item in selected_dishes:
                name = item.get("name")
                item_id = item.get("id")
                quantity = int(item.get("quantity") or 1)
                menu_item = (
                    MenuItem.objects.filter(id=item_id).first()
                    if item_id
                    else MenuItem.objects.filter(name=name).first()
                )
                if not menu_item:
                    continue

                line_total = menu_item.price * quantity
                OrderItem.objects.create(
                    order=order,
                    menu_item=menu_item,
                    quantity=quantity,
                    total_price=line_total,
                )
                order_total += line_total

            order.total = order_total
            order.save()

        order_ids = list(request.session.get('order_ids', []))
        order_ids.append(order.id)
        request.session['order_ids'] = order_ids
        request.session.modified = True

        return JsonResponse({
            "message": "Order received",
            "order_id": order.id,
            "table_id": table_id,
            "items": len(selected_dishes),
        })

    table_id = request.session.get('table_id')
    order_ids = request.session.get('order_ids', [])
    orders = (
        Order.objects.filter(id__in=order_ids)
        .prefetch_related('order_items__menu_item', 'table')
        .order_by('-id')
    )

    print(f"Rendering orders for table_id: {table_id}, orders: {orders}")
    return render(request, 'core/order-list.html', {'table_id': table_id, 'orders': orders})



def order_status_view(request, order_id):
    order = Order.objects.get(id=order_id)

    return JsonResponse({'order_id': order_id, 'status': order.status})

def payment_view(request):
    if request.method != 'POST':
        return redirect('orders')

    order_id = request.POST.get('order_id')
    try:
        order = Order.objects.get(id=order_id)
    except (Order.DoesNotExist, ValueError, TypeError):
        messages.error(request, "Order not found.")
        return redirect('orders')

    amount_in_paisa = int(round(order.total * 100))
    payment, created = Payment.objects.get_or_create(
        order=order,
        defaults={'amount': amount_in_paisa},
    )
    if not created and payment.status != Payment.STATUS.COMPLETED:
        payment.amount = amount_in_paisa

    url = "https://dev.khalti.com/api/v2/epayment/initiate/"
    return_url = request.build_absolute_uri(reverse('payment-confirm'))

    payload = {
        "return_url": return_url,
        "website_url": request.build_absolute_uri('/'),
        "amount": payment.amount,
        "purchase_order_id": str(payment.id),
        "purchase_order_name": f"Order #{order.id}",
        "customer_info": {
            "name": "Ram Bahadur",
            "email": "test@khalti.com",
            "phone": "9800000001",
        },
    }
    headers = {
        'Authorization': f'Key {settings.KHALTI_SECRET_KEY}',
        'Content-Type': 'application/json',
    }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=15)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException:
        messages.error(request, "Unable to connect to payment gateway.")
        return redirect('orders')

    payment_url = data.get('payment_url')
    pidx = data.get('pidx')
    if not payment_url or not pidx:
        messages.error(request, "Failed to initiate payment.")
        return redirect('orders')

    payment.pidx = pidx
    payment.save()
    return redirect(payment_url)


def payment_confirm_view(request):
    pidx = request.GET.get('pidx')
    if not pidx:
        messages.error(request, "Missing payment identifier.")
        return redirect('orders')

    url = "https://dev.khalti.com/api/v2/epayment/lookup/"
    headers = {
        'Authorization': f'Key {settings.KHALTI_SECRET_KEY}',
        'Content-Type': 'application/json',
    }

    try:
        response = requests.post(url, headers=headers, json={"pidx": pidx}, timeout=15)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException:
        messages.error(request, "Could not verify payment status.")
        return redirect('orders')

    lookup_pidx = data.get('pidx') or pidx
    total_amount = data.get('total_amount')
    khalti_status = data.get('status')

    try:
        payment = Payment.objects.get(pidx=lookup_pidx)
    except Payment.DoesNotExist:
        messages.error(request, "Payment record not found.")
        return redirect('orders')

    if khalti_status == 'Completed' and total_amount == payment.amount:
        payment.status = Payment.STATUS.COMPLETED
        payment.save()
        messages.success(request, "Payment successful!")
    else:
        payment.status = Payment.STATUS.FAILED
        payment.save()
        messages.error(request, "Payment failed. Please try again.")

    return redirect('orders')