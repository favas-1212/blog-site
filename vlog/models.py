from django.db import models
from ckeditor.fields import RichTextField as richtextfield

# Create your models here.
class Blog(models.Model):
    title = models.CharField(max_length=200)
    image=models.CharField(max_length=2025)
    content = richtextfield()
    description=models.TextField(max_length=300)
    date = models.DateTimeField(auto_now_add=True)
    likes = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title
    
class Comment(models.Model):
    posts=models.ForeignKey(Blog, on_delete=models.CASCADE, related_name='comments')
    name=models.CharField(max_length=100)
    email=models.EmailField()
    body=models.TextField()
    date=models.DateTimeField(auto_now_add=True)