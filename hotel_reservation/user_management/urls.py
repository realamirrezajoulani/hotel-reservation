from django.contrib.auth.views import LoginView
from django.urls import path

from .views import Show


app_name = "user_management"

urlpatterns = [
    path('login/', LoginView.as_view(), name="login"),
    path('show/', Show.as_view(), name="show")
]
