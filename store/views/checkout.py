import uuid

from django.shortcuts import redirect
from django.views import View

from store.models.customer import Customer
from store.models.orders import Order
from store.models.products import Products


class CheckOut(View):
    def post(self, request):
        address = request.POST.get("address", "").strip()
        phone = request.POST.get("phone", "").strip()
        payment_method = request.POST.get("payment_method", Order.PaymentMethod.COD)
        customer_id = request.session.get("customer")
        cart = request.session.get("cart", {})

        if not customer_id or not cart:
            return redirect("cart")

        products = Products.get_products_by_id(list(cart.keys()))
        transaction_id = f"TXN-{uuid.uuid4().hex[:10].upper()}"

        for product in products:
            quantity = cart.get(str(product.id), 0)
            if quantity <= 0:
                continue

            order = Order(
                customer=Customer(id=customer_id),
                product=product,
                price=product.price,
                address=address,
                phone=phone,
                quantity=quantity,
                payment_method=payment_method,
                payment_status=Order.PaymentStatus.PAID if payment_method != Order.PaymentMethod.COD else Order.PaymentStatus.PENDING,
                transaction_id=transaction_id if payment_method != Order.PaymentMethod.COD else "",
            )
            order.place_order()

        request.session["cart"] = {}
        return redirect("orders")
