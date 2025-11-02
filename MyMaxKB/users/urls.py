from django.urls import path

from . import views

app_name = "user"
# @formatter:off
urlpatterns = [
    path('user/login', views.LoginView.as_view(), name='login')]