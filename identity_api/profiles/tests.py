
from django.contrib import admin
from .serializers import (
    AdminSerializer,
    ClinicalSerializer,
    ResearchSerializer,
)

# -------------------------
# 1 - Model Tests
# -------------------------

from django.test import TestCase
from django.contrib.auth.models import User, Group

from .models import (
    Patient,
    AdministrativeProfile,
    ClinicalProfile,
    ResearchProfile,
    AuditLog,
)


class PatientModelTest(TestCase):

    def setUp(self):

        self.patient = Patient.objects.create(
            legal_name="Test Patient"
        )

    def test_patient_is_created(self):

        self.assertEqual(Patient.objects.count(), 1)

    def test_patient_has_encrypted_id(self):

        self.assertIsNotNone(self.patient.encrypted_id)

        self.assertNotEqual(
            self.patient.encrypted_id,
            "123456789"
        )


class ProfileModelTest(TestCase):

    def setUp(self):

        self.patient = Patient.objects.create(
            legal_name="Test Patient"
        )

        AdministrativeProfile.objects.create(
            patient=self.patient,
            legal_name="Test Patient",
            date_of_birth="1980-01-01",
            address="Algiers",
            insurance="Test Insurance"
        )

        ClinicalProfile.objects.create(
            patient=self.patient,
            preferred_name="Test",
            allergy="None",
            blood_type="O+"
        )

        ResearchProfile.objects.create(
            patient=self.patient,
            anonymous_id="ANON-001",
            age=40
        )

    def test_administrative_profile_exists(self):

        self.assertTrue(
            AdministrativeProfile.objects.filter(
                patient=self.patient
            ).exists()
        )

    def test_clinical_profile_exists(self):

        self.assertTrue(
            ClinicalProfile.objects.filter(
                patient=self.patient
            ).exists()
        )

    def test_research_profile_exists(self):

        self.assertTrue(
            ResearchProfile.objects.filter(
                patient=self.patient
            ).exists()
        )


class AuditLogModelTest(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="testuser",
            password="testpassword"
        )

    def test_audit_log_is_created(self):

        log = AuditLog.objects.create(
            user=self.user,
            action="ACCESS clinical"
        )

        self.assertEqual(AuditLog.objects.count(), 1)

        self.assertEqual(
            log.user,
            self.user
        )

        self.assertEqual(
            log.action,
            "ACCESS clinical"
        )

# -------------------------
# 2 - Tests RBAC + ABAC
# -------------------------

from rest_framework.test import APIRequestFactory
from .permissions import ContextPermission


