from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import StudentModel
from .serializers import StudentSerializer


#---> To create data into database use POST method such as api_view([“POST”])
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
        
        

#---> To retrieve data from database use GET method such as api_view([“GET”])
@api_view(['GET'])
def list_student(request):
    student_data = StudentModel.objects.all()
    serializer_data = StudentSerializer(student_data, many=True)
    
    return Response({
        "success" : True,
        "message" : "Get all data", 
        "data" : serializer_data.data
    }, status=status.HTTP_200_OK)
    
    


#---> retrive a specific data from data base used GET method such as api_View(["GET"])
@api_view(["GET"])
def student_details(request, id):
    try:
        details = StudentModel.objects.get(id = id)
    except StudentModel.DoesNotExist:
        return Response({
            "success" : False,
            "message" : "Student doen't exist",
        }, status=status.HTTP_404_NOT_FOUND)
        
    serializer_data = StudentSerializer(details)
    
    return Response({
        "success" : True,
        "message" : "student get successfully",
        "data" : serializer_data.data
    }, status=status.HTTP_200_OK    )
    
    
    
    

#---> Update a specific data from data base used PUT method such as api_View(["PUT"])
@api_view(["PUT"])
def update_student(request, id):
    try:
        student_data = StudentModel.objects.get(id = id)
    except StudentModel.DoesNotExist:
        return Response({
            "success" : False,
            "message" : "Student doen't exist"
        }, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == "PUT":
        serializer_data = StudentSerializer(student_data, data=request.data)
        if serializer_data.is_valid():
            serializer_data.save()
            
            return Response({
                "success" : True,
                "message" : "student updata",
                "data" : serializer_data.data
            }, status=status.HTTP_200_OK)
            
        return Response({
            "success" : False,
            "message" : serializer_data.errors
        })
            
    
    
    
#---> Delete a specific data from data base used DELETE method such as api_View(["DELETE"])
@api_view(["DELETE"])
def delete_student(request, id):
    try:
        student_data = StudentModel.objects.get(id = id)
    except StudentModel.DoesNotExist:
        return Response({
            "success" : False,
            "message" : "Student doen't exist"
        })
        
    student_data.delete()
    
    return Response({
        "success" : True,
        "message" : "deleted" 
    }, status=status.HTTP_200_OK)