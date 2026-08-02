from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required 

from .forms import RegisterForm,LoginForm


def register(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"],
            )

            messages.success(
                request,
                "Registration Successful."
            )

            return redirect("login")

    else:
        form = RegisterForm()

    return render(
        request,
        "accounts/register.html",
        {"form": form},
    )


def login_view(request):

    if request.user.is_authenticated:
        return redirect("dashboard")
    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = authenticate(
            request,
            username=form.cleaned_data['username'],
            password=form.cleaned_data['password'],
        )

        if user:
            login(request,user)

            next_url = request.GET.get('next')

            if next_url:
                return redirect(next_url)

            return redirect('dashboard')
            
        form.add_error(
            None,
            "Invalid username or password."
        )

    else:
        form = LoginForm()

    return render(
        request,
        "accounts/login.html",
        {
            "form": form
        }
    )


@login_required
def dashboard(request):
    return render(
        request,
        "accounts/dashboard.html"
    )


def logout_view(request):
    logout(request)
    return redirect('login')

from django.http import HttpResponse
def test_session(request):
    request.session['hello']='world'
    return HttpResponse(request.session.session_key)


def no_session(request):
    return HttpResponse("Hello")