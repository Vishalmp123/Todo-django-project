from django.urls import path
from account.views import *


urlpatterns = [
    path('userregistration',UserRegView.as_view(),name='userreg'),
    path('userlogin',LoginView.as_view(),name='log'),
    path('logout',Logout.as_view(),name='logout')

]