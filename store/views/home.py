from django.shortcuts import redirect, render
from django.views import View

from store.models.category import Category
from store.models.products import Products


class Index(View):
    def post(self, request):
        product = request.POST.get("product")
        remove = request.POST.get("remove")
        cart = request.session.get("cart", {})

        if product:
            product_id = str(product)
            quantity = cart.get(product_id, 0)
            if remove:
                if quantity <= 1:
                    cart.pop(product_id, None)
                else:
                    cart[product_id] = quantity - 1
            else:
                cart[product_id] = quantity + 1
            request.session["cart"] = cart

        return redirect("homepage")

    def get(self, request):
        if not request.session.get("cart"):
            request.session["cart"] = {}

        category_id = request.GET.get("category")
        categories = Category.get_all_categories()
        products = Products.get_all_products_by_categoryid(category_id)

        data = {
            "products": products,
            "categories": categories,
            "selected_category": category_id,
        }
        return render(request, "index.html", data)
