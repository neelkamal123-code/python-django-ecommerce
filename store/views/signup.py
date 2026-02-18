from django.contrib.auth.hashers import make_password
from django.shortcuts import redirect, render
from django.views import View

from store.models.customer import Customer


class Signup(View):
    def get(self, request):
        return render(request, "signup.html")

    def post(self, request):
        data = request.POST
        first_name = data.get("firstname", "").strip()
        last_name = data.get("lastname", "").strip()
        phone = data.get("phone", "").strip()
        email = data.get("email", "").strip().lower()
        password = data.get("password", "")

        customer = Customer(
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            email=email,
            password=password,
        )
        error_message = self.validate_customer(customer)

        values = {
            "first_name": first_name,
            "last_name": last_name,
            "phone": phone,
            "email": email,
        }

        if error_message:
            return render(request, "signup.html", {"error": error_message, "values": values})

        customer.password = make_password(password)
        customer.register()
        request.session["customer"] = customer.id
        return redirect("homepage")

    @staticmethod
    def validate_customer(customer):
        if not customer.first_name:
            return "Please enter your first name."
        if len(customer.first_name) < 2:
            return "First name must be at least 2 characters."
        if not customer.last_name:
            return "Please enter your last name."
        if len(customer.last_name) < 2:
            return "Last name must be at least 2 characters."
        if not customer.phone:
            return "Please enter your phone number."
        if len(customer.phone) < 10:
            return "Phone number must be at least 10 digits."
        if len(customer.password) < 6:
            return "Password must be at least 6 characters."
        if len(customer.email) < 5:
            return "Please enter a valid email address."
        if customer.is_exists():
            return "Email address is already registered."
        return None
