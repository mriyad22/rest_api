from django.urls import path 
from .views import *


urlpatterns = [
    path('register/', RegistrationView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login_view'),
    path('logout/', LogoutView.as_view(), name='logout_view'),
    path('password/change/', PasswordChangeView.as_view(), name='password_change'),
]
