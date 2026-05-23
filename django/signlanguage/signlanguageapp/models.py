from django.db import models

# Create your models here.

class LoginTable(models.Model):
    Username = models.CharField(max_length=30, null=True, blank=True)
    Password = models.CharField(max_length=30, null=True, blank=True)
    UserType = models.CharField(max_length=30, null=True, blank=True)

class UserTable(models.Model):
    LoginId = models.ForeignKey(LoginTable,models.CASCADE,null=True,blank=True)
    Name = models.CharField(max_length=30,null=True,blank=True)
    PhoneNumber = models.IntegerField(null=True,blank=True)
    Place = models.CharField(max_length=30, null=True, blank=True)
    Email = models.CharField(max_length=30, null=True, blank=True)
    dateofbirth=models.DateField(null=True,blank=True)

    

class ComplaintTable(models.Model):  
    Complaint =models.CharField(max_length=2000, null=True, blank=True) 
    Date = models.DateField(auto_now_add=True)
    Reply = models.CharField(max_length=500, null=True, blank=True)
    UserID = models.ForeignKey(UserTable,models.CASCADE,null=True,blank=True)

class feedbackTable(models.Model):
    Feedback =models.CharField(max_length=2000,null=True,blank=True)
    Date =models.DateField(auto_now_add=True)
    UserID = models.ForeignKey(UserTable,models.CASCADE,null=True,blank=True)

class RatingTable(models.Model):
    Rating =models.FloatField(max_length=30,null=True,blank=True)
    Date =models.DateField(auto_now_add=True)
    UserID = models.ForeignKey(UserTable,models.CASCADE,null=True,blank=True)

