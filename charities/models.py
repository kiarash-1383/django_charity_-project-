from django.db import models
from accounts.models import User
from django.db.models import Q

class TaskManager(models.Manager):
    def related_tasks_to_charity(self, user):
        
       task = self.filter(charity__user = user)
       return task

    def related_tasks_to_benefactor(self, user):

        task = self.filter(assigned_benefactor__user = user)
        return task
    
    def all_related_tasks_to_user(self, user):
        
        task = self.filter(Q(charity__user = user) | Q(assigned_benefactor__user = user) | Q(state = 'P') )
        return task


class Benefactor(models.Model):
    
    LEVEL_CHOICES = (
        (0, 'مبتدی'),
        (1, 'متوسط'),
        (2, 'متخصص'),
    )
    
    user = models.OneToOneField(User , on_delete= models.CASCADE)
   

    experience = models.SmallIntegerField(
        choices=LEVEL_CHOICES,
        default=0
    )
    
    free_time_per_week = models.PositiveSmallIntegerField(default=0)

    

class Charity(models.Model):
    
    user = models.OneToOneField(User , on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    reg_number = models.CharField(max_length=10)

class Task(models.Model):
    
    
    choices_field = (  ('M' , 'Male') , ('F' , 'Female'))

    assigned_benefactor = models.ForeignKey(Benefactor , null= True , on_delete= models.SET_NULL)
    charity = models.ForeignKey(Charity , on_delete=models.CASCADE )
    age_limit_from = models.IntegerField(blank= True ,null = True)
    age_limit_to = models.IntegerField(blank=True , null=True)
    date = models.DateTimeField(blank=True , null=True)
    description = models.TextField(blank=True , null=True)
    gender_limit =   models.CharField(max_length=1 ,choices=choices_field , blank= True , null= True)

    state = models.CharField(
    max_length=1,
    choices=[
        ('P', 'Pending'),
        ('W', 'Waiting'),
        ('A', 'Assigned'),
        ('D', 'Done'),
    ],
    default='P'
    )
    title = models.CharField(max_length=60)

    objects = TaskManager()

