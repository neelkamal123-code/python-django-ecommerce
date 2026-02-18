from django.shortcuts import redirect


def auth_middleware(get_response):
    def middleware(request, *args, **kwargs):
        if not request.session.get("customer"):
            return redirect(f"/login/?return_url={request.path}")
        return get_response(request, *args, **kwargs)

    return middleware
