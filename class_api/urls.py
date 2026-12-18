from django.urls import path

from .views import *

urlpatterns = [
    path('person/', PersonApiView.as_view(), name='person_api'),
    
]