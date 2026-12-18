from django.urls import path 

from .views import *


urlpatterns = [
    path('create/', create_student),
    path('detail/', list_student),
    path('detail/<int:id>/', student_details),
    path('update/<int:id>/', update_student),
    path('delete/<int:id>/', delete_student),
]
