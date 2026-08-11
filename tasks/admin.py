from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'owner', 'priority', 'category', 'due_date', 'is_done', 'created_at')
    list_filter = ('priority', 'is_done', 'category')
    search_fields = ('title', 'description', 'tags', 'owner__username')
    date_hierarchy = 'due_date'
