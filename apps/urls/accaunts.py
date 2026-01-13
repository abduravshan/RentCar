from django.urls import path

from apps.views.accaunts import register_view, login_view, me_view, logout_view, edit_profile_view, verify_view

urlpatterns = [
    path("register/", register_view, name="register"),
    path("login/", login_view, name="login"),
    path("me/", me_view, name="me"),
    path("logout/", logout_view, name="logout"),
    path("edit/", edit_profile_view, name="edit_profile"),
    path("verify/", verify_view, name="verify"),
]

