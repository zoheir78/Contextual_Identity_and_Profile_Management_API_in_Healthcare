# from rest_framework.permissions import BasePermission


# class ContextPermission(BasePermission):

#     def has_permission(self,request,view):

#         role=request.user.groups.first()


#         if role is None:
#             return False


#         if view.context=="admin":

#             return role.name=="Secretary"


#         if view.context=="clinical":

#             return role.name=="Doctor"


#         if view.context=="research":

#             return role.name=="Researcher"


#         return False



# ////////////////////////
#  ////////////  2     //////////

from rest_framework.permissions import BasePermission


class ContextPermission(BasePermission):

    def has_permission(self, request, view):

        if not request.user.is_authenticated:
            return False


        group = request.user.groups.first()


        if group is None:
            return False


        role = group.name


        context = view.kwargs.get("context")


        print("USER:", request.user.username)
        print("ROLE:", role)
        print("CONTEXT:", context)


        if role == "Doctor" and context == "clinical":
            return True


        if role == "Secretary" and context == "admin":
            return True


        if role == "Researcher" and context == "research":
            return True


        return False
    
    #  ////////////////////////
#  ////////////  3     //////////


# from rest_framework.permissions import BasePermission


# class ContextPermission(BasePermission):


#     def has_permission(self, request, view):


#         if not request.user.is_authenticated:
#             return False



#         group = request.user.groups.first()


#         if group is None:
#             return False



#         role = group.name

#         context = view.kwargs.get("context")



#         print(
#             "ROLE:",
#             role,
#             "CONTEXT:",
#             context
#         )



#         if role == "Doctor" and context == "clinical":
#             return True


#         if role == "Secretary" and context == "admin":
#             return True


#         if role == "Researcher" and context == "research":
#             return True


#         return False
    
from rest_framework.permissions import BasePermission


class ContextPermission(BasePermission):

    def has_permission(self, request, view):

        print("========== PERMISSION DEBUG ==========")

        print("Authenticated:", request.user.is_authenticated)

        print("Username:", request.user.username)

        print("Groups:", list(request.user.groups.values_list("name", flat=True)))

        print("URL kwargs:", view.kwargs)


        if not request.user.is_authenticated:
            return False


        groups = list(
            request.user.groups.values_list("name", flat=True)
        )


        context = view.kwargs.get("context")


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