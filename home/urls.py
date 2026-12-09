from django.contrib import admin
from django.urls import path
from home.views import *
from vege.views import *

urlpatterns = [
    path('', index, name='home'),
    path('about/', about, name='about'),
    path('success/', success, name='success'),
    path('receipes/', receipes, name='receipes'),
    path('delete_receipe/<id>/', delete_receipe, name="delete_receipe"),
    path('update_receipe/<id>/', update_receipe, name="update_receipe"),
    path('login', loginUser, name='login'),
    path('logout', logoutUser, name='logout'),
    path('register', registerUser, name='register'),
]




