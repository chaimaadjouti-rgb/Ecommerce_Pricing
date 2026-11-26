
from django.urls import path
from . import views

urlpatterns = [
    path("forecast/", views.forecast_sales, name="forecast_sales"),
]
