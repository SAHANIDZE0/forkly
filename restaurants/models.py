from django.conf import settings
from django.db import models
from django.urls import reverse


class Cuisine(models.Model):
    name = models.CharField('Название', max_length=50, unique=True)

    class Meta:
        verbose_name = 'Кухня'
        verbose_name_plural = 'Кухни'
        ordering = ['name']

    def __str__(self):
        return self.name


class Restaurant(models.Model):
    PRICE_CHOICES = [(1, '$'), (2, '$$'), (3, '$$$'), (4, '$$$$')]

    name = models.CharField('Название', max_length=100)
    description = models.TextField('Описание')
    address = models.CharField('Адрес', max_length=200)
    cuisine = models.ForeignKey(Cuisine, on_delete=models.PROTECT,
                                related_name='restaurants', verbose_name='Кухня')
    price_level = models.PositiveSmallIntegerField('Уровень цен', choices=PRICE_CHOICES, default=2)
    image = models.ImageField('Фото', upload_to='restaurants/', blank=True, null=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                               related_name='restaurants', verbose_name='Автор')
    created_at = models.DateTimeField('Добавлен', auto_now_add=True)

    class Meta:
        verbose_name = 'Ресторан'
        verbose_name_plural = 'Рестораны'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('restaurants:detail', kwargs={'pk': self.pk})


class Review(models.Model):
    RATING_CHOICES = [(i, '★' * i) for i in range(1, 6)]

    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='reviews')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveSmallIntegerField('Оценка', choices=RATING_CHOICES)
    text = models.TextField('Текст отзыва')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-created_at']
        constraints = [
            models.UniqueConstraint(fields=['restaurant', 'author'], name='one_review_per_user')
        ]

    def __str__(self):
        return f'{self.author} → {self.restaurant} ({self.rating})'

    def stars(self):
        return '★' * self.rating + '☆' * (5 - self.rating)