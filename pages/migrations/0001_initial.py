from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Promotion",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=200, verbose_name="Название акции")),
                ("day", models.CharField(blank=True, help_text="Например: «Понедельник» или «Выходные»", max_length=60, verbose_name="День / период")),
                ("badge", models.CharField(blank=True, help_text="Короткая пометка: «-30%», «1+1=3», «-50%»", max_length=30, verbose_name="Бейдж скидки")),
                ("description", models.TextField(verbose_name="Описание")),
                ("is_active", models.BooleanField(default=True, verbose_name="Активна")),
                ("order", models.PositiveIntegerField(default=0, verbose_name="Порядок")),
            ],
            options={
                "verbose_name": "Акция",
                "verbose_name_plural": "Акции",
                "ordering": ["order", "id"],
            },
        ),
        migrations.CreateModel(
            name="RestaurantPhoto",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("image", models.ImageField(upload_to="restaurant/", verbose_name="Фотография")),
                ("caption", models.CharField(blank=True, max_length=200, verbose_name="Подпись")),
                ("order", models.PositiveIntegerField(default=0, verbose_name="Порядок")),
            ],
            options={
                "verbose_name": "Фото ресторана",
                "verbose_name_plural": "Фотографии ресторана",
                "ordering": ["order", "id"],
            },
        ),
    ]
