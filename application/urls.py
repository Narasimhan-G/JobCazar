from django.urls import path
from django.urls import include
from . import applicationviews
from useraccounts import useregviews

urlpatterns = [
    path('home',applicationviews.home,name='home'),
    path('register/',useregviews.register, name = 'register'),
    path('applications_list/',applicationviews.applications_list,name='applications_list'),
    path('applications_list/<int:pk>/edit',applicationviews.edit_application, name = 'edit_application'),
    path('applications_list/<int:pk>/delete',applicationviews.remove_application, name = 'remove_application'),
]
