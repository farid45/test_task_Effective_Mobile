from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth import authenticate, login, logout

from .models import User, Role
from .serializers import RegisterSerializer, LoginSerializer, ProfileSerializer
from .permissions import CustomPermission, check_permission

<<<<<<< HEAD
# ========== Аутентификация ==========
=======
# Аутентификация
>>>>>>> 1c6d6af (first commit)

class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({
                'id': user.id,
                'email': user.email,
                'message': 'Регистрация успешна'
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            password = serializer.validated_data['password']
            
            # Сначала ищем пользователя по email
            try:
                user = User.objects.get(email=email)
            except User.DoesNotExist:
                return Response(
                    {'error': 'Неверный email или пароль'}, 
                    status=status.HTTP_401_UNAUTHORIZED
                )
            
            # Проверяем, активен ли пользователь (мягкое удаление)
            if not user.is_active:
                return Response(
                    {'error': 'Аккаунт удалён'}, 
                    status=status.HTTP_403_FORBIDDEN
                )
            
            # Теперь проверяем пароль
            user = authenticate(request, username=email, password=password)
            
            if user is None:
                return Response(
                    {'error': 'Неверный email или пароль'}, 
                    status=status.HTTP_401_UNAUTHORIZED
                )
            
            login(request, user)
            return Response({
                'message': 'Вход выполнен', 
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name
            })
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LogoutView(APIView):
    def post(self, request):
        logout(request)
        return Response({'message': 'Выход выполнен'})

class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = ProfileSerializer(request.user)
        return Response(serializer.data)

    def put(self, request):
        serializer = ProfileSerializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request):
        """Мягкое удаление."""
        request.user.is_active = False
        request.user.save()
        logout(request)
        return Response({'message': 'Аккаунт удалён'})

# бизнес-ресурсы

class DocumentsView(APIView):
    """GET /api/documents/ - только для тех, у кого есть 'view' на 'documents'."""

    def get_permissions(self):
        # Создаём экземпляр класса здесь, а не в атрибуте класса
        return [CustomPermission(resource='documents', action='view')]

    def get(self, request):
        return Response({
            'documents': [
                {'id': 1, 'name': 'Договор аренды.pdf'},
                {'id': 2, 'name': 'Отчёт за март.xlsx'},
            ]
        })

class ReportsView(APIView):
    """GET /api/reports/ - только для тех, у кого есть 'view' на 'reports'."""

    def get_permissions(self):
        return [CustomPermission(resource='reports', action='view')]

    def get(self, request):
        return Response({
            'reports': [
                {'id': 101, 'total': 50000},
                {'id': 102, 'total': 75000},
            ]
        })

# Админка для управления правами

class ManageRolesView(APIView):
    """Управление ролями. Требует право 'manage' на ресурс 'permissions'."""

    def get_permissions(self):
        return [CustomPermission(resource='permissions', action='manage')]

    def get(self, request):
        roles = Role.objects.all().values('id', 'name')
        return Response(list(roles))
