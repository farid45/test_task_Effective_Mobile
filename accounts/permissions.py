from rest_framework.permissions import BasePermission
from .models import Resource, Action, Permission

def check_permission(user, resource_name, action_name):
    """Проверяет, есть ли у пользователя право."""
    if not user or not user.is_authenticated:
        return False

    if not user.is_active:  # Мягкое удаление
        return False

    try:
        resource = Resource.objects.get(name=resource_name)
        action = Action.objects.get(name=action_name)
    except (Resource.DoesNotExist, Action.DoesNotExist):
        return False

    # Получаем ID ролей пользователя
    user_role_ids = user.roles.values_list('role_id', flat=True)

    # Проверяем наличие права
    return Permission.objects.filter(
        role_id__in=user_role_ids,
        resource=resource,
        action=action
    ).exists()

class CustomPermission(BasePermission):
    """DRF-класс для использования во view."""

    def __init__(self, resource, action):
        self.resource = resource
        self.action = action

    def has_permission(self, request, view):
        return check_permission(request.user, self.resource, self.action)