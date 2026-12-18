from django import forms
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group, User
from django.shortcuts import redirect, render


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label="E-posta")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            reader_group, _ = Group.objects.get_or_create(name="Reader")
            user.groups.add(reader_group)
            messages.success(request, "Kayıt başarılı. Şimdi giriş yapabilirsin.")
            return redirect("login")
    else:
        form = RegisterForm()
    return render(request, "accounts/register.html", {"form": form})