from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import StudentModel
from .serializers import StudentSerializer


#--> Create a new student
@api_view(['POST'])
def create_student(request):
    if request.method == 'POST':
        serializer_data = StudentSerializer(data=request.data)
        if serializer_data.is_valid():
            serializer_data.save()
            
            return Response({
                "success" : True,
                "message" : "Student created",
                "data" : serializer_data.data
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            "success" : False,
            "message" : serializer_data.errors
        })
        
        

#--> List all student
@api_view(['GET'])
def list_student(request):
    student_data = StudentModel.objects.all()
    serializer_data = StudentSerializer(student_data, many=True)
    
    return Response({
        "success" : True,
        "message" : "Get all data", 
        "data" : serializer_data.data
    }, status=status.HTTP_200_OK)
    
    


