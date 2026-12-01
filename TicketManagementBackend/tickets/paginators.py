from rest_framework.pagination import PageNumberPagination

class BacklogPagination(PageNumberPagination):
    '''
    Pagination class that inherits the PageNumberPagination class
    sets the attributes page_size, page_size_query_param and max_page_size
    '''
    page_size =  5
    page_size_query_param = 'page_size'
    max_page_size = 10

