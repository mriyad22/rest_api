from django.urls import path 

from .views import *


urlpatterns = [
    path('create/', create_student),
    path('all/', list_student),
]
