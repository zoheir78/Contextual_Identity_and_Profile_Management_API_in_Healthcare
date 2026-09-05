from django.urls import path
from .views import PatientProfileView, PatientListView


urlpatterns = [

    path(
        "patient/<int:id>/<str:context>/",
        PatientProfileView.as_view()
    ),

    path(
        "patients/",
        PatientListView.as_view()
    )

]