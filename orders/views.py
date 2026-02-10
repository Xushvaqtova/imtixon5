from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from .models import Order, OrderItem
from cart.models import CartItem


@login_required
def create_order(request):
    order = Order.objects.create(user=request.user)

    cart_items = CartItem.objects.filter(user=request.user)

    for item in cart_items:
        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity
        )

    cart_items.delete()
    return redirect('product_list')


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orders/my_orders.html', {'orders': orders})
