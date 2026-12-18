from django.core.mail import send_mail
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from pygments.styles import default

from users.forms import UserRegisterForm
from users.models import User
from config.settings import DEFAULT_FROM_EMAIL

from django.contrib.auth import login


class UserCreateView(CreateView):
    model = User
    form_class = UserRegisterForm
    success_url = reverse_lazy('users:login')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        send_mail(
            subject='Добро пожаловать в Online-store!',
            message=f'Добро пожаловать в Online-store! Мы рады что вы с нами!',
            from_email=DEFAULT_FROM_EMAIL,
            recipient_list=[user.email]
        )
        return super().form_valid(form)