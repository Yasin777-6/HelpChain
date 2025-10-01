from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models import Q

class CustomUser(AbstractUser):
    ROLE_CHOICES=[('volunteer','Volunteer'),
                  ('creator','Creator')]
    telegram_id=models.IntegerField(unique=True,null=True,blank=True)
    role = models.CharField(max_length=20,choices=ROLE_CHOICES)

class Departments(models.Model):
    name=models.CharField(max_length=200)
    def __str__(self):
        return self.name
    
class Creator(models.Model):
    user = models.OneToOneField(CustomUser,on_delete=models.CASCADE,related_name='creator')
    created_tasks=models.ForeignKey('Task',on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username
    

class Volunteer(models.Model):
    user=models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    hours=models.FloatField()
    department=models.ForeignKey(Departments,on_delete=models.CASCADE,related_name='volunteers',null=True,blank=True)
    
    @property
    def tasks_completed(self):
        return self.tasks.filter(is_completed=True)
    @property
    def tasks_assigned(self):
        return self.tasks.filter(is_assigned=True)
    
    def update_hours(self):
        completed_tasks=self.tasks.filter(is_completed=True)
        self.hours=sum(task.hours_award for task in completed_tasks)
        return self.hours

    



    
class Task(models.Model):
    name=models.CharField(max_length=200)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    create_by = models.ForeignKey(Creator,on_delete=models.CASCADE,null=True,blank=True,default=None)
    start_time = models.DateTimeField()
    assigned_to=models.ForeignKey(Volunteer,on_delete=models.SET_NULL,related_name='tasks',null=True,blank=True)
    is_assigned=models.BooleanField(default=False)
    is_completed = models.BooleanField(default=False)
    hours_award = models.FloatField()

    def __str__(self):
        return self.name
    






   