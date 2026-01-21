from django.contrib.auth.models import User
from django.db import models

class Booking(models.Model):
    date = models.DateField()
    description = models.CharField()
    timestamp = models.DateTimeField(auto_now=True)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE) 

    class Meta:
        abstract = True

class Consultation(Booking):
    
    def __str__(self):
        return super().__dict__

class Installation(Booking):

    def __str__(self):
        return super().__dict__    
