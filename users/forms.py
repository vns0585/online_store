from django.contrib.auth.forms import UserCreationForm
from django.forms import BooleanField

from users.models import User


class UserRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('email', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for fild_name, field in self.fields.items():
            if isinstance(field, BooleanField):
                field.widget.attrs.update({'class': 'form-check-input',
                                           'data-help': field.help_text})
            else:
                field.widget.attrs.update({'class': 'form-control',
                                           'data-help': field.help_text})
