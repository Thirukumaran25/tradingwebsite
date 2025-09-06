from django.db import models
from django.contrib.auth.models import User


# Create your models here.


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=255)
    mobile_number = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return f'{self.user.username}\'s Profile'
    

class Stock(models.Model):
    image=models.ImageField(upload_to='blog/')
    heading=models.CharField()
    published=models.DateTimeField( auto_now_add=True)

    def __str__(self):
        return self.heading
    

class Mutualfund(models.Model):
    image=models.ImageField(upload_to='blog/')
    heading=models.CharField()
    published=models.DateTimeField( auto_now_add=True)

    def __str__(self):
        return self.heading
    

class Personalfin(models.Model):
    image=models.ImageField(upload_to='blog/')
    heading=models.CharField()
    published=models.DateTimeField( auto_now_add=True)

    def __str__(self):
        return self.heading
    

class Future(models.Model):
    image=models.ImageField(upload_to='blog/')
    heading=models.CharField()
    published=models.DateTimeField( auto_now_add=True)

    def __str__(self):
        return self.heading
    


# about page

class AboutChoose(models.Model):
    image=models.ImageField(upload_to='blog/')
    heading=models.CharField()

    def __str__(self):
        return self.heading
    
class AboutContent1(models.Model):
    image=models.ImageField(upload_to='blog/')
    heading=models.CharField()

    def __str__(self):
        return self.heading
    
class AboutContent2(models.Model):
    image=models.ImageField(upload_to='blog/')
    heading=models.CharField()

    def __str__(self):
        return self.heading
    

class BlogContent1(models.Model):
    image=models.ImageField(upload_to='blog/')
    heading1=models.CharField()
    heading2=models.CharField()

    def __str__(self):
        return self.heading1
    


# home page

class Homecontent1(models.Model):
    image=models.ImageField(upload_to='blog/')
    heading1=models.CharField()
    heading2=models.CharField()

    def __str__(self):
        return self.heading1
    

class Homecontent2(models.Model):
    image=models.ImageField(upload_to='blog/')
    heading1=models.CharField()
    heading2=models.CharField()

    def __str__(self):
        return self.heading1
    
class Homecontent3(models.Model):
    image=models.ImageField(upload_to='blog/')
    heading1=models.CharField()
    heading2=models.CharField()

    def __str__(self):
        return self.heading1
    

class Homecontent4(models.Model):
    image=models.ImageField(upload_to='blog/')
    image1=models.ImageField(upload_to='blog/')
    image2=models.ImageField(upload_to='blog/')
    image3=models.ImageField(upload_to='blog/')
    image4=models.ImageField(upload_to='blog/')


class Homecontent5(models.Model):
    image=models.ImageField(upload_to='blog/')


class Homecontent6(models.Model):
    image=models.ImageField(upload_to='blog/')

class Homecontent7(models.Model):
    image=models.ImageField(upload_to='blog/')
    heading1=models.CharField()
    heading2=models.CharField()

    def __str__(self):
        return self.heading1

#partnerpage

class Partnercontent1(models.Model):
    image=models.ImageField(upload_to='blog/')

class Partnercontent2(models.Model):
    image=models.ImageField(upload_to='blog/')
    heading1=models.CharField()
    heading2=models.CharField()

    def __str__(self):
        return self.heading1
    


#login page

class Logincontent(models.Model):
    image=models.ImageField(upload_to='blog/')


class Registercontent(models.Model):
    image=models.ImageField(upload_to='blog/')