from django.contrib import admin
from .models import Task, CustomUser, Volunteer, Creator, Departments


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at', 'assigned_to', 'create_by', 'hours_award')


@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):
    list_display = ('user', 'department', 'hours')  # fixed 'departments' -> 'department'
    # removed created_at because Volunteer has no created_at field


@admin.register(Creator)
class CreatorAdmin(admin.ModelAdmin):
    list_display = ('user',)  

    # Show number of tasks created
    def tasks_count(self, obj):
        return obj.created_tasks.count()
    tasks_count.short_description = "Tasks Created"


@admin.register(Departments)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name',)  # fixed tuple


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'telegram_id', 'role')
    # removed password (bad practice to display)
    # removed created_at (field doesn't exist)
