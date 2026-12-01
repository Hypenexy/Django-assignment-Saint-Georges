'''
File that contains all accounts views
'''
from django.shortcuts import render
from rest_framework.generics import CreateAPIView
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.throttling import ScopedRateThrottle
from .serializers import UserSerializer
from drf_spectacular.utils import extend_schema, OpenApiResponse, inline_serializer
from rest_framework import serializers
# Create your views here.


class RegisterView(CreateAPIView):
    """
    A view used to create a new object in the User model.
    """
    permission_classes = [AllowAny]
    serializer_class = UserSerializer
    throttle_scope = 'register'
    throttle_classes = [ScopedRateThrottle]

class LoginView(APIView):
    """
    A view that implements the functionality for post requests sent to the login url
    """
    
    permission_classes = [AllowAny]
    throttle_scope = 'login'
    throttle_classes = [ScopedRateThrottle]
    @extend_schema(
          summary = 'Log in',
          description= 'Enter a valid pair of credentials to recieve an AuthToken',
          tags = ['Auth'],
          request = inline_serializer(
              "LoginRequest",
              
              {
                  "username" : serializers.CharField(),
                  "password" : serializers.CharField(),
              }),
          responses = {
              200: inline_serializer("LoginResponse", {"token": serializers.CharField()}),
              400: OpenApiResponse(description='Invalid Credentials'),
              429: OpenApiResponse(description= "Too many attempts")
              }
    )
    def post(self, request):
        """
        Args:
          request (HttpRequest): request data sent from a post request to the login url
        Extracts the username and password from the request data, tries to authenticate the user
        if the user exists the function gets an existing token or creates one and returns its key
        otherwise it returns a message to the user.
        Output:
          (Response): if a user exists the response is {"Token": token.key},
          otherwise its {"Message": "Invalid credentials"} with status HTTP 401
        """
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username= username, password=password)

        if user is not None:
            token, _ = Token.objects.get_or_create(user=user)

            return Response({"Token": token.key})
        return Response({"Message": "Invalid credentials"}, status= status.HTTP_401_UNAUTHORIZED)
    
class LogoutView(APIView):
    """
    Class that implements the functionality for post requests sent to the logout url
    """
    @extend_schema(
            summary = "Log out",
            description= "Delete a users AuthToken",
            tags = ['Auth'],
            request = None,
            responses={
                204: OpenApiResponse(description = 'Logged out'),
                401: OpenApiResponse(description = 'Missing or invalid token')
            }
    )
    def post(self, request):
        """
        Args:
          request (HttpRequest): request data sent from a post request to the login url
        Extracts the auth attribute from the sent request and deletes it.
        Output:
          (Response): Response obj containing a message "Logout successful" with status 204
        """
        request.auth.delete()
        return Response({"Message": "Logout successful"}, status = status.HTTP_204_NO_CONTENT)