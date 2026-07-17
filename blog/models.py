from django.db import models
from django.contrib.auth.models import User

STATUS = ((0,"Draft"),(1,"Publish"))

class Post(models.Model):
    organization = models.CharField(max_length=100)
    description = models.TextField()
    zipcode = models.CharField(max_length=10)
    state = models.CharField(max_length=2)
    city = models.CharField(max_length=20)
    status = models.IntegerField(choices=STATUS, default=0)
    website = models.URLField(max_length=200)
    submitted_by_name = models.CharField(max_length=100, blank=True)
    submitted_by_email = models.EmailField(blank=True)


    def __str__(self):
        return self.organization

class Legislation(models.Model):
    state = models.CharField(max_length=20)
    status = models.IntegerField(choices=STATUS, default=0)
    leg_topic = models.CharField(max_length=100)
    progress = models.CharField(max_length=50)
    description = models.TextField()
    website = models.URLField(max_length=200)
    billnum = models.CharField(max_length=20)
    sponsors = models.TextField()
    
    def __str__(self):
        return self.leg_topic
# Create your models here.
