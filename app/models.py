from django.db import models

# Create your models here.
class Event(models.Model):
    event_name=models.CharField()
    location=models.CharField()
    event_date=models.DateTimeField(auto_now_add=True)
    description=models.TextField()
