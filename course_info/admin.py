from django.contrib import admin
from .models import Period, Year, Semester, Course, Instructor, Student, Section, Registration

admin.site.register(Period)
admin.site.register(Year)
admin.site.register(Semester)
admin.site.register(Course)
admin.site.register(Instructor)
admin.site.register(Student)
admin.site.register(Section)
admin.site.register(Registration)