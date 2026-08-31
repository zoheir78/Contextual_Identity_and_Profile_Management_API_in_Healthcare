from rest_framework.permissions import BasePermission


class ContextPermission(BasePermission):

    def has_permission(self, request, view):

        print("========== PERMISSION DEBUG ==========")
        print("Authenticated:", request.user.is_authenticated)
        print("Username:", request.user.username)

        groups = list(
            request.user.groups.values_list("name", flat=True)
        )

        print("Groups:", groups)
        print("URL kwargs:", view.kwargs)

        # User must be authenticated
        if not request.user.is_authenticated:
            print("ACCESS DENIED: User not authenticated")
            return False

        # Get requested context
        context = view.kwargs.get("context")

        # ------------------------------------------------
        # RBAC + ABAC: DOCTOR
        # ------------------------------------------------

        if "Doctor" in groups and context == "clinical":

            patient_id = view.kwargs.get("id")

            try:
                from .models import Patient

                patient = Patient.objects.get(id=patient_id)

            except Patient.DoesNotExist:
                print("ACCESS DENIED: Patient does not exist")
                return False

            # ABAC rule:
            # The doctor must be assigned to this patient

            if patient.assigned_doctors.filter(
                id=request.user.id
            ).exists():

                print(
                    "ACCESS GRANTED: Doctor is assigned to patient"
                )

                return True

            print(
                "ACCESS DENIED: Doctor is not assigned to patient"
            )

            return False

        # ------------------------------------------------
        # RBAC: SECRETARY
        # ------------------------------------------------

        if "Secretary" in groups and context == "admin":

            print("ACCESS GRANTED: Secretary")
            return True

        # ------------------------------------------------
        # RBAC: RESEARCHER
        # ------------------------------------------------

        if "Researcher" in groups and context == "research":

            print("ACCESS GRANTED: Researcher")
            return True

        print("ACCESS DENIED")

        return False