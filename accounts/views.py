from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import RegisterForm


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('restaurants:home')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)      
        messages.success(self.request, 'Добро пожаловать! Регистрация прошла успешно.')
        return redirect(self.success_url)