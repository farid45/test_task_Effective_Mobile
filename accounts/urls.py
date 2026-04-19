from django.urls import path
from . import views

urlpatterns = [
    # Аутентификация
    path('register/', views.RegisterView.as_view()),
    path('login/', views.LoginView.as_view()),
    path('logout/', views.LogoutView.as_view()),
    path('profile/', views.ProfileView.as_view()),
    
    # Бизнес-ресурсы
    path('documents/', views.DocumentsView.as_view()),
    path('reports/', views.ReportsView.as_view()),
    
    # Админка прав
    path('admin/roles/', views.ManageRolesView.as_view()),
]