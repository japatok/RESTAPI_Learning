from rest_framework.permissions import SAFE_METHODS, BasePermission  # Imports permission helpers.


class IsCreatorOrReadOnly(BasePermission):
    """Allow everyone to read, but only creator can edit."""

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True  # GET, HEAD, OPTIONS are allowed.

        return obj.created_by == request.user  # Write access only for creator.


class IsHRUser(BasePermission):
    """Example custom permission for HR-only write operations."""

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True  # Reading is allowed.

        return request.user.is_authenticated and request.user.groups.filter(name="HR").exists()  # HR group can write.

