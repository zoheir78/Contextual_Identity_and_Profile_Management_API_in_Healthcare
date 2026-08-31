from rest_framework.permissions import BasePermission


class ContextPermission(BasePermission):

    def has_permission(self, request, view):

        print("========== PERMISSION DEBUG ==========")
        print("Authenticated:", request.user.is_authenticated)
        print("Username:", request.user.username)
        print(
            "Groups:",
            list(request.user.groups.values_list("name", flat=True))
        )
        print("URL kwargs:", view.kwargs)

        # User must be authenticated
        if not request.user.is_authenticated:
            print("ACCESS DENIED: User not authenticated")
            return False

        # Get user's groups
        groups = list(
            request.user.groups.values_list("name", flat=True)
        )

        # Get requested context
        context = view.kwargs.get("context")

        # RBAC rules
        if "Doctor" in groups and context == "clinical":
            print("ACCESS GRANTED: Doctor")
            return True

        if "Secretary" in groups and context == "admin":
            print("ACCESS GRANTED: Secretary")
            return True

        if "Researcher" in groups and context == "research":
            print("ACCESS GRANTED: Researcher")
            return True

        print("ACCESS DENIED")

        return False