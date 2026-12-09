from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Student(models.Model):
  #id = models.AutoField()
  name = models.CharField(max_length=100)
  age = models.IntegerField(default=0)
  email = models.EmailField(null=True, blank=True)
  address = models.TextField(null=True, blank=True)

  def __str__(self):
        return self.name
  


class Product(models.Model):
  pass

class Profile(models.Model):

  user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

  profile_image = models.ImageField(
    upload_to='profile_images/',
    default='profile_images/default.png'
  )

  def __str__(self):
          return self.user.username




  