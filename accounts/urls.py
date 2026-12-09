from django.urls import path
from . import views

app_name = "accounts"

urlpatterns = [
    path('profile/' , views.profile_view , name="profile"),

    path("profile-edit/", views.profile_edit , name="profile_edit"),
    path("password-change/",views.password_change ,name="password_change"),
    
    path('signup/' , views.signup_view , name="signup"),
    path('logon/' , views.login_view , name="login"), 
    path('logout/' , views.logout_view , name="logout"),

    path("password-reset/", views.password_reset_view , name="password_reset"), 
    path('confirm-password/<uidb64>/<token>' , views.confirm_pass_view , name="confirm_pass")
]