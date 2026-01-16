from django.urls import path
from . import views

urlpatterns = [
    path("", views.form_render, name = "frender"),
    path("template/", views.new_template, name = "temp"),
    path("Jacob_Data/", views.data, name ="data")
]