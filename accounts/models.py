from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    """Наш кастомный пользователь. Логин - email."""
    email = models.EmailField(unique=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']  # username всё равно нужен


    def __str__(self):
        return self.email

class Resource(models.Model):
    """К чему нужен доступ. Например: 'documents', 'reports'."""
    name = models.CharField(max_length=100, unique=True)


    def __str__(self):
        return self.name

class Action(models.Model):
    """Что можно делать. Например: 'view', 'edit', 'delete'."""
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class Role(models.Model):
    """Роль пользователя."""
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Permission(models.Model):
    """Связка: Роль может совершать действия над Ресурсом."""
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    resource = models.ForeignKey(Resource, on_delete=models.CASCADE)
    action = models.ForeignKey(Action, on_delete=models.CASCADE)


    class Meta:
        unique_together = ('role', 'resource', 'action')

    def __str__(self):
        return f"{self.role} | {self.action} | {self.resource}"

class UserRole(models.Model):
    """У пользователя есть роль."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='roles')
    role = models.ForeignKey(Role, on_delete=models.CASCADE)


    class Meta:
        unique_together = ('user', 'role')

    def __str__(self):
        return f"{self.user.email} -> {self.role.name}"
