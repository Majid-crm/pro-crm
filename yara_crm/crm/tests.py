from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User, Group, Permission
from .models import Company, Project, Employee, Reminder, Task

class CompanyViewsTestCase(TestCase):
    def setUp(self):
        # Create a user
        self.user = User.objects.create_user(username='testuser', password='password')
        self.client.login(username='testuser', password='password')

        # Create a group and permissions
        self.viewer_group = Group.objects.create(name='Viewer')
        self.normal_user_group = Group.objects.create(name='Normal User')

        view_perm = Permission.objects.get(codename='view_company')
        add_perm = Permission.objects.get(codename='add_company')
        change_perm = Permission.objects.get(codename='change_company')
        delete_perm = Permission.objects.get(codename='delete_company')

        self.viewer_group.permissions.add(view_perm)
        self.normal_user_group.permissions.add(view_perm, add_perm, change_perm, delete_perm)

        # Create a company instance
        self.company = Company.objects.create(
            name='Test Company',
            ceo='Test CEO',
            address='123 Test St',
            phone='555-5555',
            responsible_person='Jane Doe',
            activity_type='BUILDING',
            email='company@example.com'
        )

    def test_company_list_view_with_permission(self):
        self.user.groups.add(self.normal_user_group)
        response = self.client.get(reverse('crm:company-list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.company.name)

    def test_company_list_view_no_permission(self):
        response = self.client.get(reverse('crm:company-list'))
        self.assertEqual(response.status_code, 403)

    def test_company_detail_view_with_permission(self):
        self.user.groups.add(self.normal_user_group)
        response = self.client.get(self.company.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.company.name)

    def test_company_detail_view_no_permission(self):
        response = self.client.get(self.company.get_absolute_url())
        self.assertEqual(response.status_code, 403)

    def test_company_create_view_with_permission(self):
        self.user.groups.add(self.normal_user_group)
        response = self.client.post(reverse('crm:company-create'), {
            'name': 'New Company',
            'ceo': 'New CEO',
            'address': '123 Main St',
            'phone': '555-1234',
            'responsible_person': 'John Doe',
            'activity_type': 'BUILDING',
            'email': 'test@example.com',
            'status': 'ACTIVE',
        })
        self.assertEqual(response.status_code, 302) # Should redirect on success
        self.assertTrue(Company.objects.filter(name='New Company').exists())

    def test_company_create_view_no_permission(self):
        response = self.client.post(reverse('crm:company-create'), {
            'name': 'New Company',
            'ceo': 'New CEO',
            'address': '123 Main St',
            'phone': '555-1234',
            'responsible_person': 'John Doe',
            'activity_type': 'BUILDING',
            'email': 'test2@example.com',
            'status': 'ACTIVE',
        })
        self.assertEqual(response.status_code, 403)

    def test_company_update_view_with_permission(self):
        self.user.groups.add(self.normal_user_group)
        update_url = reverse('crm:company-update', kwargs={'pk': self.company.pk})
        response = self.client.post(update_url, {
            'name': 'Updated Company',
            'ceo': self.company.ceo,
            'address': self.company.address,
            'phone': self.company.phone,
            'responsible_person': self.company.responsible_person,
            'activity_type': self.company.activity_type,
            'email': self.company.email,
            'status': self.company.status,
        })
        self.assertEqual(response.status_code, 302)
        self.company.refresh_from_db()
        self.assertEqual(self.company.name, 'Updated Company')

    def test_company_delete_view_with_permission(self):
        self.user.groups.add(self.normal_user_group)
        response = self.client.post(reverse('crm:company-delete', kwargs={'pk': self.company.pk}))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Company.objects.filter(pk=self.company.pk).exists())


class ProjectViewsTestCase(TestCase):
    def setUp(self):
        # Create a user
        self.user = User.objects.create_user(username='testuser', password='password')
        self.client.login(username='testuser', password='password')

        # Create a group and permissions
        self.normal_user_group = Group.objects.create(name='Normal User')

        view_perm = Permission.objects.get(codename='view_project')
        add_perm = Permission.objects.get(codename='add_project')
        change_perm = Permission.objects.get(codename='change_project')
        delete_perm = Permission.objects.get(codename='delete_project')

        self.normal_user_group.permissions.add(view_perm, add_perm, change_perm, delete_perm)

        # Create a company for the project
        self.company = Company.objects.create(
            name='Test Company',
            ceo='Test CEO',
            address='123 Test St',
            phone='555-5555',
            responsible_person='Jane Doe',
            activity_type='BUILDING',
            email='company@example.com'
        )

        # Create a project instance
        self.project = Project.objects.create(
            title='Test Project',
            company=self.company,
            address='Project Address',
            phone='111-2222',
            start_date='2025-01-01'
        )

    def test_project_list_view_with_permission(self):
        self.user.groups.add(self.normal_user_group)
        response = self.client.get(reverse('crm:project-list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.project.title)

    def test_project_list_view_no_permission(self):
        response = self.client.get(reverse('crm:project-list'))
        self.assertEqual(response.status_code, 403)

    def test_project_create_view_with_permission(self):
        self.user.groups.add(self.normal_user_group)
        response = self.client.post(reverse('crm:project-create'), {
            'title': 'New Project',
            'company': self.company.pk,
            'address': 'New Address',
            'phone': '333-4444',
            'start_date': '2025-02-01',
            'status': 'ACTIVE'
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Project.objects.filter(title='New Project').exists())

    def test_project_update_view_with_permission(self):
        self.user.groups.add(self.normal_user_group)
        update_url = reverse('crm:project-update', kwargs={'pk': self.project.pk})
        response = self.client.post(update_url, {
            'title': 'Updated Project',
            'company': self.company.pk,
            'address': self.project.address,
            'phone': self.project.phone,
            'start_date': self.project.start_date,
            'status': self.project.status
        })
        self.assertEqual(response.status_code, 302)
        self.project.refresh_from_db()
        self.assertEqual(self.project.title, 'Updated Project')

    def test_project_delete_view_with_permission(self):
        self.user.groups.add(self.normal_user_group)
        response = self.client.post(reverse('crm:project-delete', kwargs={'pk': self.project.pk}))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Project.objects.filter(pk=self.project.pk).exists())


class EmployeeViewsTestCase(TestCase):
    def setUp(self):
        # Create a user
        self.user = User.objects.create_user(username='testuser', password='password')
        self.client.login(username='testuser', password='password')

        # Create a group and permissions
        self.normal_user_group = Group.objects.create(name='Normal User')

        view_perm = Permission.objects.get(codename='view_employee')
        add_perm = Permission.objects.get(codename='add_employee')
        change_perm = Permission.objects.get(codename='change_employee')
        delete_perm = Permission.objects.get(codename='delete_employee')

        self.normal_user_group.permissions.add(view_perm, add_perm, change_perm, delete_perm)

        # Create an employee instance
        self.employee = Employee.objects.create(
            full_name='Test Employee',
            national_id='1234567890',
            birth_date='1990-01-01',
            phone='111-3333',
            email='employee@example.com',
            address='Employee Address',
            position='Tester',
            rating=5
        )

    def test_employee_list_view_with_permission(self):
        self.user.groups.add(self.normal_user_group)
        response = self.client.get(reverse('crm:employee-list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.employee.full_name)

    def test_employee_create_view_with_permission(self):
        self.user.groups.add(self.normal_user_group)
        response = self.client.post(reverse('crm:employee-create'), {
            'full_name': 'New Employee',
            'national_id': '0987654321',
            'birth_date': '1995-01-01',
            'phone': '444-5555',
            'email': 'new_employee@example.com',
            'address': 'New Address',
            'collaboration_status': 'ACTIVE',
            'position': 'Developer',
            'rating': 4
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Employee.objects.filter(full_name='New Employee').exists())

    def test_employee_update_view_with_permission(self):
        self.user.groups.add(self.normal_user_group)
        update_url = reverse('crm:employee-update', kwargs={'pk': self.employee.pk})
        response = self.client.post(update_url, {
            'full_name': 'Updated Employee',
            'national_id': self.employee.national_id,
            'birth_date': self.employee.birth_date,
            'phone': self.employee.phone,
            'email': self.employee.email,
            'address': self.employee.address,
            'collaboration_status': self.employee.collaboration_status,
            'position': 'Senior Developer',
            'rating': self.employee.rating
        })
        self.assertEqual(response.status_code, 302)
        self.employee.refresh_from_db()
        self.assertEqual(self.employee.full_name, 'Updated Employee')

    def test_employee_delete_view_with_permission(self):
        self.user.groups.add(self.normal_user_group)
        response = self.client.post(reverse('crm:employee-delete', kwargs={'pk': self.employee.pk}))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Employee.objects.filter(pk=self.employee.pk).exists())
