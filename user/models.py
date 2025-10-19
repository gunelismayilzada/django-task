from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):

    favorite_color = models.CharField(max_length=200, null=True, blank=True)

    class Meta:
        verbose_name = 'user'
        verbose_name_plural = 'users'

class Question(models.Model):
    question = models.CharField(max_length=255)

    def __str__(self):
        return self.question
    
    class Meta:
        verbose_name_plural = "Questions"

class Answers(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="answer")
    text = models.TextField()
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.question} {self.text[:20]}"
    
    class Meta:
        verbose_name_plural = "Answers"
