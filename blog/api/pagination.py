from rest_framework.pagination import PageNumberPagination,LimitOffsetPagination

class MyCustomPagination(PageNumberPagination):
    page_size = '2'
    page_size_query_param = 'size'
    page_query_param = "s"
    max_page_size = '50'



class MyCustomLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 2
    max_limit = 30
    offset_query_param = 'offset'
    limit_query_param = 'size'








