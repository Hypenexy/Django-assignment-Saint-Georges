from django.shortcuts import render
from rest_framework.generics import CreateAPIView
from .serializers import UserSerializer
from .models import User
# Create your views here.


class RegisterView(CreateAPIView):
    permission_classes = []
    serializer_class = UserSerializer