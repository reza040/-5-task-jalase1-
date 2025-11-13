from django.contrib import admin
from .models import Department, Professor, Course, Student, Enrollment

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'student_id', 'department', 'enrollment_date']
    list_filter = ['department', 'enrollment_date']
    search_fields = ['first_name', 'last_name', 'student_id']

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'credits', 'department', 'professor']
    list_filter = ['department']
    search_fields = ['name', 'code']

@admin.register(Professor)
class ProfessorAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'employee_id', 'department', 'rank']
    list_filter = ['department', 'rank']
    search_fields = ['first_name', 'last_name']

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'enrollment_date', 'grade']
    list_filter = ['enrollment_date', 'grade']
    search_fields = ['student__first_name', 'student__last_name', 'course__name']

admin.site.register(Department)