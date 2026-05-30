from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Batch(models.Model):
    name = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    trainer = models.ForeignKey(User, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()

    def __str__(self):
        return self.name
    class Meta:
        verbose_name_plural = "Batches"

class Student(models.Model):
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name