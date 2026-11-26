from django.urls import path
from . import views

urlpatterns = [
    path("predict/", views.predict_quantity, name="predict_quantity"),
    path("history/save/", views.save_history, name="save_history"),
    path("history/", views.get_history, name="get_history"),
]