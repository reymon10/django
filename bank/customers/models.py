from django.db import models

# Create your models here.
class Person (models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=20)
    address = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    identificationNumber = models.CharField(max_length=10, unique=True, db_column='identification_number')

    class Meta:
        db_table = 'person'
        managed = False

    def __str__(self):
        return f"{self.name} - {self.identificationNumber}"


class Customer (models.Model):
    id = models.AutoField(primary_key=True)
    person = models.OneToOneField(Person, db_column='person_id', on_delete=models.CASCADE)
    state = models.BooleanField(default=True)
    password = models.CharField(max_length=100)

    class Meta:
        db_table = 'customer'
        managed = False

    def __str__(self):
        return self.person.name