class ContextPermissionTest(TestCase):

    def setUp(self):

        self.factory = APIRequestFactory()

        # Create groups
        self.doctor_group = Group.objects.create(
            name="Doctor"
        )

        self.secretary_group = Group.objects.create(
            name="Secretary"
        )

        self.researcher_group = Group.objects.create(
            name="Researcher"
        )

        # Create users
        self.doctor = User.objects.create_user(
            username="testdoctor",
            password="testpassword"
        )

        self.secretary = User.objects.create_user(
            username="testsecretary",
            password="testpassword"
        )

        self.researcher = User.objects.create_user(
            username="testresearcher",
            password="testpassword"
        )

        # Assign groups
        self.doctor.groups.add(self.doctor_group)
        self.secretary.groups.add(self.secretary_group)
        self.researcher.groups.add(self.researcher_group)

        # Create patient
        self.patient = Patient.objects.create(
            legal_name="Test Patient"
        )

        # Assign doctor to patient
        self.patient.assigned_doctors.add(self.doctor)

        self.permission = ContextPermission()


    def create_view(self, context, patient_id):

        class TestView:
            pass

        view = TestView()

        view.kwargs = {
            "context": context,
            "id": patient_id
        }

        return view


    def test_secretary_can_access_admin_context(self):

        request = self.factory.get("/")

        request.user = self.secretary

        view = self.create_view(
            "admin",
            self.patient.id
        )

        self.assertTrue(
            self.permission.has_permission(
                request,
                view
            )
        )


    def test_secretary_cannot_access_clinical_context(self):

        request = self.factory.get("/")

        request.user = self.secretary

        view = self.create_view(
            "clinical",
            self.patient.id
        )

        self.assertFalse(
            self.permission.has_permission(
                request,
                view
            )
        )


    def test_doctor_can_access_assigned_patient(self):

        request = self.factory.get("/")

        request.user = self.doctor

        view = self.create_view(
            "clinical",
            self.patient.id
        )

        self.assertTrue(
            self.permission.has_permission(
                request,
                view
            )
        )


    def test_doctor_cannot_access_unassigned_patient(self):

        other_doctor = User.objects.create_user(
            username="otherdoctor",
            password="testpassword"
        )

        other_doctor.groups.add(
            self.doctor_group
        )

        request = self.factory.get("/")

        request.user = other_doctor

        view = self.create_view(
            "clinical",
            self.patient.id
        )

        self.assertFalse(
            self.permission.has_permission(
                request,
                view
            )
        )


    def test_doctor_cannot_access_admin_context(self):

        request = self.factory.get("/")

        request.user = self.doctor

        view = self.create_view(
            "admin",
            self.patient.id
        )

        self.assertFalse(
            self.permission.has_permission(
                request,
                view
            )
        )


    def test_researcher_can_access_research_context(self):

        request = self.factory.get("/")

        request.user = self.researcher

        view = self.create_view(
            "research",
            self.patient.id
        )

        self.assertTrue(
            self.permission.has_permission(
                request,
                view
            )
        )


    def test_researcher_cannot_access_clinical_context(self):

        request = self.factory.get("/")

        request.user = self.researcher

        view = self.create_view(
            "clinical",
            self.patient.id
        )

        self.assertFalse(
            self.permission.has_permission(
                request,
                view
            )
        )

# -------------------------
# 3 - API Endpoint Tests
# -------------------------

from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken


