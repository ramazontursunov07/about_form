from django.urls import path
from .views import main,views_users
urlpatterns = [
    path('', main, name='main'),
    path('users/',views_users,name='users_list')
]