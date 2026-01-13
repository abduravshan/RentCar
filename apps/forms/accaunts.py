from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import check_password

User = get_user_model()



class RegisterForm(UserCreationForm):
    name = forms.CharField(max_length=150, label="Ism")
    email = forms.EmailField(max_length=254, label="Email")

    class Meta:
        model = User
        fields = ["name", "email", "password1", "password2"]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data.get("name")  # name ni first_name ga yozamiz
        user.username = self.cleaned_data.get("email")
        user.email = self.cleaned_data.get("email")
        if commit:
            user.save()
        return user


class LoginForm(forms.Form):
    email = forms.EmailField(max_length=254, label="Email")
    password = forms.CharField(widget=forms.PasswordInput, label="Parol")


class EditProfileForm(forms.ModelForm):
    old_password = forms.CharField(
        widget=forms.PasswordInput,
        required=False,
        label="Eski parol"
    )
    new_password = forms.CharField(
        widget=forms.PasswordInput,
        required=False,
        label="Yangi parol"
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput,
        required=False,
        label="Yangi parol (takror)"
    )

    class Meta:
        model = User
        fields = ["username", "email"]

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user")  # view dan keladi
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()

        old_password = cleaned_data.get("old_password")
        new_password = cleaned_data.get("new_password")
        confirm_password = cleaned_data.get("confirm_password")

        if new_password or confirm_password:
            if not old_password:
                raise forms.ValidationError("Parolni o‘zgartirish uchun eski parolni kiriting.")

            if not check_password(old_password, self.user.password):
                raise forms.ValidationError("Eski parol noto‘g‘ri.")

            if new_password != confirm_password:
                raise forms.ValidationError("Yangi parollar mos emas.")

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        new_password = self.cleaned_data.get("new_password")
        if new_password:
            user.set_password(new_password)
        if commit:
            user.save()
        return user


class VerifyForm(forms.Form):
    code = forms.CharField(
        max_length=6,
        min_length=6,
        widget=forms.TextInput(attrs={
            "placeholder": "Tasdiqlash kodi",
            "class": "form-control"
        }),
        label="Tasdiqlash kodi"
    )
