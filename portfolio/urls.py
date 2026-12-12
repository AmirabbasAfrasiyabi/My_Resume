from django.contrib import admin
from django.urls import include, path
from resume.views import home, legacy_resume

urlpatterns = [
    path("admin/", admin.site.urls),
    path("summernote/", include("django_summernote.urls")),
    path("", home, {"lang": "en", "track": "software"}, name="resume-en-software"),
    path("mechanical/", home, {"lang": "en", "track": "mechanical"}, name="resume-en-mechanical"),
    path("fa/", home, {"lang": "fa", "track": "software"}, name="resume-fa-software"),
    path("fa/mechanical/", home, {"lang": "fa", "track": "mechanical"}, name="resume-fa-mechanical"),
    path("resume/backend", legacy_resume, {"track": "software"}, name="legacy-resume-backend"),
    path("resume/mechanical", legacy_resume, {"track": "mechanical"}, name="legacy-resume-mechanical"),
    path("fa/resume/backend", legacy_resume, {"lang": "fa", "track": "software"}, name="legacy-resume-backend-fa"),
    path("fa/resume/mechanical", legacy_resume, {"lang": "fa", "track": "mechanical"}, name="legacy-resume-mechanical-fa"),
    path("resume", legacy_resume, name="legacy-resume"),
    path("resume/", legacy_resume),
]
