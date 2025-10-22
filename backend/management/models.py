from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator

# Get the User model set in settings.py (defaults to django.contrib.auth.models.User)
User = settings.AUTH_USER_MODEL

class Project(models.Model):
    """
    Represents a major organizational unit, a container for boards and tasks.
    """
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='owned_projects')
    members = models.ManyToManyField(User, related_name='projects', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Board(models.Model):
    """
    Represents a status column in a Kanban flow (e.g., To Do, In Progress, Done).
    """
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='boards')
    name = models.CharField(max_length=100)
    # The order field is crucial for maintaining the column sequence on the frontend
    order = models.IntegerField(default=0) 

    class Meta:
        # Ensures boards within a project are ordered correctly and unique by project
        ordering = ['order']
        unique_together = ('project', 'name')

    def __str__(self):
        return f"{self.project.name} - {self.name}"

class Task(models.Model):
    """
    The fundamental work item.
    """
    PRIORITY_CHOICES = (
        (1, 'Low'),
        (2, 'Medium'),
        (3, 'High'),
        (4, 'Urgent'),
    )

    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    priority = models.IntegerField(choices=PRIORITY_CHOICES, default=2)
    assigned_to = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='assigned_tasks'
    )
    due_date = models.DateField(null=True, blank=True)
    # The order field is critical for drag-and-drop within a board column
    order = models.IntegerField(default=0) 

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        # Orders tasks within a board column
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title