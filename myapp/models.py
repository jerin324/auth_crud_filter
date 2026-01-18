from django.db import models
from django.contrib.auth.models import AbstractUser

class authUserModel(AbstractUser):
    full_name=models.CharField(max_length=100,null=True)
    
    def __str__(self):
        return f'{self.username}'
    
    
class subjectModel(models.Model):
    DEPT_TYPES=[
        ('cse','cse'),
        ('eee','eee'),
        ('civil','civil'),
    ]
    
    subject_name=models.CharField(max_length=100,null=True)
    description=models.TextField(null=True)
    dept_type=models.CharField(choices=DEPT_TYPES,max_length=100,null=True)
    
    def __str__(self):
        return f'{self.subject_name}'
    
