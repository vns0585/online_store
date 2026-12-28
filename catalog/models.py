from django.db import models

from users.models import User


class Category(models.Model):
    # наименование
    name = models.CharField(max_length=150, verbose_name='Наименование', help_text='Введите наименование категории')
    # описание
    description = models.TextField(verbose_name='Описание', help_text='Введите описание категории', blank=True,
                                   null=True)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']

    def __str__(self):
        return self.name


class Product(models.Model):
    # наименование
    name = models.CharField(max_length=150, verbose_name='Наименование', help_text='Введите наименование продукта')
    # описание
    description = models.TextField(verbose_name='Описание', help_text='Введите описание продукта')
    # изображение
    image = models.ImageField(upload_to='products/image', blank=True, null=True, verbose_name='Изображение',
                              help_text='Загрузите изображение продукта')
    # категория
    category = models.ForeignKey(to=Category, on_delete=models.SET_NULL, blank=True, null=True, related_name='products',
                                 verbose_name='Категория', help_text='Выберите категорию')
    # цена за покупку
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена', help_text='Введите цену')
    # дата создания
    created_at = models.DateTimeField(auto_now_add=True)
    # дата последнего изменения
    updated_at = models.DateTimeField(auto_now=True)
    # признак публикации
    is_published = models.BooleanField(verbose_name='Признак публикации', help_text='Отметьте, если нужно опубликовать',
                                       default=False)
    # владелец
    owner = models.ForeignKey(to=User, verbose_name='Владелец', help_text='Укажите владельца продукта',
                              on_delete=models.SET_NULL, blank=True, null=True, related_name='products')


    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'
        ordering = ['-created_at', '-updated_at', 'name', 'category', 'price']
        permissions = [
            ('can_unpublish_product', 'Can unpublish product'),
        ]

    def __str__(self):
        return self.name
