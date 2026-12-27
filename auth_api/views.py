from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken


from .serializers import *


#----> User Registration View
class RegistrationView(generics.CreateAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = [AllowAny]
    authentication_classes = []
    
    
    
#----> User Login View
class LoginView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []
    
    def post(self, request):
        serializer_data = LoginSerializer(
            data=request.data,
            context={'request' : request}
        )
        
        serializer_data.is_valid(raise_exception=True)
        user = serializer_data.validated_data['user']
        
        #--> JWT generation
        refresh = RefreshToken.for_user(user)
        access = refresh.access_token
        
        return Response({
            'refresh' : str(refresh),
            'access' : str(access)
        }, status=status.HTTP_200_OK)
        
        
        

#----> User Logout View
class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        serializer_data = LogoutSerializer(data=request.data, context={'request' : request})
        serializer_data.is_valid(raise_exception=True)
        serializer_data.save()
        
        return Response({
            "detail" : "Logout successfull."
        }, status=status.HTTP_200_OK)
        
        
        
        
        


#----> User password change View
class PasswordChangeView(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        serializer_data = PasswordChangeSerializer(data=request.data, context={'request' : request})
        serializer_data.is_valid(raise_exception=True)
        serializer_data.save()
        
        return Response({
            'success' : True,
            'detail' : 'Password changed successfully.'
        }, status=status.HTTP_200_OK)