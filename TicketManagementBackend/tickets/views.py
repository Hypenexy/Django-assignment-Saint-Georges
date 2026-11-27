from django.shortcuts import render
from rest_framework.generics import CreateAPIView
from .serializers import TicketSerializer
# Create your views here.

class CreateTicket(CreateAPIView):
    serializer_class = TicketSerializer
    permission_classes = []