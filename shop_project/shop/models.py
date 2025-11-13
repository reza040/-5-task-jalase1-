from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=127)
    
    def str(self):
        return self.name

class Brand(models.Model):
    name = models.CharField(max_length=127)
    
    def str(self):
        return self.name

class Product(models.Model):
    CATEGORIES = [
        ('0', 'دیجیتال'),
        ('1', 'پوشاک'), 
        ('2', 'خانه'),
        ('3', 'کتاب'),
    ]
    
    name = models.CharField(max_length=127)
    description = models.TextField(blank=True)
    price = models.IntegerField(default=0)
    brand = models.ForeignKey(Brand, on_delete=models.SET_NULL, null=True)
    categories = models.ManyToManyField(Category)
    in_stock = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def str(self):
        return self.name