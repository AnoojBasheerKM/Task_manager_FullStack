from rest_framework import permissions


class IsAdminUser(permissions.BasePermission):
   
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_admin()


class IsManagerOrAdmin(permissions.BasePermission):
    
    def has_permission(self, request, view):
        return (request.user and request.user.is_authenticated and 
                (request.user.is_manager() or request.user.is_admin()))


class IsOwnerOrManagerOrAdmin(permissions.BasePermission):
    
    def has_object_permission(self, request, view, obj):
       
        if request.method in permissions.SAFE_METHODS:
            return (obj == request.user or 
                    request.user.is_manager() or 
                    request.user.is_admin())
        
        
        return obj == request.user or request.user.is_admin()


class CanManageUsers(permissions.BasePermission):
   
    def has_permission(self, request, view):
        if not (request.user and request.user.is_authenticated):
            return False
        
      
        if request.user.is_admin():
            return True
        
       
        if request.user.is_manager() and request.method in permissions.SAFE_METHODS:
            return True
        
        return False
    
    def has_object_permission(self, request, view, obj):
        if not (request.user and request.user.is_authenticated):
            return False
        
       
        if request.user.is_admin():
        
            if request.method == 'DELETE' and obj == request.user:
                return False
            return True
        
        
        if request.user.is_manager():
            if request.method in permissions.SAFE_METHODS:
                return obj.is_employee()
        
        return False
