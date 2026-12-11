from django.db import models

# Member DB
class Department(models.Model):
    dept = models.CharField(max_length=20, primary_key=True)
    department = models.CharField(max_length=100)
    level = models.PositiveSmallIntegerField(default=5)
    objects = models.Manager()

    def __str__(self):
        return str(self.department) + " (" + str(self.pk) + ")"

class Role(models.Model):
    role = models.CharField(max_length=100)
    level = models.PositiveSmallIntegerField(default=10)
    departments = models.ManyToManyField(Department)
    superior = models.ForeignKey('self',null=True,blank=True,on_delete=models.PROTECT,related_name='subordinates')
    objects = models.Manager()

    def __str__(self):
        return str(self.role) + " (" + str(self.pk) + ")"

    def get_root(self):
        current_superior = self
        while current_superior.superior:
            current_superior = current_superior.superior
        return current_superior

    def get_superior(self):
        return self.superior
    
    #   get_subordinates(self):
        # self.subordinates.all()

class Member(models.Model):
    surname = models.CharField(max_length=150)
    livedName = models.CharField(max_length=150)
    idNumber = models.CharField(max_length=6, primary_key=True)
    emailContact = models.EmailField()
    role = models.ManyToManyField(Role)
    objects = models.Manager()

    def __str__(self):
        return str(self.surname) + ", " + str(self.livedName)