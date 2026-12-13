from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Avg, Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import RestaurantForm, ReviewForm
from .models import Cuisine, Restaurant, Review


def with_rating(queryset):
    """Добавляет каждому ресторану средний рейтинг и число отзывов."""
    return queryset.annotate(avg_rating=Avg('reviews__rating'), review_count=Count('reviews'))


class AuthorRequiredMixin(UserPassesTestMixin):
    """Пускает только автора объекта (иначе ошибка 403)."""
    def test_func(self):
        return self.get_object().author == self.request.user


def home(request):
    top = (with_rating(Restaurant.objects.select_related('cuisine'))
           .filter(review_count__gt=0).order_by('-avg_rating')[:3])
    context = {
        'top': top,
        'restaurants_total': Restaurant.objects.count(),
        'reviews_total': Review.objects.count(),
    }
    return render(request, 'restaurants/home.html', context)


# ---------- РЕСТОРАНЫ ----------

class RestaurantListView(ListView):
    model = Restaurant
    context_object_name = 'restaurants'
    paginate_by = 6                      # ПАГИНАЦИЯ: 6 карточек на страницу

    def get_queryset(self):
        qs = with_rating(Restaurant.objects.select_related('cuisine'))
        q = self.request.GET.get('q', '').strip()
        cuisine = self.request.GET.get('cuisine', '')
        sort = self.request.GET.get('sort', 'new')

        if q:                             # ПОИСК
            qs = qs.filter(Q(name__icontains=q) | Q(description__icontains=q) | Q(address__icontains=q))
        if cuisine.isdigit():             # ФИЛЬТР по кухне
            qs = qs.filter(cuisine_id=cuisine)

        ordering = {'new': '-created_at', 'rating': '-avg_rating', 'name': 'name'}
        return qs.order_by(ordering.get(sort, '-created_at'))

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        params = self.request.GET.copy()
        params.pop('page', None)          # чтобы при листании страниц не терялись поиск и фильтры
        ctx['query'] = params.urlencode()
        ctx['cuisines'] = Cuisine.objects.all()
        ctx['q'] = self.request.GET.get('q', '')
        ctx['selected_cuisine'] = self.request.GET.get('cuisine', '')
        ctx['sort'] = self.request.GET.get('sort', 'new')
        return ctx


class RestaurantDetailView(DetailView):
    model = Restaurant

    def get_queryset(self):
        return with_rating(Restaurant.objects.select_related('cuisine', 'author'))

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['reviews'] = self.object.reviews.select_related('author')
        user = self.request.user
        ctx['user_review'] = (self.object.reviews.filter(author=user).first()
                              if user.is_authenticated else None)
        return ctx


class RestaurantCreateView(LoginRequiredMixin, CreateView):
    model = Restaurant
    form_class = RestaurantForm

    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, 'Ресторан добавлен!')
        return super().form_valid(form)


class RestaurantUpdateView(LoginRequiredMixin, AuthorRequiredMixin, UpdateView):
    model = Restaurant
    form_class = RestaurantForm

    def form_valid(self, form):
        messages.success(self.request, 'Изменения сохранены.')
        return super().form_valid(form)


class RestaurantDeleteView(LoginRequiredMixin, AuthorRequiredMixin, DeleteView):
    model = Restaurant
    success_url = reverse_lazy('restaurants:list')

    def form_valid(self, form):
        messages.success(self.request, 'Ресторан удалён.')
        return super().form_valid(form)


# ---------- ОТЗЫВЫ ----------

class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    form_class = ReviewForm

    def dispatch(self, request, *args, **kwargs):
        self.restaurant = get_object_or_404(Restaurant, pk=kwargs['restaurant_pk'])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        if Review.objects.filter(restaurant=self.restaurant, author=self.request.user).exists():
            messages.error(self.request, 'Вы уже оставляли отзыв на этот ресторан.')
            return redirect(self.restaurant)
        form.instance.restaurant = self.restaurant
        form.instance.author = self.request.user
        messages.success(self.request, 'Спасибо за отзыв!')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['restaurant'] = self.restaurant
        return ctx

    def get_success_url(self):
        return self.restaurant.get_absolute_url()


class ReviewUpdateView(LoginRequiredMixin, AuthorRequiredMixin, UpdateView):
    model = Review
    form_class = ReviewForm

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['restaurant'] = self.object.restaurant
        return ctx

    def get_success_url(self):
        messages.success(self.request, 'Отзыв обновлён.')
        return self.object.restaurant.get_absolute_url()


class ReviewDeleteView(LoginRequiredMixin, AuthorRequiredMixin, DeleteView):
    model = Review

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['restaurant'] = self.object.restaurant
        return ctx

    def get_success_url(self):
        messages.success(self.request, 'Отзыв удалён.')
        return self.object.restaurant.get_absolute_url()