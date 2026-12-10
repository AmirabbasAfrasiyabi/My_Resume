from django.shortcuts import redirect, render
from .models import AboutContent


def home(request, lang="en", track="software"):
    if lang not in {"en", "fa"}:
        lang = "en"
    if track not in {"software", "mechanical"}:
        track = "software"
    about_items = AboutContent.objects.filter(is_active=True).exclude(body_en="", body_fa="")
    selected_about = about_items.filter(track=track)
    return render(request, "resume/index.html", {
        "lang": lang,
        "track": track,
        "about_items": selected_about,
    })


def legacy_resume(request, lang="en", track="software"):
    if lang == "fa":
        destination = "resume-fa-mechanical" if track == "mechanical" else "resume-fa-software"
    else:
        destination = "resume-en-mechanical" if track == "mechanical" else "resume-en-software"
    return redirect(destination, permanent=True)
