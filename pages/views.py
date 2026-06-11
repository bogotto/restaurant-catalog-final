from django.shortcuts import render

from .models import Promotion, RestaurantPhoto


def promotions(request):
    """Страница акций ресторана."""
    promos = Promotion.objects.filter(is_active=True)
    return render(request, "pages/promotions.html", {"promotions": promos})


def about(request):
    """Страница «О ресторане» с галереей фотографий."""
    photos = RestaurantPhoto.objects.all()
    return render(request, "pages/about.html", {"photos": photos})
