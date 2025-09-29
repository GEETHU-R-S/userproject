from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('register',views.register,name='register'),
    path('loginpage',views.loginpage,name='loginpage'),
    path('about',views.about,name='about'),
    path('createuser',views.createuser,name='createuser'),
    path('login',views.loginfn,name='loginfn'),
    path('logout',views.logoutfn,name='logoutfn'),
    path('adminpage',views.adminpage,name='adminpage'),
    path('logoutadmin',views.logoutadmin,name='logoutadmin')

]