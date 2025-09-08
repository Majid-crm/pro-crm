from django.contrib import admin
from django.contrib.contenttypes.admin import GenericTabularInline
from .models import Company, Project, Employee, Attachment, Reminder, Meeting, Task

class AttachmentInline(GenericTabularInline):
    model = Attachment
    extra = 1  # Number of extra forms to display

class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'ceo', 'responsible_person', 'activity_type', 'status')
    list_filter = ('activity_type', 'status')
    search_fields = ('name', 'ceo', 'responsible_person')
    inlines = [AttachmentInline]

class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'start_date', 'end_date', 'status')
    list_filter = ('status', 'company')
    search_fields = ('title', 'description')
    inlines = [AttachmentInline]

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'position', 'email', 'collaboration_status')
    list_filter = ('collaboration_status', 'position')
    search_fields = ('full_name', 'national_id', 'email')
    inlines = [AttachmentInline]

class ReminderAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'reminder_date', 'repeat', 'content_object')
    list_filter = ('user', 'reminder_date', 'repeat')
    search_fields = ('title', 'description')

class MeetingAdmin(admin.ModelAdmin):
    list_display = ('subject', 'date_time', 'content_object')
    list_filter = ('date_time',)
    search_fields = ('subject', 'minutes')

class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'assigned_to', 'status', 'due_date', 'content_object')
    list_filter = ('status', 'due_date', 'assigned_to')
    search_fields = ('title', 'description')

admin.site.register(Company, CompanyAdmin)
admin.site.register(Project, ProjectAdmin)
admin.site.register(Employee, EmployeeAdmin)
admin.site.register(Reminder, ReminderAdmin)
admin.site.register(Meeting, MeetingAdmin)
admin.site.register(Task, TaskAdmin)
