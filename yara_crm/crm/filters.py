import django_filters
from .models import Company, Project, Employee

class CompanyFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains', label='نام شرکت')
    ceo = django_filters.CharFilter(lookup_expr='icontains', label='مدیر عامل')

    class Meta:
        model = Company
        fields = ['activity_type', 'status']

class ProjectFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains', label='عنوان پروژه')
    start_date = django_filters.DateFromToRangeFilter(label='تاریخ شروع (بازه)')

    class Meta:
        model = Project
        fields = ['company', 'status']

class EmployeeFilter(django_filters.FilterSet):
    full_name = django_filters.CharFilter(lookup_expr='icontains', label='نام و نام خانوادگی')
    position = django_filters.CharFilter(lookup_expr='icontains', label='سمت/شغل')

    class Meta:
        model = Employee
        fields = ['collaboration_status']
