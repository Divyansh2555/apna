from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100)
    mother_name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    phone = models.IntegerField(unique=True)
    address = models.TextField()
    state = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    pincode = models.IntegerField()
    roll_number = models.IntegerField()

    def __str__(self):
        return f"{self.name} - {self.phone}"


class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    student_name = models.CharField(max_length=100, blank=True)
    date = models.DateField()
    present = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        self.student_name = self.student.name  # auto-fill student name
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student_name} - {self.date}"


class Payment(models.Model):  # Capitalized class name
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    student_name = models.CharField(max_length=100, blank=True)
    phone_num = models.IntegerField(blank=True, null=True)
    date = models.DateField()
    pay = models.CharField(max_length=100)  # Added max_length

    def save(self, *args, **kwargs):
        if self.student:
            self.student_name = self.student.name  # auto-fill student name
            self.phone_num = self.student.phone   # auto-fill phone number
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student_name} - {self.phone_num} - {self.date}"