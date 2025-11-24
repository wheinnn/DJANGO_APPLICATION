from django.contrib import admin
from .models import studentinformation, academicbackground, parentguardianinformation, persontocontact, programdescription

admin.site.register(studentinformation)
admin.site.register(academicbackground)
admin.site.register(parentguardianinformation)
admin.site.register(persontocontact)
admin.site.register(programdescription)
# Register your models here.
