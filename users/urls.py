from django.contrib.auth import views as auth_view
from django.urls import path

from .forms import (
    CustomAuthenticationForm, 
    CustomPasswordResetForm, 
    CustomSetPasswordForm
)
from .views import SignUpView

app_name = "users"

urlpatterns = [
    path("signup/", SignUpView.as_view(), name="signup"),
    path(
        "login/", 
        auth_view.LoginView.as_view(
            template_name="users/login.html",
            authentication_form=CustomAuthenticationForm,
            redirect_authenticated_user=True,
        ), 
        name="login"),
    path("logout/", auth_view.LogoutView.as_view(), name="logout"),
    path(
        "password-reset/",
        auth_view.PasswordResetView.as_view(
            template_name="users/password_reset.html",
            form_class=CustomPasswordResetForm,
            email_template_name="users/password_reset_email.html",
            subject_template_name="users/password_reset_subject.txt",
            success_url="/users/password-reset/done/",
        ),
        name="password_reset",
    ),
    path(
        "password_reset/done/",
        auth_view.PasswordResetDoneView.as_view(
            template_name="users/password_reset_done.html"
        ),
        name="password_reset_done",
    ),
    path(
        "reset/<uid64>/<token>/",
        auth_view.PasswordResetConfirmView.as_view(
            template_name="users/password_reset_confirm.html",
            form_class=CustomSetPasswordForm,
            success_url="/users/reset/done",
        ),
        name="password_reset_confirm",
    ),
    path(
        "reset/done/",
        auth_view.PasswordResetCompleteView.as_view(
            template_name="users/password_reset_complete.html"
        ), 
        name="password_reset_complete"
    )
]