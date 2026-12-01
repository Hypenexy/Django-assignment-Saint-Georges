from django.urls import path
from . import views

urlpatterns = [
    path('create_ticket/', views.CreateTicket.as_view(), name = 'create_ticket'),
    path('modify_ticket/<int:pk>/', views.RetrieveUpdateDestroyTicket.as_view(), name = 'modify_ticket'),
    path('from_sprint/<int:sprint>/', views.ListTicketsFromSprint.as_view(), name = 'list_tickets_from_sprint'),
    path('from_user/<int:user>/', views.ListTicketsFromUser.as_view(), name = 'list_tickets_from_user'),
    path('backlog/', views.ListTicketsFromBacklog.as_view(), name = 'backlog_tickets'),
    path('assigned_to_me/', views.ListTicketsAssignedToMe.as_view(), name = 'assigned_to_me'),
    path('ticket_info/<int:pk>/', views.RetriveTicketInfo.as_view(), name ='ticket_info'),
    path('assigned_to/<int:assignee>/',views.ListTicketsAssignedToUser.as_view(),name = 'assigned_to_user'),
]