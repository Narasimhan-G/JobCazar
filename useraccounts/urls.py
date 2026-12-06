from django.urls import path
from django.urls import include
from . import useregviews

urlpatterns = [
    path('register/',useregviews.register,name='register'),
    path('login',useregviews.login,name='login'),
    path('logout',useregviews.logout, name='logout')
]
