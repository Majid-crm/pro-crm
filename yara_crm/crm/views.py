from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Company, Project, Employee, Reminder, Meeting, Task
from .forms import ReminderForm
from .filters import CompanyFilter, ProjectFilter, EmployeeFilter
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

class CompanyListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Company
    template_name = 'crm/company_list.html'
    context_object_name = 'companies'
    permission_required = 'crm.view_company'

class CompanyDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Company
    template_name = 'crm/company_detail.html'
    context_object_name = 'company'
    permission_required = 'crm.view_company'

class CompanyCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Company
    template_name = 'crm/company_form.html'
    fields = '__all__'
    success_url = reverse_lazy('crm:company-list')
    permission_required = 'crm.add_company'

class CompanyUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Company
    template_name = 'crm/company_form.html'
    fields = '__all__'
    success_url = reverse_lazy('crm:company-list')
    permission_required = 'crm.change_company'

class CompanyDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Company
    template_name = 'crm/company_confirm_delete.html'
    success_url = reverse_lazy('crm:company-list')
    permission_required = 'crm.delete_company'


class ProjectListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Project
    template_name = 'crm/project_list.html'
    context_object_name = 'projects'
    permission_required = 'crm.view_project'

class ProjectDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Project
    template_name = 'crm/project_detail.html'
    context_object_name = 'project'
    permission_required = 'crm.view_project'

class ProjectCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Project
    template_name = 'crm/project_form.html'
    fields = '__all__'
    success_url = reverse_lazy('crm:project-list')
    permission_required = 'crm.add_project'

class ProjectUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Project
    template_name = 'crm/project_form.html'
    fields = '__all__'
    success_url = reverse_lazy('crm:project-list')
    permission_required = 'crm.change_project'

class ProjectDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Project
    template_name = 'crm/project_confirm_delete.html'
    success_url = reverse_lazy('crm:project-list')
    permission_required = 'crm.delete_project'


class EmployeeListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Employee
    template_name = 'crm/employee_list.html'
    context_object_name = 'employees'
    permission_required = 'crm.view_employee'

class EmployeeDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Employee
    template_name = 'crm/employee_detail.html'
    context_object_name = 'employee'
    permission_required = 'crm.view_employee'

class EmployeeCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Employee
    template_name = 'crm/employee_form.html'
    fields = '__all__'
    success_url = reverse_lazy('crm:employee-list')
    permission_required = 'crm.add_employee'

class EmployeeUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Employee
    template_name = 'crm/employee_form.html'
    fields = '__all__'
    success_url = reverse_lazy('crm:employee-list')
    permission_required = 'crm.change_employee'

class EmployeeDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Employee
    template_name = 'crm/employee_confirm_delete.html'
    success_url = reverse_lazy('crm:employee-list')
    permission_required = 'crm.delete_employee'


class ReminderListView(LoginRequiredMixin, ListView):
    model = Reminder
    template_name = 'crm/reminder_list.html'
    context_object_name = 'reminders'

    def get_queryset(self):
        return Reminder.objects.filter(user=self.request.user).order_by('reminder_date')

class ReminderDetailView(LoginRequiredMixin, DetailView):
    model = Reminder
    template_name = 'crm/reminder_detail.html'
    context_object_name = 'reminder'

    def get_queryset(self):
        return Reminder.objects.filter(user=self.request.user)


class TaskListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Task
    template_name = 'crm/task_list.html'
    context_object_name = 'tasks'
    permission_required = 'crm.view_task'

class TaskDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Task
    template_name = 'crm/task_detail.html'
    context_object_name = 'task'
    permission_required = 'crm.view_task'

class TaskCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Task
    template_name = 'crm/task_form.html'
    fields = '__all__'
    success_url = reverse_lazy('crm:task-list')
    permission_required = 'crm.add_task'

class TaskUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Task
    template_name = 'crm/task_form.html'
    fields = '__all__'
    success_url = reverse_lazy('crm:task-list')
    permission_required = 'crm.change_task'

class TaskDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Task
    template_name = 'crm/task_confirm_delete.html'
    success_url = reverse_lazy('crm:task-list')
    permission_required = 'crm.delete_task'


class MeetingListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Meeting
    template_name = 'crm/meeting_list.html'
    context_object_name = 'meetings'
    permission_required = 'crm.view_meeting'

class MeetingDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Meeting
    template_name = 'crm/meeting_detail.html'
    context_object_name = 'meeting'
    permission_required = 'crm.view_meeting'

class MeetingCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Meeting
    template_name = 'crm/meeting_form.html'
    fields = '__all__'
    success_url = reverse_lazy('crm:meeting-list')
    permission_required = 'crm.add_meeting'

class MeetingUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Meeting
    template_name = 'crm/meeting_form.html'
    fields = '__all__'
    success_url = reverse_lazy('crm:meeting-list')
    permission_required = 'crm.change_meeting'

class MeetingDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Meeting
    template_name = 'crm/meeting_confirm_delete.html'
    success_url = reverse_lazy('crm:meeting-list')
    permission_required = 'crm.delete_meeting'


def advanced_search(request):
    company_filter = CompanyFilter(request.GET, queryset=Company.objects.all())
    project_filter = ProjectFilter(request.GET, queryset=Project.objects.all())
    employee_filter = EmployeeFilter(request.GET, queryset=Employee.objects.all())

    context = {
        'company_filter': company_filter,
        'project_filter': project_filter,
        'employee_filter': employee_filter,
    }
    return render(request, 'crm/search_results.html', context)

class ReminderCreateView(LoginRequiredMixin, CreateView):
    model = Reminder
    form_class = ReminderForm
    template_name = 'crm/reminder_form.html'
    success_url = reverse_lazy('crm:reminder-list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class ReminderUpdateView(LoginRequiredMixin, UpdateView):
    model = Reminder
    form_class = ReminderForm
    template_name = 'crm/reminder_form.html'
    success_url = reverse_lazy('crm:reminder-list')

    def get_queryset(self):
        return Reminder.objects.filter(user=self.request.user)

class ReminderDeleteView(LoginRequiredMixin, DeleteView):
    model = Reminder
    template_name = 'crm/reminder_confirm_delete.html'
    success_url = reverse_lazy('crm:reminder-list')

    def get_queryset(self):
        return Reminder.objects.filter(user=self.request.user)
