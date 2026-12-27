from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import authenticate, get_user_model
from rest_framework import serializers
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.settings import api_settings



#--> Using 'get_user_model()' allows you to retrieve the User model that Django is currently using.
User = get_user_model()

#---> User Registration Serializer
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
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("This email is already registered.")
        
        return value
    
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        
        return user
    
    



#---> User Login Serializer
class LoginSerializer(serializers.Serializer):
    identifier = serializers.CharField(required=True)
    password = serializers.CharField(write_only=True, required=True)
    
    def validate(self, attrs):
        identifier = attrs.get('identifier')
        password = attrs.get('password')
        
        #--> chack whether identifier is an email
        if '@' in identifier:
            user_obj = User.objects.filter(email__iexact=identifier).first()
            
            if user_obj is None:
                raise serializers.ValidationError("Invalid email or password.")
            
            username = user_obj.get_username()
            
        else:
            username = identifier
            
        
        #--> Authenticate user (Here, verify whether the user's password is valid.)
        user = authenticate(
            request=self.context.get('request'),
            username=username,
            password=password
        )
        
        if user is None:
            raise serializers.ValidationError("Invalid email or password.")
        
        
        if not user.is_active:
            raise serializers.ValidationError("This account is inctive.")
        
        attrs['user'] = user
        
        return attrs
        
        
        



#---> User Logout Serializer
class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField(required=True)
    
    def validate(self, attrs):
        try:
            #--> Step 1: Create Refresh Token object
            self.token = RefreshToken(attrs['refresh'])
            
            #--> Step 2: Get authenticated request user
            request = self.context.get('request')
            
            #--> Step 3: Get token owner ID
            token_user_id = self.token.get(api_settings.USER_ID_CLAIM)
            
            #--> Step 4: Check token ownership
            if str(token_user_id) != str(request.user.pk):
                raise serializers.ValidationError({
                    "refresh" : "You cannot blacklist another user token."
                })
        
        except TokenError:
            raise serializers.ValidationError({
                'refresh' : 'Invalid or expired refresh token.'
            })
            
        return attrs
    
    def save(self, **kwargs):
        self.token.blacklist()
        
        

        


#---> User password change Serializer
class PasswordChangeSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True, write_only=True)
    new_password = serializers.CharField(required=True, write_only=True, validators=[validate_password])
    confirm_password = serializers.CharField(required=True, write_only=True)
    
    def validate(self, attrs):
        user = self.context['request'].user
        
        old_password = attrs.get('old_password')
        new_password = attrs.get('new_password')
        confirm_password = attrs.get('confirm_password')
        
        #--> Check old password
        if not user.check_password(old_password):
            raise serializers.ValidationError({
                'confirm_password' : 'Your current password is incorrect.'
            })
            
        
        #--> Check new password confirmation
        if new_password != confirm_password:
            raise serializers.ValidationError({
                'confirm_password' : 'New passwords do not match.'
            })
            
        #--> Prevent using the same password
        if user.check_password(new_password):
            raise serializers.ValidationError({
                'new_password' : 'New password must be defferent from the old password.'
            })
            
        return attrs
    
    
    def save(self, **kwargs):
        user = self.context['request'].user
        user.set_password(self.validated_data['new_password'])
        user.save(update_fields=['password'])
        
        return user