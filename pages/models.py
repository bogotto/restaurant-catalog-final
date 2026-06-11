from django.db import models


class Promotion(models.Model):
    """Акция ресторана (например, скидка по дням недели)."""

    title = models.CharField("Название акции", max_length=200)
    day = models.CharField(
        "День / период", max_length=60, blank=True,
        help_text="Например: «Понедельник» или «Выходные»",
    )
    badge = models.CharField(
        "Бейдж скидки", max_length=30, blank=True,
        help_text="Короткая пометка: «-30%», «1+1=3», «-50%»",
    )
    description = models.TextField("Описание")
    is_active = models.BooleanField("Активна", default=True)
    order = models.PositiveIntegerField("Порядок", default=0)

    class Meta:
        verbose_name = "Акция"
        verbose_name_plural = "Акции"
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class RestaurantPhoto(models.Model):
    """Фотография ресторана для страницы «О ресторане»."""

    image = models.ImageField("Фотография", upload_to="restaurant/")
    caption = models.CharField("Подпись", max_length=200, blank=True)
    order = models.PositiveIntegerField("Порядок", default=0)

    class Meta:
        verbose_name = "Фото ресторана"
        verbose_name_plural = "Фотографии ресторана"
        ordering = ["order", "id"]

    def __str__(self):
        return self.caption or f"Фото №{self.pk}"
