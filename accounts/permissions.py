from rest_framework import permissions


class IsAdmin(permissions.BasePermission):
    """Allow access to users with the admin role or Django superusers."""

    def has_permission(self, request, view):
        user = request.user
        return bool(
            user
            and user.is_authenticated
            and (user.is_superuser or getattr(user, "role", None) == "admin")
        )


class IsAdminOrReadOnly(permissions.BasePermission):
    """Allow authenticated reads and admin-only writes."""

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return bool(request.user and request.user.is_authenticated)
        return IsAdmin().has_permission(request, view)


class IsAdminOrManager(permissions.BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return bool(
            user
            and user.is_authenticated
            and (user.is_superuser or getattr(user, "role", None) in {"admin", "manager"})
        )
