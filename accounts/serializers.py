from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()



class RegisterSerializer(serializers.ModelSerializer):
    username = serializers.CharField(required = True)
    email = serializers.EmailField(required = True)
    password = serializers.CharField(required = True, write_only = True)
    confirm_password = serializers.CharField(required = True, write_only = True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'confirm_password']
        extra_kwargs = {
            'password':{'write_only':True},
            'confirm_password':{'write_only':True}
        }

    def validate_email(self, value):
        if User.objects.filter(email = value).exists():
            raise serializers.ValidationError("Email ALready Exists")
        
        if not value.endswith("@gmail.com"):
            raise serializers.ValidationError("Email Must Be ends with @gmail.com")
        
        return value
    
    def validate(self, attrs):
        password = attrs.get('password')
        confirm_password = attrs.get('confirm_password')

        if password != confirm_password:
            raise serializers.ValidationError("Password Is Not Same")
        
        if len(password) < 8:
            raise serializers.ValidationError("Password Must Be Greater THan 8 Digits")
        
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('confirm_password')

        user = User.objects.create_user(**validated_data)

        return user
    


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

