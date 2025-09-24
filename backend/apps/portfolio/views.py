from django.http import HttpResponse, JsonResponse


def hello(request):
    return HttpResponse("Hello from Django!")


# @ensure_csrf_cookie
def csrf(request):
    # Returns ok and ensures csrftoken cookie set
    return JsonResponse({"ok": True})


def login_view(request):
    return HttpResponse("Login View!!")


def me_view(request):
    return HttpResponse("Profile view!")


def logout_view(request):
    return HttpResponse("Logout view!")
