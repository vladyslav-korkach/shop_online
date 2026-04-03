from django.contrib.auth import login
from django.shortcuts import redirect
from django.views.generic import CreateView

from .forms import CustomUserCreationForm

class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    template_name = "users/signup.html"

    def form_valid(self, form):
        user = form.save(commit=False)
        user.role = user.Roles.CUSTOMER
        user.save()
        login(self.request, user)
        return redirect("/")


