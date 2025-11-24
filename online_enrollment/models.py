from django.db import models

class studentinformation(models.Model):
    full_name = models.CharField(max_length = 255)
    age = models.IntegerField()
    birthday = models.CharField(max_length = 255)
    gender = models.CharField(max_length = 255)
    contact_number = models.CharField()

    def __str__(self):
        return f"{self.full_name}"
    
class academicbackground(models.Model):
    student_id_number = models.CharField()
    course = models.CharField()
    year_level = models.CharField()
    LRN = models.CharField()
    units_earned = models.IntegerField()

    def __str__(self):
        return f"{self. student_id_number}"
    
class parentguardianinformation(models.Model):
    full_name = models.CharField(max_length = 255)
    age = models.IntegerField()
    birthday = models.CharField(max_length = 255)
    contact_number = models.CharField()
    address = models.CharField(max_length = 255)

    def __str__(self):
        return f"{self.full_name}"
    
class persontocontact(models.Model):
    full_name = models.CharField(max_length = 255)
    address = models.CharField(max_length = 255)
    contact_number = models.CharField()
    email_address = models.CharField(max_length = 255)
    facebook_name = models.CharField(max_length = 255)

    def __str__(self):
        return f"{self.full_name}"
    
class programdescription(models.Model):
    course = models.CharField(max_length = 255)
    program_adviser = models.CharField(max_length = 255)
    program_chairperson = models.CharField(max_length = 255)
    program_courses = models.CharField(max_length = 255)
    program_duration = models.IntegerField()

    def __str__(self):
        return f"{self.course}"
    


# Create your models here.
