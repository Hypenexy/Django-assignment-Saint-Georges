from rest_framework.serializers import ModelSerializer
from .models import User

class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'password', 'email', 'role']
        read_only_fields = ['role']
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
    