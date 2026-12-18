from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import PersonModel
from .serializers import PersonSerializer


class PersonApiView(APIView):
    #--> create a new person
    def post(self, request):
        serializer_data = PersonSerializer(data=request.data)
        if serializer_data.is_valid():
            serializer_data.save()
            
            return Response({
                "success" : True,
                "message" : "Person created successfully",
                "data" : serializer_data.data
            }, status=status.HTTP_201_CREATED)
            
        return Response({
            "success" : False,
            "message" : "Person creation failed",
            "errors" : serializer_data.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    
    
    #--> retrieve all persons
    def get(self, request):
        person_data = PersonModel.objects.all()
        serializer_data = PersonSerializer(person_data, many=True)
        
        return Response({
            "success" : True,
            "message" : "Person data retrieved successfully",
            "data" : serializer_data.data
        }, status=status.HTTP_200_OK)