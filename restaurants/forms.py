from django import forms
from django.core.exceptions import ValidationError
from .models import Restaurant, Review


class RestaurantForm(forms.ModelForm):
    class Meta:
        model = Restaurant
        fields = ('name', 'cuisine', 'price_level', 'address', 'description', 'image')

    def clean_name(self):
        name = self.cleaned_data['name'].strip()
        if len(name) < 2:
            raise ValidationError('Название должно содержать минимум 2 символа.')
        return name

    def clean_description(self):
        text = self.cleaned_data['description'].strip()
        if len(text) < 20:
            raise ValidationError('Описание должно содержать минимум 20 символов.')
        return text


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ('rating', 'text')

    def clean_text(self):
        text = self.cleaned_data['text'].strip()
        if len(text) < 10:
            raise ValidationError('Отзыв слишком короткий (минимум 10 символов).')
        return text