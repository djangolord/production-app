from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import UserSignUpForm

# Create your views here.

def register_view(request):
    if request.method == "POST":
        form = UserSignUpForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserSignUpForm()

    return render(request, "register.html", {"form": form})

@login_required
def profile_view(request):
    return render(request, "profile.html")
