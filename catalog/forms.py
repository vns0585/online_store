from django.core.exceptions import ValidationError
from django.forms import ModelForm, BooleanField

from catalog.models import Product


PROHIBITED_WORDS = ('казино', 'биржа', 'обман', 'криптовалюта', 'дешево', 'полиция', 'крипта', 'бесплатно', 'радар')


class ProductForm(ModelForm):
    class Meta:
        model = Product
        fields = '__all__'

    def __init__(self, *args, user=None, **kwargs):
        super(ProductForm, self).__init__(*args, **kwargs)
        if user is not None:
            self.fields['owner'].queryset = user.__class__.objects.filter(pk=user.pk)
            self.fields['owner'].initial = user
        if user and not user.has_perm('catalog.can_unpublish_product'):
            self.fields['is_published'].disabled = True
        self.fields['owner'].disabled = True
        for fild_name, field in self.fields.items():
            if isinstance(field, BooleanField):
                field.widget.attrs.update({'class': 'form-check-input', 'placeholder':field.help_text,
                                           'data-help': field.help_text})
            else:
                field.widget.attrs.update({'class': 'form-control', 'placeholder':field.help_text,
                                           'data-help': field.help_text})
            field.help_text = ''

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price < 0:
            raise ValidationError("Цена не может быть отрицательной.")
        return price

    def clean(self):
        cleaned_data = super().clean()
        name = cleaned_data.get('name') or ''
        description = cleaned_data.get('description') or ''

        for field_name, value in (('name', name), ('description', description)):
            value_lower = value.lower()
            found = [word for word in PROHIBITED_WORDS if word in value_lower]
            if found:
                self.add_error(field_name, f"Недопустимые слова: {', '.join(found)}")

        return cleaned_data


class ProductModeratorForm(ModelForm):
    class Meta:
        model = Product
        fields = ('is_published', )
