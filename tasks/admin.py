from django.contrib import admin 
from .models import Task, Category 
 
@admin.register(Category) 
class CategoryAdmin(admin.ModelAdmin): 
    list_display = ("name",) 
    search_fields = ("name",) 
 
@admin.register(Task) 
class TaskAdmin(admin.ModelAdmin): 
    list_display = ("title", "status", "category", "assigned_to", "deadline", "created_at") 
    list_filter = ("status", "category", "created_at") 
    search_fields = ("title", "description") 
