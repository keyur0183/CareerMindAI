from django.contrib import admin
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from .models import Assessment, Career, UserProfile
from .services import extract_resume_text, extract_skills

User = get_user_model()


class AccountAndProfileTests(TestCase):
    def test_registration_creates_django_user_and_profile(self):
        response = self.client.post(reverse("signup"), {
            "first_name": "Asha",
            "last_name": "Rao",
            "username": "asha",
            "email": "asha@example.com",
            "password1": "A-strong-password-2026",
            "password2": "A-strong-password-2026",
        })
        self.assertRedirects(response, reverse("login"))
        user = User.objects.get(username="asha")
        self.assertTrue(user.check_password("A-strong-password-2026"))
        self.assertTrue(UserProfile.objects.filter(user=user).exists())

    def test_email_login_and_protected_assessment_page(self):
        user = User.objects.create_user(username="careeruser", email="person@example.com", password="Passphrase2026!")
        response = self.client.get(reverse("chatbot"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('chatbot')}")
        response = self.client.post(reverse("login"), {"username": "person@example.com", "password": "Passphrase2026!"})
        self.assertRedirects(response, reverse("chatbot"))
        self.assertEqual(int(self.client.session["_auth_user_id"]), user.pk)


class AssessmentTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="student", password="Passphrase2026!")
        self.client.force_login(self.user)
        Career.objects.create(
            title="Python Data Analyst",
            slug="python-data-analyst",
            domain="Data & Analytics",
            summary="Analyze data with code.",
            required_skills="Python, SQL, Data Analysis",
            interest_keywords="data, analytics, research",
            education_keywords="computer science, statistics",
            roadmap=[{"title": "Build a dashboard", "detail": "Use a public dataset."}],
        )

    def tearDown(self):
        profile = UserProfile.objects.filter(user=self.user).first()
        if profile and profile.resume:
            profile.resume.delete(save=False)

    def test_assessment_is_saved_with_match_and_skill_gap(self):
        response = self.client.post(reverse("chatbot"), {
            "education": "Bachelor degree",
            "field_of_study": "Computer Science",
            "interests": "data analytics",
            "skills": "Python, SQL",
            "experience_years": 0,
            "career_goal": "Data analyst",
            "assessment-submit": "1",
        })
        self.assertEqual(response.status_code, 200)
        assessment = Assessment.objects.get(user=self.user)
        self.assertEqual(assessment.recommendations[0]["title"], "Python Data Analyst")
        self.assertEqual(assessment.recommendations[0]["matched_skills"], ["Python", "SQL"])
        self.assertEqual(assessment.recommendations[0]["missing_skills"], ["Data Analysis"])
        self.assertContains(response, "Career matches")

    def test_assessment_is_private_to_its_owner(self):
        other = User.objects.create_user(username="other", password="Passphrase2026!")
        assessment = Assessment.objects.create(user=other)
        response = self.client.get(reverse("assessment_detail", args=[assessment.pk]))
        self.assertEqual(response.status_code, 404)

    def test_career_models_are_registered_in_django_admin(self):
        self.assertIn(Career, admin.site._registry)
        self.assertIn(UserProfile, admin.site._registry)
        self.assertIn(Assessment, admin.site._registry)

    def test_text_resume_extracts_known_skills(self):
        resume = SimpleUploadedFile(
            "candidate.txt",
            b"Experienced with Python, SQL, and data analysis.",
            content_type="text/plain",
        )
        text = extract_resume_text(resume)
        self.assertIn("Python", extract_skills(text))
        self.assertIn("SQL", extract_skills(text))
        self.assertIn("Data Analysis", extract_skills(text))

    def test_uploaded_resume_is_available_only_to_its_owner(self):
        response = self.client.post(reverse("chatbot"), {
            "education": "Bachelor degree",
            "field_of_study": "Computer Science",
            "interests": "data analytics",
            "skills": "",
            "experience_years": 0,
            "career_goal": "Data analyst",
            "assessment-submit": "1",
            "resume": SimpleUploadedFile(
                "resume.txt",
                b"Python SQL data analysis",
                content_type="text/plain",
            ),
        })
        self.assertEqual(response.status_code, 200)
        assessment = Assessment.objects.get(user=self.user)
        self.assertEqual(assessment.extracted_skills, ["Data Analysis", "Python", "SQL"])

        other = User.objects.create_user(username="resume-reader", password="Passphrase2026!")
        self.client.force_login(other)
        self.assertEqual(self.client.get(reverse("resume_download")).status_code, 404)

        self.client.force_login(self.user)
        download = self.client.get(reverse("resume_download"))
        self.assertEqual(download.status_code, 200)
        self.assertIn("attachment", download["Content-Disposition"])
        self.assertEqual(b"".join(download.streaming_content), b"Python SQL data analysis")

    def test_assistant_reply_is_session_based_and_profile_aware(self):
        response = self.client.post(reverse("chatbot"), {
            "message": "What career roles should I consider?",
            "chat-submit": "1",
        })
        self.assertRedirects(response, reverse("chatbot"))
        response = self.client.get(reverse("chatbot"))
        self.assertContains(response, "Complete a career assessment")

