
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import *
from .serializers import *
from .permissions import ContextPermission



class PatientProfileView(APIView):

    permission_classes = [
        ContextPermission
    ]


    def get(self, request, id, context):


        patient = Patient.objects.get(id=id)



        if context == "admin":

            data = AdminSerializer(
                patient.administrativeprofile
            ).data



        elif context == "clinical":

            data = ClinicalSerializer(
                patient.clinicalprofile
            ).data



        elif context == "research":

            data = ResearchSerializer(
                patient.researchprofile
            ).data



        else:

            return Response(
                {"error":"wrong context"}
            )



        AuditLog.objects.create(
            user=request.user,
            action=f"ACCESS {context}"
        )


        return Response(data)

class PatientListView(APIView):

    def get(self, request):

        patients = Patient.objects.all()

        data = [
            {
                "id": patient.id,
            }
            for patient in patients
        ]

        return Response(data)
        