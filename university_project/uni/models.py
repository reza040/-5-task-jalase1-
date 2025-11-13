from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=127)
    code = models.CharField(max_length=10, unique=True)
    
    def str(self):
        return f"{self.name} ({self.code})"

class Professor(models.Model):
    RANKS = [
        ('0', 'مربی'),
        ('1', 'استادیار'),
        ('2', 'دانشیار'),
        ('3', 'استاد'),
    ]
    
    first_name = models.CharField(max_length=127)
    last_name = models.CharField(max_length=127)
    employee_id = models.CharField(max_length=20, unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    rank = models.CharField(max_length=1, choices=RANKS)
    email = models.EmailField()
    
    def str(self):
        return f"دکتر {self.first_name} {self.last_name}"

class Course(models.Model):
    name = models.CharField(max_length=127)
    code = models.CharField(max_length=20, unique=True)
    credits = models.IntegerField(default=3)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    professor = models.ForeignKey(Professor, on_delete=models.SET_NULL, null=True)
    
    def str(self):
        return f"{self.name} ({self.code})"

class Student(models.Model):
    first_name = models.CharField(max_length=127)
    last_name = models.CharField(max_length=127)
    student_id = models.CharField(max_length=20, unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    enrollment_date = models.DateField()
    courses = models.ManyToManyField(Course, through='Enrollment')
    
    def str(self):
        return f"{self.first_name} {self.last_name} ({self.student_id})"

class Enrollment(models.Model):
    GRADES = [
        ('A', 'عالی'),
        ('B', 'خوب'),
        ('C', 'متوسط'),
        ('D', 'قابل قبول'),
        ('F', 'مردود'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrollment_date = models.DateField(auto_now_add=True)
    grade = models.CharField(max_length=1, choices=GRADES, null=True, blank=True)
    
    class Meta:
        unique_together = ['student', 'course']