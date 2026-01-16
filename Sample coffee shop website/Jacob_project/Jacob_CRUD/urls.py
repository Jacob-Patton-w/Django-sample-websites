from django.urls import path
from . import views
from django.contrib.auth.views import LoginView
urlpatterns = [
    path("", views.BasePage, name = "Crud_Base"),
    path("DevInfo", views.DevInfo, name = "DevInfo"),
    path("FindExpensive", views.FindExpensive, name = "FindExpensive"),
    path("GetAllCoffee", views.ModelSearch, name = "GetAllCoffee"),
    path("GetAllInfo", views.GetAllInfo, name = "GetAllInfo"),
    path("ModelCreation", views.ModelCreation, name = "ModelCreation"),
    path("ModelUpdating", views.ModelSearch, name = "ModelUpdating"),
    path("ModelDeletion", views.ModelSearch, name = "ModelDeletion"),
    path('editD/<int:s_code>', views.editD, name = "editD"),
    path('editC/<int:s_category_code>', views.editC, name = "editC"),
    path('deleteD/<int:s_code>', views.deleteD, name = "deleteD"),
    path('deleteC/<int:s_category_code>', views.deleteC, name = "deleteC"),
    path("login/", views.login_view, name="login"),
    path('custom-login/', LoginView.as_view(template_name='Jacob_login.html'), name='custom_login'),
    path("logout/", views.logout_view, name="logout"),
    path("LoginInfo/", views.Logout, name = "LoginInfo")
]

