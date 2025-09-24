from django.urls import path

from .views import csrf, login_view, logout_view, me_view

urlpatterns = [
    path("csrf/", csrf),  # GET -> sets csrftoken cookie
    path("auth/login/", login_view),  # POST email+password
    path("auth/logout/", logout_view),  # POST
    path("auth/me/", me_view),  # GET current user
]
