
from django.contrib import admin
from django.urls import path
from myapp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('homepage/',homepage,name='homepage'),
    path('signuppage/',signuppage,name='signuppage'),
    path('',loginpage,name='loginpage'),
    path('logoutpage/',logoutpage,name='logoutpage'),
]
