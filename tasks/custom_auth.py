from functools import wraps
from django.shortcuts import redirect

def auth_required_custom(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        # 🔍 DEBUG LINE (VERY IMPORTANT)
        print("Decorator called, user:", request.user, "authenticated:", request.user.is_authenticated)

        if not request.user.is_authenticated:
            return redirect("/access-denied/")

        return view_func(request, *args, **kwargs)
    return wrapper
