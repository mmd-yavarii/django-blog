from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth import login , logout , update_session_auth_hash
from django.urls import reverse
from django.utils.http import urlsafe_base64_encode , urlsafe_base64_decode
from django.utils.encoding import force_bytes
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.core.mail import send_mail

from django.contrib.auth.forms import AuthenticationForm, PasswordResetForm , PasswordChangeForm , SetPasswordForm
from .forms import CreateAccountForm, EditUserForm

from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_GET , require_POST , require_http_methods

from django.contrib.auth.models import User
from blog.models import PostModel


token_obj = PasswordResetTokenGenerator()


# redirect user if loged in 
def redirect_authenticated_user(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("accounts:profile")

        return view_func(request, *args, **kwargs)

    return wrapper


# create account 
@require_http_methods(["GET", 'POST'])
@redirect_authenticated_user
def signup_view (request):
    form = CreateAccountForm()

    if request.method == "POST":
        form = CreateAccountForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request , user)
            return redirect("accounts:profile")

    return render(request , "signup.html" , {"form" : form})


# login account 
@require_http_methods(["GET", 'POST'])
@redirect_authenticated_user
def login_view (request):
    form = AuthenticationForm(request)

    if request.method == 'POST':
        form = AuthenticationForm(request , request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request , user)
            return redirect("accounts:profile")

    return render(request , "login.html" , {'form' : form})


# logout account 
@require_POST
@login_required(login_url="accounts:login")
def logout_view (request):
    logout(request)
    return redirect("accounts:login")


# profle 
@login_required(login_url="accounts:login")
@require_GET
def profile_view (request):
    posts =  PostModel.objects.filter(author=request.user)
    return render(request , "profile.html" , {"posts" : posts})


# edit profile 
@login_required(login_url="accounts:login")
@require_http_methods(["GET" , "POST"])
def profile_edit (request):
    form = EditUserForm(instance=request.user)

    if request.method == "POST":
        form = EditUserForm(request.POST , instance=request.user)
        if form.is_valid():
            form.save()
            return redirect("accounts:profile")
    
    return render(request , "profile_edit.html" , {"form" : form})


# change password 
@login_required(login_url="accounts:login")
@require_http_methods(["GET" , "POST"])
def password_change (request):
    form = PasswordChangeForm(request.user)

    if request.method == "POST":
        form = PasswordChangeForm(request.user , request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request , request.user)
            return redirect("accounts:profile")

    return render(request , "password_change.html" , {'form' : form})



# reset password and send reset link email 
@redirect_authenticated_user
@require_http_methods(["GET" , "POST"])
def password_reset_view (request):
    form = PasswordResetForm()

    if request.method == "POST":
        form = PasswordResetForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            user = get_object_or_404(User , email=email)    
            uidb64 = urlsafe_base64_encode(force_bytes(user.pk))
            token = token_obj.make_token(user)
            url = request.build_absolute_uri(
                reverse("accounts:confirm_pass", args=[uidb64, token])
            )            
            send_mail(
                subject="Password Reset",
                message=f"Click this link to reset your password:\n{url}",
                from_email=None,
                recipient_list=[email],
                fail_silently=False,
            )

            return render(request, "email_sent.html")

    return render(request , "password_reset.html" , {'form' : form})



# confirm reset password 
@redirect_authenticated_user
@require_http_methods(["GET" , "POST"])
def confirm_pass_view (request , uidb64 , token):
    uid = urlsafe_base64_decode(uidb64).decode()
    user = get_object_or_404(User , pk=uid)
    form = SetPasswordForm(user)

    if not token_obj.check_token(user , token):
        return render(request, "confirm_pass_view.html", {"form": form,"validlink": False})
    
    if request.method == "POST":
        form = SetPasswordForm(user , request.POST)
        if form.is_valid():
            form.save()
            login(request , user)
            return redirect('accounts:profile')

    return render(request, "confirm_pass_view.html", {"form": form,"validlink": True})
