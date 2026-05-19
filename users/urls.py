from django.contrib import admin
from django.urls import path, include

from users.views import profile_mock

app_name = 'users'
urlpatterns = [
    path('profile/', profile_mock, name='profile')
]