class PatientProfileAPITest(APITestCase):

    def setUp(self):

        # Create groups
        self.doctor_group = Group.objects.create(
            name="Doctor"
        )

        self.secretary_group = Group.objects.create(
            name="Secretary"
        )

        self.researcher_group = Group.objects.create(
            name="Researcher"
        )

        # Create users
        self.doctor = User.objects.create_user(
            username="apidoctor",
            password="testpassword"
        )

        self.secretary = User.objects.create_user(
            username="apisecretary",
            password="testpassword"
        )

        self.researcher = User.objects.create_user(
            username="apiresearcher",
            password="testpassword"
        )

        # Assign groups
        self.doctor.groups.add(
            self.doctor_group
        )

        self.secretary.groups.add(
            self.secretary_group
        )

        self.researcher.groups.add(
            self.researcher_group
        )

        # Create patient
        self.patient = Patient.objects.create(
            legal_name="API Test Patient"
        )

        # Assign doctor to patient
        self.patient.assigned_doctors.add(
            self.doctor
        )

        # Create profiles
        AdministrativeProfile.objects.create(
            patient=self.patient,
            legal_name="API Test Patient",
            date_of_birth="1980-01-01",
            address="Algiers",
            insurance="Test Insurance"
        )

        ClinicalProfile.objects.create(
            patient=self.patient,
            preferred_name="API Test",
            allergy="None",
            blood_type="O+"
        )

        ResearchProfile.objects.create(
            patient=self.patient,
            anonymous_id="ANON-API-001",
            age=40
        )


    def authenticate(self, user):

        refresh = RefreshToken.for_user(user)

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {refresh.access_token}"
        )


    def test_secretary_can_access_admin_profile(self):

        self.authenticate(self.secretary)

        response = self.client.get(
            f"/api/patient/{self.patient.id}/admin/"
        )

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertIn(
            "legal_name",
            response.data
        )

        self.assertIn(
            "insurance",
            response.data
        )


    def test_doctor_can_access_assigned_clinical_profile(self):

        self.authenticate(self.doctor)

        response = self.client.get(
            f"/api/patient/{self.patient.id}/clinical/"
        )

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertIn(
            "preferred_name",
            response.data
        )

        self.assertIn(
            "blood_type",
            response.data
        )


    def test_doctor_cannot_access_admin_profile(self):

        self.authenticate(self.doctor)

        response = self.client.get(
            f"/api/patient/{self.patient.id}/admin/"
        )

        self.assertEqual(
            response.status_code,
            403
        )


    def test_researcher_can_access_research_profile(self):

        self.authenticate(self.researcher)

        response = self.client.get(
            f"/api/patient/{self.patient.id}/research/"
        )

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertIn(
            "anonymous_id",
            response.data
        )

        self.assertIn(
            "age",
            response.data
        )


    def test_researcher_cannot_access_clinical_profile(self):

        self.authenticate(self.researcher)

        response = self.client.get(
            f"/api/patient/{self.patient.id}/clinical/"
        )

        self.assertEqual(
            response.status_code,
            403
        )


    def test_unauthenticated_user_cannot_access_profile(self):

        response = self.client.get(
            f"/api/patient/{self.patient.id}/admin/"
        )

        self.assertEqual(
            response.status_code,
            401
        )


    def test_clinical_profile_does_not_expose_admin_data(self):

        self.authenticate(self.doctor)

        response = self.client.get(
            f"/api/patient/{self.patient.id}/clinical/"
        )

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertNotIn(
            "legal_name",
            response.data
        )

        self.assertNotIn(
            "insurance",
            response.data
        )


    def test_research_profile_does_not_expose_identity(self):

        self.authenticate(self.researcher)

        response = self.client.get(
            f"/api/patient/{self.patient.id}/research/"
        )

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertNotIn(
            "legal_name",
            response.data
        )

        self.assertNotIn(
            "preferred_name",
            response.data
        )

# -------------------------
# 4 - API Audit Log Tests
# -------------------------

class AuditLogAPITest(APITestCase):

    def setUp(self):

        # Create Secretary group
        self.secretary_group = Group.objects.create(
            name="Secretary"
        )

        # Create Secretary user
        self.secretary = User.objects.create_user(
            username="auditsecretary",
            password="testpassword"
        )

        self.secretary.groups.add(
            self.secretary_group
        )

        # Create patient
        self.patient = Patient.objects.create(
            legal_name="Audit Test Patient"
        )

        # Create administrative profile
        AdministrativeProfile.objects.create(
            patient=self.patient,
            legal_name="Audit Test Patient",
            date_of_birth="1980-01-01",
            address="Algiers",
            insurance="Test Insurance"
        )


    def authenticate(self, user):

        refresh = RefreshToken.for_user(user)

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {refresh.access_token}"
        )


    def test_authorized_access_creates_audit_log(self):

        self.authenticate(self.secretary)

        response = self.client.get(
            f"/api/patient/{self.patient.id}/admin/"
        )

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertEqual(
            AuditLog.objects.count(),
            1
        )


    def test_audit_log_records_correct_user(self):

        self.authenticate(self.secretary)

        self.client.get(
            f"/api/patient/{self.patient.id}/admin/"
        )

        log = AuditLog.objects.first()

        self.assertEqual(
            log.user,
            self.secretary
        )


    def test_audit_log_records_correct_action(self):

        self.authenticate(self.secretary)

        self.client.get(
            f"/api/patient/{self.patient.id}/admin/"
        )

        log = AuditLog.objects.first()

        self.assertEqual(
            log.action,
            "ACCESS admin"
        )


    def test_denied_access_does_not_create_audit_log(self):

        # Secretary is authenticated but tries to access
        # the clinical context.

        self.authenticate(self.secretary)

        response = self.client.get(
            f"/api/patient/{self.patient.id}/clinical/"
        )

        self.assertEqual(
            response.status_code,
            403
        )

        self.assertEqual(
            AuditLog.objects.count(),
            0
        )

