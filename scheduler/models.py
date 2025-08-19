from django.db import models
from django.contrib.auth.models import User



class SocialAccount(models.Model):
    PLATFORM_CHOICES = [
        ('TWITTER','Twitter'),
        ('FACEBOOK','Facebook'),
        ('INSTAGRAM','Instagram')
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='social_accounts')
    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES)
    account_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.user.username} - {self.platform}"



class Category(models.Model):
    name = models.CharField(max_length=50)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='categories')

    def __str__(self):
        return self.name



class Tag(models.Model):
    name = models.CharField(max_length=50)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tags')

    def __str__(self):
        return self.name


class Post(models.Model):
    STATUS_CHOICES = [
        ('SCHEDULED','Scheduled'),
        ('PUBLISHED','Published'),
        ('FAILED','Failed')
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    social_account = models.ForeignKey(SocialAccount, on_delete=models.CASCADE, related_name='posts')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True)
    content = models.TextField()
    image = models.ImageField(upload_to='post_images/', blank=True, null=True)
    scheduled_time = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='SCHEDULED')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.content[:30]} - {self.status}"

