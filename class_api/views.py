from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import PersonModel
from .serializers import PersonSerializer


class PersonApiView(APIView):
    #--> find object
    def get_object(self, pk):
        try:
            return PersonModel.objects.get(pk=pk)
        except PersonModel.DoesNotExist:
            return Response({
                "success" : False,
                "message" : "Person not found"
            }, status=status.HTTP_404_NOT_FOUND)
    
    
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
    def get(self, request, pk=None):
        if not pk:
            person_data = PersonModel.objects.all()
            serializer_data = PersonSerializer(person_data, many=True)
            
            return Response({
                "success" : True,
                "message" : "Person data retrieved successfully",
                "data" : serializer_data.data
            }, status=status.HTTP_200_OK)
            
        else:
            person_data = self.get_object(pk)
            if isinstance(person_data, Response):
                return person_data
            
            serializer_data = PersonSerializer(person_data)
            
            return Response({
                "success" : True,
                "message" : f"data {pk} retrive successfully",
                "data" : serializer_data.data
            }, status=status.HTTP_200_OK)
    
    
    
    #--> update a person
    def put(self, request, pk):
        person_data = self.get_object(pk)
        if isinstance(person_data, Response):
            return person_data
        
        serializer_data = PersonSerializer(person_data, data=request.data)
        if serializer_data.is_valid():
            serializer_data.save() 
            
            return Response({
                "success" : True,
                "message" : "person updated",
                "data" : serializer_data.data
            }, status=status.HTTP_200_OK)
    
    
    def delete(self, request, pk):
        person_data = self.get_object(pk)
        if isinstance(person_data, Response):
            return person_data
        
        person_data.delete()
        
        return Response({
            "success" : True,
            "message" : "data deleted"
        }, status=status.HTTP_200_OK)
    
    