from django.urls import path
from .views import PatientProfileView


urlpatterns=[

path(
"patient/<int:id>/<str:context>/",
PatientProfileView.as_view()
)

]