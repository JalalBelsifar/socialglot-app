from django.db import models
from django.contrib.auth.models import AbstractUser
from datetime import date


# Create your models here.
class SocialUser(AbstractUser):

    email = models.EmailField(max_length=250)
    age = models.IntegerField(default=18)
    bio = models.TextField(null=True, blank=True)
    website = models.URLField(max_length=210, null=True, blank=True)
    avatar = models.ImageField(upload_to="images/", null=True, blank=True)
    created_on = models.DateField(auto_now_add=True)
    follower = models.ManyToManyField(
        "self", symmetrical=False, blank=True, null=True)

    def __str__(self):
        return self.username

# Create your models here.


class Post(models.Model):
    image = models.ImageField(upload_to="images/", null=True, blank=True)
    post_user = models.ForeignKey(
        SocialUser, on_delete=models.CASCADE, related_name="image")


class Location(models.Model):
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=300)

    def __str__(self):
        return f'{self.name} ({self.address})'


class Participant(models.Model):
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.email


class Meetup(models.Model):
    title = models.CharField(max_length=200)
    organizer_email = models.EmailField()
    date = models.DateField()
    slug = models.SlugField(unique=True)
    description = models.TextField()
    image = models.ImageField(upload_to='images', null=True, blank=True)
    location = models.ForeignKey(Location, on_delete=models.CASCADE)
    participants = models.ManyToManyField(Participant)

    def __str__(self):
        return f'{self.title} - {self.slug}'
