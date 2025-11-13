from django.db import models

class EventCategory(models.Model):
    name = models.CharField(max_length=127)
    color = models.CharField(max_length=7, default='#007bff')  # کد رنگ
    
    def str(self):
        return self.name

class Organizer(models.Model):
    name = models.CharField(max_length=127)
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True)
    
    def str(self):
        return self.name

class Event(models.Model):
    TYPE_CHOICES = [
        ('0', 'همایش'),
        ('1', 'کارگاه'),
        ('2', 'سمینار'),
        ('3', 'جشن'),
        ('4', 'ورزشی'),
    ]
    
    STATUS_CHOICES = [
        ('0', 'برنامه‌ریزی شده'),
        ('1', 'در حال برگزاری'),
        ('2', 'تمام شده'),
        ('3', 'لغو شده'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    event_type = models.CharField(max_length=1, choices=TYPE_CHOICES)
    category = models.ForeignKey(EventCategory, on_delete=models.SET_NULL, null=True)
    organizer = models.ForeignKey(Organizer, on_delete=models.CASCADE)
    location = models.CharField(max_length=255)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='0')
    max_attendees = models.IntegerField(default=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def str(self):
        return self.title

class Attendee(models.Model):
    first_name = models.CharField(max_length=127)
    last_name = models.CharField(max_length=127)
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True)
    events = models.ManyToManyField(Event, through='Registration')
    
    def str(self):
        return f"{self.first_name} {self.last_name}"

class Registration(models.Model):
    attendee = models.ForeignKey(Attendee, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    registration_date = models.DateTimeField(auto_now_add=True)
    is_confirmed = models.BooleanField(default=False)
    
    class Meta:
        unique_together = ['attendee', 'event']