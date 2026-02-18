from django.contrib.auth.hashers import check_password
from django.shortcuts import HttpResponseRedirect, redirect, render
from django.views import View

from store.models.customer import Customer


class Login(View):
    return_url = None

    def get(self, request):
        Login.return_url = request.GET.get("return_url")
        return render(request, "login.html")

    def post(self, request):
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        customer = Customer.get_customer_by_email(email)

        error_message = None
        if customer and check_password(password, customer.password):
            request.session["customer"] = customer.id
            if Login.return_url:
                redirect_url = Login.return_url
                Login.return_url = None
                return HttpResponseRedirect(redirect_url)
            return redirect("homepage")

        error_message = "Email or Password is invalid."
        return render(request, "login.html", {"error": error_message, "email": email})


def logout(request):
    request.session.clear()
    return redirect("login")
