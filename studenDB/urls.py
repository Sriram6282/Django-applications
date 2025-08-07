from django.urls import path
from studenDB.views import home,about,register,logout

urlpatterns = [
    path('home/',home,name='home'),
    path('about/',about,name='about'),
    path('register/',register,name='register'),
    path('logout',logout,name='logout')
]