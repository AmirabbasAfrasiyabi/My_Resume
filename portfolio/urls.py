from django.urls import path
from resume.views import home, legacy_resume

urlpatterns = [
    path("", home, name="home"),
    path("resume/backend", legacy_resume, name="resume-backend"),
    path("resume/mechanical", legacy_resume, name="resume-mechanical"),
    path("fa/resume/backend", legacy_resume, {"lang": "fa"}, name="resume-backend-fa"),
    path("fa/resume/mechanical", legacy_resume, {"lang": "fa"}, name="resume-mechanical-fa"),
    path("resume", legacy_resume, name="legacy-resume"),
    path("resume/", legacy_resume),
]
