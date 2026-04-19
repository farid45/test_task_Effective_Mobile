import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from accounts.models import Resource, Action, Role, Permission, User, UserRole

# 1. Ресурсы
res_doc, _ = Resource.objects.get_or_create(name='documents')
res_rep, _ = Resource.objects.get_or_create(name='reports')
res_perm, _ = Resource.objects.get_or_create(name='permissions')

# 2. Действия
act_view, _ = Action.objects.get_or_create(name='view')
act_manage, _ = Action.objects.get_or_create(name='manage')

# 3. Роли
role_admin, _ = Role.objects.get_or_create(name='Admin')
role_user, _ = Role.objects.get_or_create(name='User')

# 4. Права
Permission.objects.get_or_create(role=role_admin, resource=res_doc, action=act_view)
Permission.objects.get_or_create(role=role_admin, resource=res_rep, action=act_view)
Permission.objects.get_or_create(role=role_admin, resource=res_perm, action=act_manage)
Permission.objects.get_or_create(role=role_user, resource=res_doc, action=act_view)

# 5. Пользователи
admin_user, _ = User.objects.get_or_create(
    email='admin@test.com',
    defaults={'username': 'admin@test.com', 'first_name': 'Admin', 'last_name': 'Adminov'}
)
admin_user.set_password('admin123')
admin_user.save()

simple_user, _ = User.objects.get_or_create(
    email='user@test.com',
    defaults={'username': 'user@test.com', 'first_name': 'Simple', 'last_name': 'Userov'}
)
simple_user.set_password('user123')
simple_user.save()

# 6. Назначение ролей
UserRole.objects.get_or_create(user=admin_user, role=role_admin)
UserRole.objects.get_or_create(user=simple_user, role=role_user)

print(" Тестовые данные загружены!")
print(" Админ: admin@test.com / admin123")
print(" Юзер:  user@test.com / user123")