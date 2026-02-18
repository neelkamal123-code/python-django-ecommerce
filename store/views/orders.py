from django.shortcuts import render
from django.views import View

from store.models.orders import Order


class OrderView(View):
    def get(self, request):
        customer_id = request.session.get("customer")
        orders = Order.get_orders_by_customer(customer_id) if customer_id else []
        return render(request, "orders.html", {"orders": orders})