# -------------------------
# 5 - Serializer Tests
# -------------------------

class ProfileSerializerTest(TestCase):

    def setUp(self):

        self.patient = Patient.objects.create(
            legal_name="Serializer Test Patient"
        )

        self.admin_profile = AdministrativeProfile.objects.create(
            patient=self.patient,
            legal_name="Serializer Test Patient",
            date_of_birth="1980-01-01",
            address="Algiers",
            insurance="Test Insurance"
        )

        self.clinical_profile = ClinicalProfile.objects.create(
            patient=self.patient,
            preferred_name="Test",
            allergy="None",
            blood_type="O+"
        )

        self.research_profile = ResearchProfile.objects.create(
            patient=self.patient,
            anonymous_id="ANON-TEST-001",
            age=40
        )


    def test_admin_serializer_contains_administrative_fields(self):

        data = AdminSerializer(
            self.admin_profile
        ).data

        self.assertIn(
            "legal_name",
            data
        )

        self.assertIn(
            "date_of_birth",
            data
        )

        self.assertIn(
            "address",
            data
        )

        self.assertIn(
            "insurance",
            data
        )


    def test_admin_serializer_does_not_contain_clinical_fields(self):

        data = AdminSerializer(
            self.admin_profile
        ).data

        self.assertNotIn(
            "preferred_name",
            data
        )

        self.assertNotIn(
            "allergy",
            data
        )

        self.assertNotIn(
            "blood_type",
            data
        )


    def test_clinical_serializer_contains_clinical_fields(self):

        data = ClinicalSerializer(
            self.clinical_profile
        ).data

        self.assertIn(
            "preferred_name",
            data
        )

        self.assertIn(
            "allergy",
            data
        )

        self.assertIn(
            "blood_type",
            data
        )


    def test_clinical_serializer_does_not_contain_admin_fields(self):

        data = ClinicalSerializer(
            self.clinical_profile
        ).data

        self.assertNotIn(
            "legal_name",
            data
        )

        self.assertNotIn(
            "date_of_birth",
            data
        )

        self.assertNotIn(
            "insurance",
            data
        )


    def test_research_serializer_contains_anonymized_fields(self):

        data = ResearchSerializer(
            self.research_profile
        ).data

        self.assertIn(
            "anonymous_id",
            data
        )

        self.assertIn(
            "age",
            data
        )


    def test_research_serializer_does_not_contain_identity_fields(self):

        data = ResearchSerializer(
            self.research_profile
        ).data

        self.assertNotIn(
            "legal_name",
            data
        )

        self.assertNotIn(
            "preferred_name",
            data
        )

        self.assertNotIn(
            "address",
            data
        )

        self.assertNotIn(
            "insurance",
            data
        )


# -------------------------
# 6 - Django Admin Tests
# -------------------------

class DjangoAdminTest(TestCase):

    def test_patient_is_registered_in_admin(self):

        self.assertIn(
            Patient,
            admin.site._registry
        )


    def test_profiles_are_registered_in_admin(self):

        self.assertIn(
            AdministrativeProfile,
            admin.site._registry
        )

        self.assertIn(
            ClinicalProfile,
            admin.site._registry
        )

        self.assertIn(
            ResearchProfile,
            admin.site._registry
        )


    def test_audit_log_is_registered_in_admin(self):

        self.assertIn(
            AuditLog,
            admin.site._registry
        )


    def test_patient_admin_configuration(self):

        patient_admin = admin.site._registry[
            Patient
        ]

        self.assertEqual(
            patient_admin.list_display,
            (
                "id",
                "legal_name",
            )
        )

        self.assertEqual(
            patient_admin.filter_horizontal,
            (
                "assigned_doctors",
            )
        )