from rest_framework.permissions import BasePermission

class isAdmin(BasePermission):
    '''
    A permission to check if a user is authenticated and has the admin role
    '''
    def has_permission(self, request, view):
        '''
        Args:
          request (HttpRequest): request sent by the user
          view (View): view handling the request
        Checks if the user is authenticated and has role admin
        Output
          (boolean): True if the user is both authenticated and has the role of admin,
                     False if the user fails any of the 2 conditions
        '''
        return request.user.is_authenticated and request.user.role == 'admin'