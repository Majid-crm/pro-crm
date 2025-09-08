from django.db import models
from django.urls import reverse
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.contrib.auth.models import User

# Create your models here.

class Company(models.Model):
    ACTIVITY_CHOICES = [
        ('BUILDING', 'ساختمانی'),
        ('CONSULTING', 'مشاوره'),
        ('CONTRACTING', 'پیمانکاری'),
        ('OTHER', 'سایر'),
    ]
    STATUS_CHOICES = [
        ('ACTIVE', 'فعال'),
        ('INACTIVE', 'غیر فعال'),
    ]

    name = models.CharField(max_length=255, verbose_name="نام شرکت")
    address = models.TextField(verbose_name="آدرس")
    phone = models.CharField(max_length=20, verbose_name="تلفن")
    ceo = models.CharField(max_length=100, verbose_name="مدیر عامل")
    responsible_person = models.CharField(max_length=100, verbose_name="مسئول")
    activity_type = models.CharField(max_length=20, choices=ACTIVITY_CHOICES, verbose_name="نوع فعالیت شرکت")
    activity_type_other = models.CharField(max_length=100, blank=True, null=True, verbose_name="نوع فعالیت (سایر)")
    email = models.EmailField(verbose_name="ایمیل")
    website = models.URLField(blank=True, null=True, verbose_name="وب‌سایت")
    description = models.TextField(blank=True, null=True, verbose_name="توضیحات تکمیلی")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='ACTIVE', verbose_name="وضعیت شرکت")
    progress = models.TextField(blank=True, null=True, verbose_name="پیشرفت شرکت", help_text="مراحل پیشنهادی: تماس اولیه، ارسال مدارک، جلسه و مذاکره، مذاکرات نهایی، قرارداد")

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('crm:company-detail', kwargs={'pk': self.pk})

class Project(models.Model):
    STATUS_CHOICES = [
        ('ACTIVE', 'فعال'),
        ('INACTIVE', 'غیر فعال'),
    ]

    title = models.CharField(max_length=255, verbose_name="عنوان پروژه")
    address = models.TextField(verbose_name="آدرس پروژه")
    phone = models.CharField(max_length=20, verbose_name="شماره تماس پروژه")
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='projects', verbose_name="شرکت مرتبط")
    board_members = models.TextField(blank=True, null=True, verbose_name="اعضای هیئت مدیره پروژه")
    start_date = models.DateField(verbose_name="تاریخ شروع")
    end_date = models.DateField(blank=True, null=True, verbose_name="تاریخ پایان")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='ACTIVE', verbose_name="وضعیت پروژه")
    description = models.TextField(blank=True, null=True, verbose_name="توضیحات پروژه")
    progress = models.TextField(blank=True, null=True, verbose_name="پیشرفت پروژه", help_text="مراحل پیشنهادی: تماس اولیه، ارسال مدارک، جلسه و مذاکره، مذاکرات نهایی، قرارداد")
    employees = models.ManyToManyField('Employee', blank=True, related_name='projects', verbose_name="کارمندان اختصاص یافته")

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('crm:project-detail', kwargs={'pk': self.pk})


class Task(models.Model):
    STATUS_CHOICES = [
        ('TODO', 'برای انجام'),
        ('IN_PROGRESS', 'در حال انجام'),
        ('DONE', 'انجام شده'),
    ]

    title = models.CharField(max_length=255, verbose_name="عنوان وظیفه")
    description = models.TextField(blank=True, null=True, verbose_name="توضیحات")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='TODO', verbose_name="وضعیت")
    due_date = models.DateField(blank=True, null=True, verbose_name="تاریخ سررسید")
    assigned_to = models.ForeignKey('Employee', on_delete=models.SET_NULL, null=True, blank=True, related_name='tasks', verbose_name="اختصاص به")

    # Generic foreign key for related object
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, null=True, blank=True)
    object_id = models.PositiveIntegerField(null=True, blank=True)
    content_object = GenericForeignKey('content_type', 'object_id')

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('crm:task-detail', kwargs={'pk': self.pk})


class Meeting(models.Model):
    subject = models.CharField(max_length=255, verbose_name="موضوع جلسه")
    participants = models.ManyToManyField('Employee', related_name='meetings', verbose_name="شرکت‌کنندگان")
    date_time = models.DateTimeField(verbose_name="تاریخ و ساعت جلسه")
    minutes = models.TextField(blank=True, null=True, verbose_name="صورتجلسه")

    # Generic foreign key for related object
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, null=True, blank=True)
    object_id = models.PositiveIntegerField(null=True, blank=True)
    content_object = GenericForeignKey('content_type', 'object_id')

    def __str__(self):
        return self.subject

    def get_absolute_url(self):
        return reverse('crm:meeting-detail', kwargs={'pk': self.pk})

class Employee(models.Model):
    COLLABORATION_STATUS_CHOICES = [
        ('ACTIVE', 'فعال'),
        ('INACTIVE', 'غیر فعال'),
    ]

    full_name = models.CharField(max_length=100, verbose_name="نام و نام خانوادگی")
    national_id = models.CharField(max_length=10, unique=True, verbose_name="کد ملی")
    birth_date = models.DateField(verbose_name="تاریخ تولد")
    phone = models.CharField(max_length=20, verbose_name="شماره تماس")
    email = models.EmailField(unique=True, verbose_name="ایمیل")
    address = models.TextField(verbose_name="آدرس محل سکونت")
    resume = models.FileField(upload_to='resumes/', blank=True, null=True, verbose_name="رزومه")
    collaboration_place_project = models.ForeignKey(Project, on_delete=models.SET_NULL, blank=True, null=True, verbose_name="محل همکاری (پروژه)")
    collaboration_place_other = models.CharField(max_length=100, blank=True, null=True, verbose_name="محل همکاری (سایر)")
    position = models.CharField(max_length=100, verbose_name="سمت/شغل")
    rating = models.PositiveIntegerField(default=1, verbose_name="امتیاز کارمند")
    description = models.TextField(blank=True, null=True, verbose_name="توضیحات تکمیلی")
    collaboration_status = models.CharField(max_length=10, choices=COLLABORATION_STATUS_CHOICES, default='ACTIVE', verbose_name="وضعیت همکاری")

    def __str__(self):
        return self.full_name

    def get_absolute_url(self):
        return reverse('crm:employee-detail', kwargs={'pk': self.pk})

class Attachment(models.Model):
    file = models.FileField(upload_to='attachments/', verbose_name="فайл")
    uploaded_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ بارگذاری")

    # Generic foreign key to link to Company, Project, or Employee
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')

    def __str__(self):
        return self.file.name

class Reminder(models.Model):
    REPEAT_CHOICES = [
        ('NONE', 'بدون تکرار'),
        ('DAILY', 'روزانه'),
        ('WEEKLY', 'هفتگی'),
        ('MONTHLY', 'ماهانه'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="کاربر")
    title = models.CharField(max_length=255, verbose_name="عنوان یادآوری")
    description = models.TextField(blank=True, null=True, verbose_name="توضیحات")
    reminder_date = models.DateTimeField(verbose_name="تاریخ و ساعت یادآوری")
    repeat = models.CharField(max_length=10, choices=REPEAT_CHOICES, default='NONE', verbose_name="تکرار")

    # Generic foreign key for related object
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, null=True, blank=True)
    object_id = models.PositiveIntegerField(null=True, blank=True)
    content_object = GenericForeignKey('content_type', 'object_id')
    related_to_other = models.CharField(max_length=255, blank=True, null=True, verbose_name="مربوط به (سایر)")

    def __str__(self):
        return self.title
