from django.urls import path
from django.urls import include
from . import applicationviews
from useraccounts import useregviews

urlpatterns = [
    path('',applicationviews.home,name='home'),
    path('application_list/',applicationviews.applicationList, name = 'application_list'),
    path('register/',useregviews.register, name = 'register'),
    path('add_application/',applicationviews.add_application,name='add_application')
]
