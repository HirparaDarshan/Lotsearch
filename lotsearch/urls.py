from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("get-last/", views.get_last_data, name="get_last_data"),
    path("delete-row/", views.delete_row, name="delete_row"),
    path("get-dropdown/", views.get_dropdown_data),
]
