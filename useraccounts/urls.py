from django.urls import path
from django.urls import include
from . import useregviews

urlpatterns = [
    path('register/',useregviews.register,name='register')
]
