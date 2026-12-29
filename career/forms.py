from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import UserProfile

User = get_user_model()


class RegistrationForm(UserCreationForm):
    email = forms.EmailField()
    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150, required=False)

    class Meta:
        model = User
        fields = ("first_name", "last_name", "username", "email")

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["first_name"].strip()
        user.last_name = self.cleaned_data["last_name"].strip()
        if commit:
            user.save()
            UserProfile.objects.create(user=user)
        return user


class EmailOrUsernameAuthenticationForm(AuthenticationForm):
    username = forms.CharField(label="Email or username")

    def clean(self):
        identifier = self.cleaned_data.get("username", "").strip()
        if identifier and "@" in identifier:
            user = User.objects.filter(email__iexact=identifier).first()
            if user:
                self.cleaned_data["username"] = user.get_username()
        return super().clean()


class ProfileForm(forms.ModelForm):
    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150, required=False)
    email = forms.EmailField()

    class Meta:
        model = UserProfile
        fields = (
            "first_name",
            "last_name",
            "email",
            "education",
            "field_of_study",
            "interests",
            "skills",
            "experience_years",
            "career_goal",
            "bio",
            "resume",
        )
        widgets = {
            "interests": forms.Textarea(attrs={"rows": 3}),
            "skills": forms.Textarea(attrs={"rows": 3}),
            "bio": forms.Textarea(attrs={"rows": 4}),
            "resume": forms.FileInput(),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user")
        super().__init__(*args, **kwargs)
        self.fields["first_name"].initial = self.user.first_name
        self.fields["last_name"].initial = self.user.last_name
        self.fields["email"].initial = self.user.email

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exclude(pk=self.user.pk).exists():
            raise forms.ValidationError("That email address is already in use.")
        return email

    def clean_resume(self):
        resume = self.cleaned_data.get("resume")
        if resume and resume.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Resume files must be 5 MB or smaller.")
        return resume

    def save(self, commit=True):
        profile = super().save(commit=False)
        self.user.first_name = self.cleaned_data["first_name"].strip()
        self.user.last_name = self.cleaned_data["last_name"].strip()
        self.user.email = self.cleaned_data["email"]
        if commit:
            self.user.save()
            profile.save()
        return profile


class AssessmentForm(forms.Form):
    education = forms.CharField(max_length=180)
    field_of_study = forms.CharField(max_length=180, required=False)
    interests = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}), help_text="For example: data, design, healthcare")
    skills = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}), required=False, help_text="Comma-separated; your resume skills are included too.")
    experience_years = forms.IntegerField(min_value=0, max_value=50, initial=0)
    career_goal = forms.CharField(max_length=180, required=False, help_text="For example: build accessible products or work in AI.")
    resume = forms.FileField(
        required=False,
        validators=[],
        help_text="Optional PDF, DOCX, or TXT resume (maximum 5 MB).",
    )

    def clean_resume(self):
        resume = self.cleaned_data.get("resume")
        if not resume:
            return resume
        extension = resume.name.rsplit(".", 1)[-1].lower() if "." in resume.name else ""
        if extension not in {"pdf", "docx", "txt"}:
            raise forms.ValidationError("Upload a PDF, DOCX, or TXT resume.")
        if resume.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Resume files must be 5 MB or smaller.")
        return resume
