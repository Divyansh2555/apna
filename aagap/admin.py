from django.contrib import admin
from .models import Student, Attendance, Payment

# Inline for Attendance in Student
class AttendanceInline(admin.TabularInline):
    model = Attendance
    extra = 1
    readonly_fields = ('student_name',)
    fields = ('student', 'student_name', 'date', 'present')

# Inline for Payment in Student
class PaymentInline(admin.TabularInline):
    model = Payment
    extra = 1
    readonly_fields = ('student_name', 'phone_num')
    fields = ('student', 'student_name', 'phone_num', 'date', 'pay')

# Student Admin
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'father_name', 'mother_name', 'age', 'email', 'phone', 'roll_number', 'state', 'city', 'pincode')
    search_fields = ('name', 'roll_number', 'phone', 'email')
    list_filter = ('state', 'city', 'age')
    inlines = [AttendanceInline, PaymentInline]

# Attendance Admin
@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'student', 'date', 'present')
    search_fields = ('student_name',)
    list_filter = ('date', 'present')

# Payment Admin
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'student', 'phone_num', 'date', 'pay')
    search_fields = ('student_name', 'phone_num')
    list_filter = ('date',)