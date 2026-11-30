from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import CreateAPIView, RetrieveUpdateDestroyAPIView, ListAPIView, RetrieveAPIView
from .serializers import TicketSerializer
from .permissions import isAdmin
from .models import Tickets
# Create your views here.

class CreateTicket(CreateAPIView):
    serializer_class = TicketSerializer
    permission_classes = [isAdmin]

    def perform_create(self, serializer):
        serializer.save(creator = self.request.user)

class RetrieveUpdateDestroyTicket(RetrieveUpdateDestroyAPIView):
    serializer_class = TicketSerializer
    permission_classes = [isAdmin]

    def get_queryset(self):
        return Tickets.objects.filter(pk = self.kwargs['pk'])

class ListTicketsFromSprint(ListAPIView):
    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Tickets.objects.filter(sprint = self.kwargs['sprint'])


class ListTicketsFromUser(ListAPIView):
    serializer_class = TicketSerializer
    permission_classes = [isAdmin]

    def get_queryset(self):
        return Tickets.objects.filter(creator = self.kwargs['user'])

class ListTicketsFromBacklog(ListAPIView):
    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Tickets.objects.filter(sprint__isnull = True)

class ListTicketsAssignedToMe(ListAPIView):
    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        print(self.request.user.id)
        return Tickets.objects.filter(assignee = self.request.user.id)

class RetriveTicketInfo(RetrieveAPIView):
    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Tickets.objects.filter(pk = self.kwargs['pk'])