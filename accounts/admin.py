from django.contrib import admin
from .models import User, Resource, Action, Role, Permission, UserRole

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('email', 'first_name', 'last_name', 'is_active')

admin.site.register(Resource)
admin.site.register(Action)
admin.site.register(Role)
admin.site.register(Permission)
admin.site.register(UserRole)