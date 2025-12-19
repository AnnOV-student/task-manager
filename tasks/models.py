from django.db import models 
from django.contrib.auth.models import User 
from django.utils import timezone 
 
class Category(models.Model): 
    name = models.CharField(max_length=100) 
 
    class Meta: 
        verbose_name = "Category" 
        verbose_name_plural = "Categories" 
 
    def __str__(self): 
        return self.name 
 
class Task(models.Model): 
    STATUS_CHOICES = [ 
        ("todo", "Not done"), 
        ("done", "Done"), 
    ] 
 
    title = models.CharField(max_length=200) 
    description = models.TextField(blank=True) 
    created_at = models.DateTimeField(auto_now_add=True) 
    deadline = models.DateTimeField(null=True, blank=True) 
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="todo") 
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True) 
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="assigned_tasks") 
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name="created_tasks") 
 
    class Meta: 
        verbose_name = "Task" 
        verbose_name_plural = "Tasks" 
        ordering = ["-created_at"] 
 
    def __str__(self): 
        return self.title 
