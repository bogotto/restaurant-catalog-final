from django.urls import path

from . import views

app_name = "pages"

urlpatterns = [
    path("promotions/", views.promotions, name="promotions"),
    path("about/", views.about, name="about"),
]
