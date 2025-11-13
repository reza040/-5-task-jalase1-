from django.db import models

class Author(models.Model):
    first_name = models.CharField(max_length=127)
    last_name = models.CharField(max_length=127)
    email = models.EmailField()
    bio = models.TextField(blank=True)
    
    def str(self):
        return f"{self.first_name} {self.last_name}"

class Tag(models.Model):
    name = models.CharField(max_length=50)
    
    def str(self):
        return self.name

class Article(models.Model):
    STATUS_CHOICES = [
        ('0', 'پیش‌نویس'),
        ('1', 'منتشر شده'),
        ('2', 'آرشیو شده'),
    ]
    
    title = models.CharField(max_length=200)
    content = models.TextField()
    summary = models.TextField(max_length=500, blank=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    tags = models.ManyToManyField(Tag, blank=True)
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='0')
    publish_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def str(self):
        return self.title