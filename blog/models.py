from django.db import models


class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name='Заголовок', help_text='Укажите заголовок')
    content = models.TextField(verbose_name='Содержимое', help_text='Наполните содержимым', blank=True)
    preview = models.ImageField(upload_to='posts/%Y/%m/', blank=True, null=True, verbose_name='Превью',
                              help_text='Загрузите изображение')
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(verbose_name='Признак публикации', help_text='Отметьте, если нужно опубликовать',
                                       default=False)
    views_count = models.PositiveIntegerField(verbose_name='Количество просмотров', editable=False, default=0)

    class Meta:
        verbose_name = 'Публикация'
        verbose_name_plural = 'Публикации'
        ordering = ['-created_at', '-id']

    def __str__(self):
        return self.title
