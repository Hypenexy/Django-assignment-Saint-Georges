from rest_framework.test import APITestCase
from accounts.models import User
from sprints.models import Sprint
from .models import Tickets
from rest_framework import status
from rest_framework.authtoken.models import Token
from django.urls import reverse
# Create your tests here.

class TicketApiTestBase(APITestCase):
    CREATE_URL = reverse('create_ticket')
    BACKLOG_URL = reverse('backlog_tickets')
    MY_TICKETS_URL = reverse('assigned_to_me')
    def setUp(self):
        self.admin = User.objects.create_user('admin1', password = 'admin1',role = 'admin')
        self.employee1 = User.objects.create_user('employee1', password = 'employee1', role = 'employee')
        self.employee2 = User.objects.create_user('employee2', password = 'employee2', role = 'employee')
        self.sprint = Sprint.objects.create(name = 'Sprint 1', description = 'Desc 1', status = 'active', start_date = '2026-11-18',end_date = '2026-12-2', created_by_id = self.admin.pk)
        self.sprint_closed = Sprint.objects.create(name = 'Closed Sprint', description = 'Closed Sprint description', status = 'closed' , start_date = '2026-11-04', end_date = '2026-11-18', created_by_id = self.admin.pk)

    def login_as(self, user):
        token, _  =Token.objects.get_or_create(user = user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")

    def ticket_payload(self, **kwargs):
        data = {'title': 'Test',  "estimation":3}
        data.update(**kwargs)
        return data
    
    def create_ticket(self, **kwargs):
        self.login_as(self.admin)
        response = self.client.post(self.CREATE_URL, self.ticket_payload(**kwargs), format = 'json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        return Tickets.objects.get(pk=response.data['id'])
    
    def modify_url(self, id):
        return f'/tickets/modify_ticket/{id}/'

    def created_by_url(self,id):
        return f'/tickets/from_user/{id}/'

    def assigned_to_url(self, id):
        return f'/tickets/assigned_to/{id}/'

    def sprint_url(self, id):
        return f'/tickets/from_sprint/{id}/'

    def backlog_query(self, created_from = "", created_to ="", updated_from ="", updated_to="", priority = "", assignee = ""):
        self.BACKLOG_URL+f'?created_from={created_from}'
    
class CreateTicketTests(TicketApiTestBase):
   
    

    def post(self, url ,**kwargs):
        return self.client.post(url, self.ticket_payload(**kwargs), format = 'json')

    def test_admin_can_create(self):
        self.login_as(self.admin)     
        response = self.post(url=self.CREATE_URL)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Tickets.objects.count(), 1)

    def test_employee_create(self):
        self.login_as(self.employee1)
        response = self.post(url=self.CREATE_URL)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(Tickets.objects.count(), 0)

    def test_anon_create(self):
        response = self.post(url=self.CREATE_URL)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(Tickets.objects.count(), 0)

    # creator id is ignored
    
    def test_error_when_creator_id_set(self):
        self.login_as(self.admin)
        response = self.post(url = self.CREATE_URL, creator = self.employee1.pk)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Tickets.objects.count(), 0)

    def test_create_in_closed_sprint(self):
        self.login_as(self.admin)
        response = self.post(url = self.CREATE_URL, sprint = self.sprint_closed.pk)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Tickets.objects.count(),0)

    def test_create_with_different_priority(self):
        self.login_as(self.admin)
        response = self.post(url = self.CREATE_URL, priority = 'priority1')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Tickets.objects.count(),0)       

    def test_employee_cant_modify_ticket(self):
        ticket = self.create_ticket()
        self.login_as(self.employee1)
        modify_url = self.modify_url(ticket.pk)
        for method in ('GET', 'PUT', 'PATCH','DELETE'):
            with self.subTest(method=method):
                response = self.client.generic(method, modify_url)
                self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_admin_can_modify_ticket(self):
        ticket = self.create_ticket()
        self.login_as(self.admin)
        modify_url = self.modify_url(ticket.pk)
        for method in ('GET', 'PUT', 'PATCH','DELETE'):
            with self.subTest(method=method):
                
                if method == 'PUT':
                    response = self.client.put(modify_url, self.ticket_payload(title = 'Replaced', estimation = 8,priority = 'high'), format = 'json')
                    self.assertEqual(response.status_code, status.HTTP_200_OK)
                elif method == 'DELETE':
                    response = self.client.generic(method, modify_url)
                    self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
                else:
                    response = self.client.generic(method, modify_url)
                    self.assertEqual(response.status_code, status.HTTP_200_OK)                       
    
    def test_change_to_closed_sprint(self):
        ticket = self.create_ticket(sprint = self.sprint.pk)
        self.login_as(self.admin)
        modify_url = self.modify_url(ticket.pk)
        response = self.client.patch(modify_url, self.ticket_payload(sprint = self.sprint_closed.pk))
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_employees_cant_access_created_by_url(self):
        self.login_as(self.employee1)
        created_by = self.created_by_url(self.employee2.pk)
        print(created_by)
        response = self.client.get(created_by)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_employees_can_read_backlog(self):
        self.login_as(self.employee1)
        response = self.client.get(self.BACKLOG_URL)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_employees_cant_access_other_assiggned_to(self):
        self.login_as(self.employee1)
        assigned_to_url = self.assigned_to_url(self.employee2.pk)
        print(assigned_to_url)
        response = self.client.get(assigned_to_url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_employees_can_see_their_assigned_tickets(self):
        self.login_as(self.employee1)
        response = self.client.get(self.MY_TICKETS_URL)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_admins_can_access_other_assigned_to(self):
        self.login_as(self.admin)
        assigned_to_url = self.assigned_to_url(self.employee2.pk)
        print(assigned_to_url)
        response = self.client.get(assigned_to_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_admins_can_access_created_by_url(self):
        self.login_as(self.admin)
        created_by = self.created_by_url(self.employee2.pk)
        response = self.client.get(created_by)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_admins_can_read_backlog(self):
        self.login_as(self.admin)
        response = self.client.get(self.BACKLOG_URL)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_backlog_ticket_views(self):
        self.create_ticket(title = 'employee1_task_1', assignee = self.employee1.pk)
        self.create_ticket(title = 'employee2_task_1', assignee = self.employee2.pk)
        self.create_ticket(title = 'employee2_task_2', assignee = self.employee2.pk)
        self.create_ticket(title = 'admin_task_1', assignee = self.admin.pk)
        
        self.login_as(self.employee1)
        response1 = self.client.get(self.BACKLOG_URL)
        titles1 = [ticket['title'] for ticket in response1.data['results']]
        self.assertEqual(titles1, ['employee1_task_1'])

        self.login_as(self.employee2)
        response2 = self.client.get(self.BACKLOG_URL)
        titles2 = [ticket['title'] for ticket in response2.data['results']]
        self.assertEqual(titles2, ['employee2_task_1', 'employee2_task_2'])

        self.login_as(self.admin)
        response3 = self.client.get(self.BACKLOG_URL)
        titles3 = [ticket['title'] for ticket in response3.data['results']]
        self.assertEqual(titles3, ['employee1_task_1','employee2_task_1', 'employee2_task_2','admin_task_1'])

    def test_sprint_ticket_views(self):
        self.create_ticket(title = 'employee1_task_1', assignee = self.employee1.pk, sprint= self.sprint.pk)
        self.create_ticket(title = 'employee2_task_1', assignee = self.employee2.pk, sprint= self.sprint.pk)
        self.create_ticket(title = 'employee2_task_2', assignee = self.employee2.pk, sprint= self.sprint.pk)
        self.create_ticket(title = 'admin_task_1', assignee = self.admin.pk, sprint= self.sprint.pk)
        
        self.login_as(self.employee1)
        response1 = self.client.get(self.sprint_url(self.sprint.pk))
        titles1 = [ticket['title'] for ticket in response1.data['results']]
        self.assertEqual(titles1, ['employee1_task_1'])

        self.login_as(self.employee2)
        response2 = self.client.get(self.sprint_url(self.sprint.pk))
        titles2 = [ticket['title'] for ticket in response2.data['results']]
        self.assertEqual(titles2, ['employee2_task_1', 'employee2_task_2'])

        self.login_as(self.admin)
        response3 = self.client.get(self.sprint_url(self.sprint.pk))
        titles3 = [ticket['title'] for ticket in response3.data['results']]
        self.assertEqual(titles3, ['employee1_task_1','employee2_task_1', 'employee2_task_2','admin_task_1'])


    def test_query_filters_backlog(self):

