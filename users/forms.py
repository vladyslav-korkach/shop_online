from django import forms
from django.contrib.auth.forms import (
    AuthenticationForm,
    UserCreationForm, 
    UserChangeForm,
    PasswordResetForm,
    SetPasswordForm
)
from .models import User

class BootstrapMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                "class": "form-control"
            })

class CustomUserCreationForm(BootstrapMixin, UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("email", "username")


class CustomUserChangeForm(BootstrapMixin, UserChangeForm):
    class Meta:
        model = User
        fields = (
            "email", 
            "username", 
            "role", 
            "is_active", 
            "is_staff", 
            "is_superuser",
            "groups",
            "user_permissions",
        )

class CustomAuthenticationForm(BootstrapMixin, AuthenticationForm):
    username = forms.EmailField(label="Email")

class CustomPasswordResetForm(BootstrapMixin, PasswordResetForm):
    pass

class CustomSetPasswordForm(BootstrapMixin, SetPasswordForm):
    pass