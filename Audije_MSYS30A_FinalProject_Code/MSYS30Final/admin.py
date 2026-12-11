from django.contrib import admin

# Register your models here.

from .models import Department, Role, Member

admin.site.register(Department)
admin.site.register(Role)
admin.site.register(Member)