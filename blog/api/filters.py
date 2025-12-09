import django_filters
from employeeDetails.models import EmployeeInfo

class EmployeeFilter(django_filters.FilterSet):
    designation = django_filters.CharFilter(field_name='designation', lookup_expr='iexact')
    empName = django_filters.CharFilter(field_name="empName",lookup_expr='icontains')
    class Meta:
        model = EmployeeInfo
        fields = ["designation","empName"]

