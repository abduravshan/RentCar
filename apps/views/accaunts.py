from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from apps.forms.accaunts import (
    RegisterForm,
    VerifyForm,
    LoginForm,
    EditProfileForm
)
from apps.utils import send_verification_code

User = get_user_model()


# ------------------------------
#  REGISTER (EMAIL + VERIFICATION)
# ------------------------------
def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password1"]  # <-- password1 ishlatiladi

            # Send code → Gmail
            code = send_verification_code(email)

            # Save to session
            request.session["email"] = email
            request.session["password"] = password
            request.session["verification_code"] = code

            messages.success(request, "Gmailga tasdiqlash kodi yuborildi.")
            return redirect("verify")
    else:
        form = RegisterForm()

    return render(request, "registration.html", {"form": form})


# ------------------------------
#  VERIFY CODE
# ------------------------------
def verify_view(request):
    if "email" not in request.session:
        return redirect("register")

    if request.method == "POST":
        form = VerifyForm(request.POST)
        if form.is_valid():
            if form.cleaned_data["code"] == request.session["verification_code"]:

                email = request.session["email"]
                password = request.session["password"]

                user = User.objects.create_user(
                    username=email.split("@")[0],
                    email=email,
                    password=password
                )
                login(request, user)

                # Clear session
                del request.session["verification_code"]
                del request.session["email"]
                del request.session["password"]

                messages.success(request, "Ro‘yxatdan o‘tish muvaffaqiyatli!")
                return redirect("me")
            else:
                messages.error(request, "Kod xato")
    else:
        form = VerifyForm()

    return render(request, "verify.html", {"form": form})


# ------------------------------
#  LOGIN
# ------------------------------
def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]

            user = authenticate(request, username=email, password=password)
            if user:
                login(request, user)
                return redirect("me")
            else:
                messages.error(request, "Email yoki parol noto‘g‘ri.")

    else:
        form = LoginForm()

    return render(request, "login.html", {"form": form})


# ------------------------------
#  PROFILE PAGE
# ------------------------------
@login_required
def me_view(request):
    return render(request, "user.html", {"user": request.user})


# ------------------------------
#  LOGOUT
# ------------------------------
def logout_view(request):
    logout(request)
    return redirect("login")


# ------------------------------
#  PROFILE EDIT (PASSWORD SUPPORT)
# ------------------------------
@login_required
def edit_profile_view(request):
    user = request.user

    if request.method == "POST":
        form = EditProfileForm(request.POST, instance=user, user=user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profil muvaffaqiyatli yangilandi.")
            return redirect("me")
    else:
        form = EditProfileForm(instance=user, user=user)

    return render(request, "edit_profile.html", {"form": form})
