import django.urls

from . import views

app_name = "rainbow_app"

urlpatterns = [
    django.urls.path("", views.rainbow_code, name="index"),
]
