from django.db import models

class Task(models.Model):
    PRIORITY_CHOICES = [
        ('0', 'کم'),
        ('1', 'متوسط'),
        ('2', 'بالا'),
        ('3', 'فوری'),
    ]
    
    STATUS_CHOICES = [
        ('0', 'در انتظار'),
        ('1', 'در حال انجام'),
        ('2', 'تمام شده'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    priority = models.CharField(max_length=1, choices=PRIORITY_CHOICES, default='1')
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='0')
    due_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    def str(self):
        return self.title

class Project(models.Model):
    name = models.CharField(max_length=127)
    description = models.TextField(blank=True)
    tasks = models.ManyToManyField(Task, blank=True)
    
    def str(self):
        return self.name