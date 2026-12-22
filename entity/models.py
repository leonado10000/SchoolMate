from django.db import models

# Create your models here.

class School(models.Model):
    school_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
