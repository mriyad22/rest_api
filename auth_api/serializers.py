from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

#--> Using 'get_user_model()' allows you to retrieve the User model that Django is currently using.
User = get_user_model()


class RegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password'
        ]
        
    def validate_email(self, value):
        if User.objects.filter(email_iexact=value).exists():
            raise serializers.ValidationError("This email is already registered.")
        
        return value
    
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        
        return user