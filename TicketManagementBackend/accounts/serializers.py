from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from .models import User


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)


class LoginResponseSerializer(serializers.Serializer):
    Token = serializers.CharField()


class LoginErrorSerializer(serializers.Serializer):
    Message = serializers.CharField()


class UserSerializer(ModelSerializer):
    '''
    A serializer class for the User model inherits the ModelSerializer class
    '''
    class Meta:
        '''
        Metaclass to set the following settings:
        model for the serializer is the User model
        fields are username, password, email and role
        read_only_fields contain only the role.
        '''
        model = User
        fields = ['username', 'password', 'email', 'role']
        read_only_fields = ['role']

    def create(self, validated_data):
        '''
        Args:
          validated_data (dict): data from the serializer
        creates a user with the validated data and hashes the password.
        return
          (User): new user created from the validated data.
        '''
        return User.objects.create_user(**validated_data)
    