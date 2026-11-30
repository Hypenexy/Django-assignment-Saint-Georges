from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import NotFound
from rest_framework.generics import CreateAPIView, RetrieveUpdateDestroyAPIView, ListAPIView, RetrieveAPIView
from accounts.models import User
from sprints.models import Sprint
from .serializers import TicketSerializer
from .permissions import isAdmin
from .models import Tickets
from .paginators import BacklogPagination
# Create your views here.

class CreateTicket(CreateAPIView):
    '''
    A view that allows users with role Admin to create tickets.
    '''
    serializer_class = TicketSerializer
    permission_classes = [isAdmin]

    def perform_create(self, serializer):
        '''
        Args:
         serializer (TicketSerializer): The serializer which contains the data from the request.
        When a Ticket is created the serialzier saves the creator
        to be the user who sent the request
        '''
        serializer.save(creator = self.request.user)

class RetrieveUpdateDestroyTicket(RetrieveUpdateDestroyAPIView):
    '''
    A view that allows users with role admin to send GET, POST, PUT, PATCH, DELETE
    requests to an endpoint
    '''
    serializer_class = TicketSerializer
    permission_classes = [isAdmin]

    def get_queryset(self):
        '''
        Fetches the record with id equal to the one sent in the request
        Output:
          (QuerySet) containing the record with said id
        '''
        return Tickets.objects.filter(pk = self.kwargs['pk'])

class ListTicketsFromSprint(ListAPIView):
    '''
    Lists all of the Tickets from a given sprint to a user (Employee or Admin)
    '''
    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        '''
        Returns all of the tickets in a sprint if the requested user is an Admin
        Returns all of their assigned tickets in a sprint if the requested user is an Employee
        Raises an error NotFound if a sprint with the passed id does not exist.
        Outputs:
          (QuerySet): Query set containing tickets from the passed sprint
          (None): If the sprint does not exist
        '''
        if not Sprint.objects.filter(id = self.kwargs['sprint']).exists():
            raise NotFound(f"Sprint with id: {self.kwargs['sprint']} does not exist.")
        tickets_from_sprint = Tickets.objects.filter(sprint = self.kwargs['sprint'])
        if self.request.user.role == 'employee':
            return tickets_from_sprint.filter(assignee=self.request.user.id)
        return tickets_from_sprint


class ListTicketsFromUser(ListAPIView):
    '''
    Lists all the tickets where the creators is a passed user. 
    Only users with role admin can request this role
    '''
    serializer_class = TicketSerializer
    permission_classes = [isAdmin]

    def get_queryset(self):
        '''
        Retrives all the tickets where creator is equal to the passed user
        Output:
          (QuerySet): Containing all tickets created by passed user
          (None): If the user does not exist.
        '''
        if not User.objects.filter(id = self.kwargs['creator']).exists():
            raise NotFound(f"User with id: {self.kwargs['creator']} does not exist")
        return Tickets.objects.filter(assignee = self.kwargs['creator'])


class ListTicketsFromBacklog(ListAPIView):
    '''
    List view to fetch all tickets from the backlog
    '''
    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = BacklogPagination

    def get_queryset(self):
        '''
        Fetches all tickets where sprint is set to null.
        If the requesting user's role is Employee returns all tickets assigned to them
        That are in the backlog.
        If the reqeusting user's role is Admin returns all backlog tickets
        Output:
          (QuerySet): Containing all tickets from the backlog
        '''
        tickets_from_backlog = Tickets.objects.filter(sprint__isnull = True)
        if self.request.user.role == 'employee':
            return tickets_from_backlog.filter(assignee=self.request.user.id)
        return tickets_from_backlog
     

class ListTicketsAssignedToMe(ListAPIView):
    '''
    List view that fetches all of the tickets assigned to the requesting user
    '''
    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """
        Returns all of the tickets assigned to the requesting user
        Output:
          (QuerySet): Tickets assigned to the requesting user
        """
        return Tickets.objects.filter(assignee = self.request.user.id)

class ListTicketsAssignedToUser(ListAPIView):
    '''
    List view that returns all tickets assigned to a passed user.
    Only users with role admin can visit this view.
    '''
    serializer_class = TicketSerializer
    permission_classes = [isAdmin]

    def get_queryset(self):
        '''
        Retrives all the tickets where assignee is equal to the passed user
        Output:
          (QuerySet): Containing all tickets created by passed user
          (None): If the user does not exist.
        '''
        if not User.objects.filter(id = self.kwargs['assignee']).exists():
            raise NotFound(f"User with id: {self.kwargs['assignee']} does not exist")
        return Tickets.objects.filter(assignee = self.kwargs['assignee'])

class RetriveTicketInfo(RetrieveAPIView):
    '''
    Retrieve view to get info about a passed ticket
    '''
    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        '''
        Output:
          (QuerySet): Ticket with id
        '''
        ticket = Tickets.objects.filter(pk = self.kwargs['pk'])
        if self.request.user.role == 'admin':
            return ticket
        else:
            if not ticket.filter(assignee = self.request.user.id).exists():
                raise NotFound('There is no ticket with this id assigned ot you')
            else:
                return ticket