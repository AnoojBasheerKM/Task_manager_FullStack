from rest_framework import generics, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from .models import User
from .serializers import (
    UserRegistrationSerializer, 
    UserLoginSerializer, 
    UserProfileSerializer,
    UserListSerializer,
    UserManagementSerializer
)
from .permissions import IsAdminUser, IsManagerOrAdmin, CanManageUsers


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register_user(request):
   
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            'message': 'User registered successfully',
            'user': UserProfileSerializer(user).data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def login_user(request):
    
    serializer = UserLoginSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        return Response({
            'message': 'Login successful',
            'user': UserProfileSerializer(user).data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        }, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserProfileView(generics.RetrieveUpdateAPIView):
   
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_object(self):
        return self.request.user


class UserListView(generics.ListAPIView):
    
    serializer_class = UserListSerializer
    permission_classes = [IsManagerOrAdmin]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_admin():
            # Admin can see all users
            return User.objects.all().order_by('-date_joined')
        elif user.is_manager():
            # Manager can only see employees
            return User.objects.filter(role='employee').order_by('-date_joined')
        return User.objects.none()


class UserManagementView(generics.RetrieveUpdateDestroyAPIView):
  
    serializer_class = UserManagementSerializer
    permission_classes = [CanManageUsers]
    queryset = User.objects.all()
    
    def get_serializer_class(self):
        if self.request.method in ['GET']:
            return UserListSerializer
        return UserManagementSerializer


class UserCreateView(generics.CreateAPIView):
   
    serializer_class = UserRegistrationSerializer
    permission_classes = [IsAdminUser]
    queryset = User.objects.all()
